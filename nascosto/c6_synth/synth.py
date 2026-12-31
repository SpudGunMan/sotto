"""C6 HybridSynth: phonemes + analog cues + received SSB -> boosted speech.

Per 10 ms frame (the AnalogCue grid):
  1. The decoded PhonemeEvents become a token sequence with frame counts on the 20 ms grid, and
     the SottoTTS voice (stts_drive) renders its pitch, energy, voicing and 20-band envelope with
     those durations.
  2. The voice is adapted to the talker: its envelope by the long-term per-band difference to the
     cues in reliable bands, its pitch register by the talker's median f0, its loudness by the
     cues' in-band energy.
  3. Fusion, band by band: each cue band's weight rises with its rk_snr_db (logistic around
     RK_SNR_MID); the TTS envelope fills the rest, including everything outside the 300-2700 Hz SSB
     passband. Pitch follows the cue where it is voiced and confident, else the adapted TTS
     contour; energy follows the cue where the frame's SNR is good.
  4. sotto's raw-parameter synthesiser (sotto_raw) plays the fused frames.
  5. Blend: a smooth SNR-driven crossfade to the Wiener-denoised analog audio (denoise.py), on when
     the local SNR is high, and also wherever the phonemes are missing (block_ok_mask false, no
     events, low conf_q8), so a CRC drop falls back to analog rather than to silence.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from scipy.signal import butter, sosfiltfilt

from nascosto.contracts import N_RK_BANDS, AnalogCue, PhonemeEvent
from tts import stts_ref as R

from . import align as AL
from . import analysis as A
from . import denoise
from . import sotto_raw
from . import stts_drive as D

FRAME10 = 160            # 16 kHz samples per cue frame
SYNTH_DELAY_16K = 80     # sotto_raw's output delay at 16 kHz (measured: 5 ms)
SPACE_ID = R.SYM_TO_ID[" "]


_SOS_LO = butter(8, 300.0, "low", fs=16000, output="sos")
_SOS_HI = butter(8, 2700.0, "high", fs=16000, output="sos")


def outside_passband(y):
    """The part of y below 300 Hz and above 2700 Hz (zero phase), which SSB never carried."""
    return (sosfiltfilt(_SOS_LO, y) + sosfiltfilt(_SOS_HI, y)).astype(np.float32)


def _sig(x):
    return 1.0 / (1.0 + np.exp(-x))


def _smooth(x, n):
    if n <= 1:
        return x
    k = np.hanning(n + 2)[1:-1]
    k /= k.sum()
    return np.convolve(np.pad(x, (n // 2, n - 1 - n // 2), mode="edge"), k, mode="valid")


@dataclass
class C6Config:
    voice: str = D.DEFAULT_VOICE
    rk_snr_mid: float = 0.0        # dB: a cue band at this SNR gets half weight
    rk_snr_slope: float = 2.5      # dB per logistic unit
    en_snr_mid: float = -6.0       # dB: frame SNR where cue energy gets half weight
    en_snr_slope: float = 5.0
    f0_vp_min: float = 0.6         # cue voiced_prob above which its f0 is used
    analog_snr_mid: float = 7.0    # whole-call SNR estimate (dB) above which a call starts on analog (WER crossover ~8 dB true; the estimate reads ~1 dB low)
    analog_snr_lo: float = 4.0     # within a call, long-term SNR below which it switches to synth
    analog_snr_hi: float = 12.0    # ... and above which it switches to analog (wide: a switch costs WER)
    min_dwell_frames: int = 300    # frames a path is held before switching again (a switch mid-sentence costs WER)
    analog_window_frames: int = 301  # long-term SNR window (10 ms frames, power average)
    raw_snr_lo: float = 12.0       # long-term SNR where the analog path starts to undo the Wiener filter
    raw_snr_hi: float = 25.0       # ... and where it is the raw received audio
    fade_ms: float = 40.0          # crossfade ramp length (click-free)
    conf_min_q8: int = 64          # events below this confidence count as missing
    adapt_envelope: bool = False   # per-band talker bias from cues (hurt with noisy cues: off)
    oob_fill: float = 0.0          # synth outside the SSB passband added to the analog path (STOI +0.03, but WER +8 points: off)
    rx_align: str = "auto"         # RX cue-weighted alignment: "auto" (sparse-anchored events), "always", or "off"


def events_to_frames(events: Sequence[PhonemeEvent], n20: int):
    """Events -> (ids, frames per token on the 20 ms grid, covered[n20] bool, conf[n20]).

    Gaps of a frame or more before, between and after events are filled (BOS, word space, EOS)
    and marked uncovered, unless the next event is that filler, which then starts at the gap;
    overlaps are clipped; tokens shorter than a frame get zero frames."""
    end_ms = n20 * 20.0
    ids, b, cov, conf = [], [0.0], [], []
    for e in sorted(events, key=lambda e: e.start_ms):
        s = float(min(max(e.start_ms, b[-1]), end_ms))
        fill = R.BOS_ID if not ids else SPACE_ID
        if s - b[-1] >= 20.0 and int(e.ph_id) != fill:   # an event that is the filler itself just starts earlier
            ids.append(fill)
            b.append(s)
            cov.append(False)
            conf.append(0)
        ids.append(int(e.ph_id))
        b.append(float(min(max(e.start_ms + e.dur_ms, b[-1]), end_ms)))
        cov.append(True)
        conf.append(int(e.conf_q8))
    if not ids or end_ms - b[-1] >= 20.0:
        ids.append(R.EOS_ID)
        b.append(end_ms)
        cov.append(False)
        conf.append(0)
    b[-1] = end_ms
    fb = np.clip(np.maximum.accumulate(np.round(np.asarray(b) / 20.0).astype(int)), 0, n20)
    fb[-1] = n20
    frames = np.diff(fb)
    covered = np.zeros(n20, bool)
    cf = np.zeros(n20)
    for k in range(len(ids)):
        covered[fb[k]:fb[k + 1]] = cov[k]
        cf[fb[k]:fb[k + 1]] = conf[k]
    return ids, frames, covered, cf


PROSODY_IDS = frozenset(range(2, 13))   # word space, punctuation, stress and length marks


def restore_prosody_frames(ids, frames, predicted):
    """Give zero-length prosody tokens the frames the voice expects.

    The voices were trained on Kokoro's timing, where a stress mark or a word space holds a few
    frames of its own (the voice predicts 1-4). C1's timeline (c1_phoneme/timeline.py) sends them
    at 1 ms, and a voice that sees them with no frames mumbles (C1-oracle WER 18% -> 6%, 4 clips).
    Each such token takes min(predicted, 3) frames from the phone after it (or before it, at the
    end), never leaving that phone with fewer than one frame."""
    frames = np.asarray(frames, int).copy()
    n = len(ids)
    for k in range(n):
        if ids[k] not in PROSODY_IDS or frames[k] > 0:
            continue
        want = int(min(max(predicted[k], 1), 3))
        for j in list(range(k + 1, n)) + list(range(k - 1, -1, -1)):
            if ids[j] in PROSODY_IDS:
                continue
            take = min(want, frames[j] - 1)
            if take > 0:
                frames[j] -= take
                frames[k] += take
            break
    return frames


def _inband_db(f0, rk, lo=300.0, hi=2700.0):
    """dB of (in-band harmonic power / all harmonic power) for each frame of a sotto parameter set."""
    out = np.zeros(len(f0))
    for i in range(len(f0)):
        fq = max(f0[i], 50.0)
        L = int(3900 // fq)
        fh = fq * np.arange(1, L + 1)
        p = 10 ** (np.interp(fh, A.KFREQ, rk[i]) / 10)
        m = (fh >= lo) & (fh <= hi)
        out[i] = 10 * np.log10(max(p[m].sum(), 1e-12) / max(p.sum(), 1e-12))
    return out


def _mask_per_frame(mask, events, n10):
    """block_ok_mask -> per 10 ms frame bool. Length n10: per frame; length len(events): per event;
    any other length: equal slices of the utterance."""
    if mask is None:
        return np.ones(n10, bool)
    mask = np.asarray(mask, bool)
    if len(mask) == n10:
        return mask.copy()
    out = np.ones(n10, bool)
    if len(mask) == len(events) and len(events):
        for e, ok in zip(events, mask):
            if not ok:
                a, b = int(e.start_ms // 10), int(-(-(e.start_ms + e.dur_ms) // 10))
                out[a:b] = False
        return out
    if len(mask) == 0:
        return out
    edges = np.linspace(0, n10, len(mask) + 1).astype(int)
    for k, ok in enumerate(mask):
        out[edges[k]:edges[k + 1]] = ok
    return out


class HybridSynth:
    """C6: implements nascosto.contracts.protocols.HybridSynth."""

    def __init__(self, cfg: C6Config | None = None):
        self.cfg = cfg or C6Config()
        self.last = {}            # internals of the last call, for tests and plots

    # ------------------------------------------------------------------ parameters
    def fuse(self, events, cues, n10, phon_ok):
        cfg = self.cfg
        n20 = -(-n10 // 2)
        nc = min(len(cues), n10)
        f0c = np.zeros(n10)
        vpc = np.zeros(n10)
        enc = np.full(n10, -60.0)
        snr = np.full(n10, -30.0)
        rkc = np.zeros((n10, N_RK_BANDS))
        rsc = np.full((n10, N_RK_BANDS), -30.0)
        for c in cues[:nc]:
            i = c.frame_idx
            if 0 <= i < n10:
                f0c[i], vpc[i], enc[i], snr[i] = c.f0_hz, c.voiced_prob, c.energy_db, c.snr_db
                rkc[i] = c.rk_db
                rsc[i] = c.rk_snr_db

        # TTS on the 20 ms grid, then repeated onto 10 ms
        if events:
            lag = D.VOICE_LAG_MS
            shifted = [PhonemeEvent(e.ph_id, e.start_ms + lag, e.dur_ms, e.conf_q8) for e in events]
            ids, frames, covered20, conf20 = events_to_frames(shifted, n20)
            x, predicted = D.token_states(ids, cfg.voice)
            frames = restore_prosody_frames(ids, frames, predicted)
            p = D.head_to_params(D.head_frames(x, frames, cfg.voice))
        else:
            ids, frames = [], np.zeros(0, int)
            covered20, conf20 = np.zeros(n20, bool), np.zeros(n20)
            p = {
                "f0": np.full(n20, 150.0),
                "en": np.full(n20, -60.0),
                "v": np.zeros((n20, 2), int),
                "rk": np.zeros((n20, N_RK_BANDS)),
                "pv": np.zeros(n20),
            }
        rep = np.arange(n10) // 2
        f0t = p["f0"][rep]
        ent = p["en"][rep]
        rkt = p["rk"][rep]
        vt = p["v"][rep, np.arange(n10) % 2] > 0
        pvt = np.where(vt, np.maximum(p["pv"][rep], 0.5), np.minimum(p["pv"][rep], 0.5))
        have = covered20[rep] & (conf20[rep] >= cfg.conf_min_q8) & phon_ok

        # band weights (cue reliability)
        wb = _sig((rsc - cfg.rk_snr_mid) / cfg.rk_snr_slope)
        speech = enc > (np.max(enc) - 40.0)

        # 2. adapt the voice to the talker
        if cfg.adapt_envelope and have.any():
            sel = have & speech
            w = wb * sel[:, None]
            num = (w * (rkc - rkt)).sum(0)
            den = w.sum(0)
            bias = np.where(den > 5.0, num / np.maximum(den, 1e-9), np.nan)
            okb = ~np.isnan(bias)
            if okb.any():
                bias = np.interp(np.arange(N_RK_BANDS), np.where(okb)[0], bias[okb])
                bias = np.clip(bias - bias.mean(), -12.0, 12.0)
                rkt = rkt + bias
        conf_v = (f0c > 0) & (vpc >= cfg.f0_vp_min)
        if conf_v.sum() >= 10 and (vt & have).sum() >= 10:
            reg = np.median(f0c[conf_v]) / np.median(f0t[vt & have])
        else:
            reg = 1.0
        f0t_a = np.clip(f0t * reg, 50.0, 500.0)

        # 3. fusion: envelope, band by band
        rkc_f = rkc.copy()
        wsum = wb.sum(1)
        off = np.where(wsum > 1e-3, (wb * (rkc - rkt)).sum(1) / np.maximum(wsum, 1e-9), 0.0)
        rkc_f = rkc - off[:, None]
        wb_eff = np.where(have[:, None], wb, 1.0)       # no phonemes: cues alone
        rk = wb_eff * rkc_f + (1.0 - wb_eff) * rkt
        rk = rk - rk.mean(1, keepdims=True)

        # pitch: cue where confident, adapted TTS elsewhere; octave-fold cue toward the TTS register
        f0 = np.where(conf_v, f0c, f0t_a)
        r = f0 / np.maximum(f0t_a, 1.0)
        f0 = np.where(conf_v & (r > 1.7), f0 / 2, f0)
        f0 = np.where(conf_v & (r < 0.6), f0 * 2, f0)
        # voicing: TTS knows the phoneme; the cue votes when the frame is clean
        we = _sig((snr - cfg.en_snr_mid) / cfg.en_snr_slope)
        pv = np.where(have, 0.7 * pvt + 0.3 * (we * vpc + (1 - we) * pvt), vpc)
        voiced = pv >= 0.5

        # energy: cue's in-band energy, mapped to full band through the fused envelope
        ib = _inband_db(f0, rk)
        en_cue_full = enc - ib
        sel = have & speech & (we > 0.5)
        goff = np.median(en_cue_full[sel] - ent[sel]) if sel.sum() >= 10 else 0.0
        en_tts = ent + goff
        en = np.where(have, we * en_cue_full + (1 - we) * en_tts, en_cue_full)
        # cue noise floor: frames the cue calls silence stay quiet even if TTS speaks
        en = np.minimum(en, np.where(have, en_tts + 6.0, en))
        self.last.update(
            f0=f0,
            en=en,
            rk=rk,
            voiced=voiced,
            have=have,
            wb=wb,
            snr=snr,
            reg=reg,
            ids=ids,
            frames=frames,
        )
        return f0, en, rk, voiced, have, snr

    # ------------------------------------------------------------------ audio
    @staticmethod
    def play(f0, en, rk, voiced, n16):
        n10 = len(en)
        e = np.arange(0, n10, 2)
        vh = np.stack([voiced[e], voiced[np.minimum(e + 1, n10 - 1)]], 1).astype(int)
        y8 = sotto_raw.synth(np.where(voiced[e], f0[e], 100.0), en[e], rk[e], vh)
        y = A.to16k(y8)[SYNTH_DELAY_16K:]
        return np.r_[y, np.zeros(max(0, n16 - len(y)))][:n16].astype(np.float32)

    def long_term_snr(self, cues, n10):
        """Channel SNR per frame: speech power (each cue's energy_db, power-averaged over a sliding
        window) over one noise level for the call (the median of energy_db - snr_db over frames
        whose snr_db is off its floor). Noise is taken as stationary within a call; a fade moves
        the speech power. So the blend follows the channel and not the syllables, and frames a
        demodulator floors (C5 reads silent frames as snr_db -30) don't swamp the noise estimate."""
        en = np.full(n10, -60.0)
        sn = np.full(n10, -30.0)
        for c in cues:
            if 0 <= c.frame_idx < n10:
                en[c.frame_idx] = c.energy_db
                sn[c.frame_idx] = c.snr_db
        ok = sn > -25.0
        noise_db = float(np.median((en - sn)[ok])) if ok.sum() >= 10 else float(np.median(en - sn))
        ps = 10 ** (en / 10)
        h = self.cfg.analog_window_frames // 2
        cs = np.concatenate([[0.0], np.cumsum(ps)])
        lo = np.clip(np.arange(n10) - h, 0, n10)
        hi = np.clip(np.arange(n10) + h + 1, 0, n10)
        mean = (cs[hi] - cs[lo]) / np.maximum(hi - lo, 1)
        return 10 * np.log10(np.maximum(mean, 1e-12)) - noise_db

    def switch(self, lt):
        """Analog (1) or synth (0) per frame. The call starts on the path its median SNR picks and
        switches only on a large, lasting change (fading), with hysteresis and a minimum dwell.
        A hard switch with a short crossfade, not a long blend: half analog plus half synth is two
        renderings of the same words at once (WER 26% at +10 dB against 7-10% for each alone), and
        even one switch mid-sentence cost the recogniser the rest of the sentence on some clips."""
        cfg = self.cfg
        g = np.zeros(len(lt))
        first = np.median(lt) if len(lt) else 0.0
        state = 1.0 if first >= cfg.analog_snr_mid else 0.0
        held = 0
        for i, v in enumerate(lt):
            held += 1
            if held >= cfg.min_dwell_frames:
                if state == 0.0 and v > cfg.analog_snr_hi:
                    state, held = 1.0, 0
                elif state == 1.0 and v < cfg.analog_snr_lo:
                    state, held = 0.0, 0
            g[i] = state
        return g

    def reconstruct(self, events: Sequence[PhonemeEvent], cues: Sequence[AnalogCue], pcm_rx: np.ndarray,
                    sr: int = 16000, block_ok_mask: Sequence[bool] | None = None) -> np.ndarray:
        if sr != 16000:
            raise ValueError("C6 runs at 16 kHz (contracts.SAMPLE_RATE_HZ)")
        cfg = self.cfg
        x = np.asarray(pcm_rx, np.float32)
        n16 = len(x)
        n10 = A.n_frames(n16)
        events = list(events)
        cues_list = list(cues)
        if events and cues_list and (
            cfg.rx_align == "always"
            or (cfg.rx_align == "auto" and AL.is_sparse_anchored(events))
        ):
            events = AL.align_to_cues(events, cues_list, n10, voice=cfg.voice)
        phon_ok = _mask_per_frame(block_ok_mask, events, n10)
        f0, en, rk, voiced, have, snr = self.fuse(events, cues_list, n10, phon_ok)
        syn = self.play(f0, en, rk, voiced, n16)
        ana, *_ = denoise.wiener(x)
        lt = self.long_term_snr(cues, n10)
        h = np.clip((lt - cfg.raw_snr_lo) / (cfg.raw_snr_hi - cfg.raw_snr_lo), 0.0, 1.0)
        hs = np.interp(np.arange(n16), np.arange(n10) * FRAME10 + FRAME10 / 2, h)
        ana = hs * x + (1.0 - hs) * ana
        if cfg.oob_fill > 0:
            ana = ana + cfg.oob_fill * outside_passband(syn)

        # 5. crossfade weight for the analog path, per 10 ms frame
        g_snr = self.switch(lt)
        g = np.where(have, g_snr, 1.0)
        nf = max(1, int(round(cfg.fade_ms / 10)))
        g = _smooth(g, 2 * nf + 1)
        gs = np.interp(np.arange(n16), np.arange(n10) * FRAME10 + FRAME10 / 2, g)
        out = gs * ana + (1.0 - gs) * syn
        self.last.update(
            g=g,
            syn=syn,
            ana=ana,
            lt=lt,
        )
        return out.astype(np.float32)

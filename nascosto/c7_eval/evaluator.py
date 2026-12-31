"""C7 per-clip evaluator (nascosto.contracts.QualityEvaluator). SPDX-License-Identifier: MIT

Signals (all mono, same sample rate):
    ref_pcm      the clean original speech
    raw_rx_pcm   raw analog SSB as received: the baseline Nascosto must beat. The runner passes
                 the unmarked original through the channel (it scores what a legacy receiver
                 hears of the marked signal separately, under "legacy")
    marked_pcm   the clean marked signal before the channel (None when nothing was embedded)
    boosted_pcm  the Nascosto receiver's output (None when there is no receiver yet)

Fields of EvalMetrics:
    stoi_* / pesq_*   STOI and narrow-band PESQ (P.862.1 at 8 kHz) against ref_pcm. ESTOI and
                      wide-band PESQ go in extra.
    wer_*             word error rate of the ASR transcript against ref_text, or, without
                      ref_text, against the ASR transcript of ref_pcm itself
    papr_delta_db     envelope PAPR(marked) - PAPR(ref)
    per_tx            PER of tx_events against ref_events
    raw_slot_ber      pre-FEC bit error rate over decided bits (erasures in extra)
    post_fec_bler     1 - good blocks / n_blocks_sent
    cfo_err_hz        mean |df_hat - cfo_hz| over voiced receive slots (or cues)
    pitch_gpe         gross pitch error of the cue f0 against a YIN track of ref_pcm

extra also carries the M1 transparency deltas (delta_stoi = 1 - stoi_marked,
delta_pesq = PESQ(ref, ref) - pesq_marked, delta_wer = wer_marked - wer of ref) and the
alignment lag of each signal. Every test signal is aligned to ref_pcm (within max_lag_ms)
before scoring.
"""
from __future__ import annotations

from typing import Any, Sequence

import numpy as np

from nascosto.contracts import (
    AnalogCue,
    ChannelConfig,
    DecodedBlock,
    EvalMetrics,
    PhonemeEvent,
    WmSlotRx,
    WmSlotTx,
)

from . import metrics as M
from .asr import Asr


class SpeechQualityEvaluator:
    """Implements nascosto.contracts.QualityEvaluator."""

    def __init__(self, asr: Asr | None = None, max_lag_ms: float = 50.0,
                 wide_band_pesq: bool = True):
        self.asr = asr
        self.max_lag_ms = max_lag_ms
        self.wide_band_pesq = wide_band_pesq
        self._ref_cache: dict[tuple[str, int], dict[str, Any]] = {}

    # ------------------------------------------------------------ cached per-clip reference
    def _ref(self, clip_id: str, ref: np.ndarray, sr: int) -> dict[str, Any]:
        key = (clip_id, len(ref))
        if key not in self._ref_cache:
            f0, _ = M.yin_f0(ref, sr)
            self._ref_cache[key] = {
                "pesq_self": M.pesq_score(ref, ref, sr, "nb"),
                "papr": M.papr_db(ref),
                "f0": f0,
                "text": self.asr.transcribe(M.resample(ref, sr, 16000)) if self.asr else None,
            }
        return self._ref_cache[key]

    def _score(self, tag: str, ref: np.ndarray, x: np.ndarray | None, sr: int,
               ref_text: str | None, extra: dict[str, Any]) -> tuple:
        if x is None:
            return None, None, None
        r, y, lag = M.align(ref, x, int(self.max_lag_ms * sr / 1000), sr)
        extra[f"lag_{tag}"] = lag
        s = M.stoi(r, y, sr)
        extra[f"estoi_{tag}"] = M.stoi(r, y, sr, extended=True)
        p = M.pesq_score(r, y, sr, "nb")
        if self.wide_band_pesq:
            extra[f"pesq_wb_{tag}"] = M.pesq_score(r, y, sr, "wb")
        w = None
        if self.asr is not None and ref_text is not None:
            hyp = self.asr.transcribe(M.resample(x, sr, 16000))
            extra[f"asr_{tag}"] = hyp
            w = M.wer(ref_text, hyp)
        return s, p, w

    def evaluate(
        self,
        clip_id: str,
        ref_pcm: np.ndarray,
        raw_rx_pcm: np.ndarray,
        marked_pcm: np.ndarray | None,
        boosted_pcm: np.ndarray | None,
        channel: ChannelConfig,
        sr: int = 16000,
        *,
        ref_text: str | None = None,
        tx_slots: Sequence[WmSlotTx] | None = None,
        rx_slots: Sequence[WmSlotRx] | None = None,
        blocks: Sequence[DecodedBlock] | None = None,
        n_blocks_sent: int | None = None,
        tx_payloads: Sequence[bytes] | None = None,
        cues: Sequence[AnalogCue] | None = None,
        ref_events: Sequence[PhonemeEvent] | None = None,
        tx_events: Sequence[PhonemeEvent] | None = None,
    ) -> EvalMetrics:
        """Compute STOI/PESQ/WER/PAPR and link metrics for one clip and channel point."""
        ref = np.asarray(ref_pcm, np.float64)
        rc = self._ref(clip_id, ref, sr)
        extra: dict[str, Any] = {}
        text = ref_text if ref_text is not None else rc["text"]
        if text is not None:
            extra["ref_text_source"] = "given" if ref_text is not None else "asr_of_ref"
            extra["ref_text"] = text
        wer_ref = None
        if self.asr is not None and ref_text is not None:
            wer_ref = M.wer(ref_text, rc["text"])
            extra["wer_ref"] = wer_ref
        elif self.asr is not None:
            wer_ref = 0.0

        s_raw, p_raw, w_raw = self._score("raw", ref, raw_rx_pcm, sr, text, extra)
        s_mk, p_mk, w_mk = self._score("marked", ref, marked_pcm, sr, text, extra)
        s_bo, p_bo, w_bo = self._score("boosted", ref, boosted_pcm, sr, text, extra)

        papr_delta = None
        if marked_pcm is not None:
            pm = M.papr_db(marked_pcm)
            if pm is not None and rc["papr"] is not None:
                papr_delta = pm - rc["papr"]
            if s_mk is not None:
                extra["delta_stoi"] = 1.0 - s_mk
            if p_mk is not None and rc["pesq_self"] is not None:
                extra["delta_pesq"] = rc["pesq_self"] - p_mk
            if w_mk is not None and wer_ref is not None:
                extra["delta_wer"] = w_mk - wer_ref

        per_tx = M.per(ref_events, tx_events) if (ref_events is not None and
                                                   tx_events is not None) else None

        ber = None
        if tx_slots is not None and rx_slots is not None:
            b = M.slot_ber(tx_slots, rx_slots)
            ber = b["ber"]
            extra["erasure_rate"] = b["erasure_rate"]
            extra["ber_erasure_half"] = b["ber_erasure_half"]
            extra["bits_sent"] = b["bits_sent"]

        bler = None
        if blocks is not None and n_blocks_sent is not None:
            bler = M.block_error_rate(blocks, n_blocks_sent, tx_payloads)
            extra["n_blocks_sent"] = n_blocks_sent
            extra["n_blocks_crc_ok"] = sum(1 for b in blocks if b.crc_ok)

        cfo_err = None
        df = []
        if rx_slots is not None:
            df = [s.df_hz for s in rx_slots if s.voiced_prob_q8 >= 128]
        if not df and cues is not None:
            df = [c.df_hz for c in cues if c.voiced_prob >= 0.5]
        if df:
            err = np.abs(np.asarray(df) - channel.cfo_hz)
            cfo_err = float(np.mean(err))
            extra["cfo_err_median_hz"] = float(np.median(err))

        gpe = None
        if cues is not None and len(cues):
            est = np.zeros(max(c.frame_idx for c in cues) + 1)
            for c in cues:
                est[c.frame_idx] = c.f0_hz if c.voiced_prob >= 0.5 else 0.0
            gpe = M.gross_pitch_error(rc["f0"], est)

        return EvalMetrics(
            clip_id=clip_id,
            channel=channel,
            stoi_raw=s_raw,
            stoi_marked=s_mk,
            stoi_boosted=s_bo,
            pesq_raw=p_raw,
            pesq_marked=p_mk,
            pesq_boosted=p_bo,
            wer_raw=w_raw,
            wer_marked=w_mk,
            wer_boosted=w_bo,
            per_tx=per_tx,
            raw_slot_ber=ber,
            post_fec_bler=bler,
            cfo_err_hz=cfo_err,
            pitch_gpe=gpe,
            papr_delta_db=papr_delta,
            extra=extra,
        )

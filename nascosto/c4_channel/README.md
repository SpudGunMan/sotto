# C4: HF SSB channel simulator

`HfSsbChannel` implements `nascosto.contracts.ChannelSim`. Same seed, same output, bit for bit.

```python
from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import ChannelConfig

ch = HfSsbChannel()                       # SSB filter in TX and RX, SNR vs mean signal power
cfg = ChannelConfig(snr_db=0.0, cfo_hz=50.0, filter_preset="ssb_crystal8",
                    fading_profile="watterson_good", seed=1)
rx = ch.apply(pcm16k, cfg)                # float32, same length, sample-aligned with pcm16k
parts = ch.apply_parts(pcm16k, cfg)       # also signal, noise, rx_signal, rx_noise, gains, info
```

Command line: `python -m nascosto.c4_channel in.flac out.wav --snr 0 --cfo 50 --fading watterson_mod`.

## Chain

TX filter -> Watterson fading -> carrier offset and phase -> AWGN -> RX filter -> optional AGC.

| Piece | Model |
|---|---|
| `ssb_dsp` | linear-phase Kaiser FIR, flat 300-2700 Hz, 60 dB stopband, flat group delay |
| `ssb_crystal8` | 8-pole crystal ladder as its low-pass equivalent (8th-order Chebyshev I, 1 dB ripple) shifted to 1500 Hz on the analytic signal; -17 dB at 200/2800 Hz, -37 dB at 0/3000 Hz; group delay 13-28 samples in band, 71 at 300 and 2700 Hz |
| Fading | ITU-R F.1487 two-path Watterson, Gaussian Doppler (spread = 2 sigma): good 0.5 ms/0.1 Hz, mod 1 ms/0.5 Hz, poor 2 ms/1 Hz |
| CFO | exact FFT-Hilbert shift: every partial moves by `cfo_hz`; random carrier phase from the seed when `cfo_hz != 0` |
| AWGN | in-band (300-2700 Hz) noise power set exactly to S / SNR; S = TX signal in-band power, whole-clip mean (or `snr_ref="active"`: active frames) |
| AGC | 5 ms attack / 300 ms release to -20 dBFS RMS, tanh soft clip `agc_clip_db` above |

Each filter's bulk delay (mean group delay over 500-2600 Hz) is removed, so slot boundaries
stay on the input's 512-sample grid; only the dispersion remains.
`snr_db >= 100` adds no noise, and the default `ChannelConfig()` returns the input unchanged.

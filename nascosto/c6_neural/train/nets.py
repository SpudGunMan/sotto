"""The two networks we train, in PyTorch; the receiver runs their ONNX copies. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import math

import torch
from torch import nn
import torch.nn.functional as F

from nascosto.c6_neural.features import BANDS, FINE_WINDOW, HI, HOP, LO, N_FFT, QUICK, QUICK_WINDOW

N_FEATURES = HI - LO + QUICK


class Block(nn.Module):
    """ConvNeXt: looks along time, then mixes the channels. film: (gain, offset) from what is known of the talker."""

    def __init__(self, dim: int, kernel: int = 7, dilation: int = 1, widen: int = 3):
        super().__init__()
        self.dw = nn.Conv1d(dim, dim, kernel, padding=dilation * (kernel // 2), dilation=dilation, groups=dim)
        self.n = nn.LayerNorm(dim)
        self.a = nn.Linear(dim, dim * widen)
        self.b = nn.Linear(dim * widen, dim)
        self.g = nn.Parameter(torch.full((dim,), 0.1))

    def forward(self, h, film=None):
        y = self.n(self.dw(h.transpose(1, 2)).transpose(1, 2))
        if film is not None:
            y = y * (1 + film[0]) + film[1]
        return h + self.g * self.b(F.gelu(self.a(y)))


class Features(nn.Module):
    """features.features() on a batch: [batch, samples] -> [batch, frames, N_FEATURES]"""

    def __init__(self):
        super().__init__()
        for name, a in (("fine", FINE_WINDOW), ("quick", QUICK_WINDOW), ("bands", BANDS)):
            self.register_buffer(name, torch.tensor(a, dtype=torch.float32), persistent=False)

    def forward(self, x):
        def stft(w):
            return torch.stft(x, N_FFT, HOP, window=w, return_complex=True, pad_mode="reflect").abs()
        fine = stft(self.fine)[:, LO:HI]
        quick = torch.einsum("kf,bft->bkt", self.bands, stft(self.quick).pow(2)).sqrt()
        out = []
        for a in (fine, quick):
            a = torch.log(a + 1e-3 * a.mean((1, 2), keepdim=True) + 1e-9)
            out.append((a - a.mean((1, 2), keepdim=True)) / a.std((1, 2), keepdim=True))
        return torch.cat(out, 1).transpose(1, 2)


class PlaceNet(nn.Module):
    """How well each frame of audio fits each phoneme of a sentence. Audio and text have an encoder each; the odds are
    dot products of what the two say. The last column is silence."""

    def __init__(self, dim: int = 256, key: int = 128, dilations=(1, 2, 4, 1, 2, 4, 8, 16, 1, 2)):
        super().__init__()
        self.i = nn.Linear(N_FEATURES, dim)
        self.enc = nn.ModuleList([Block(dim, 7, d) for d in dilations])
        self.qn, self.q, self.sil = nn.LayerNorm(dim), nn.Linear(dim, key), nn.Linear(dim, 1)
        self.pe, self.fl = nn.Embedding(64, dim), nn.Linear(4, dim)
        self.txt = nn.ModuleList([Block(dim, 5) for _ in range(4)])
        self.kn, self.k, self.du = nn.LayerNorm(dim), nn.Linear(dim, key), nn.Linear(dim, 1)

    def forward(self, audio, ids, marks, mask):
        """audio [B, T, N_FEATURES]; ids, mask [B, K]; marks [B, K, 4] -> odds [B, T, K + 1], log frames [B, K]"""
        h = self.i(audio)
        for b in self.enc:
            h = b(h)
        h = self.qn(h)
        t = self.pe(ids) * mask[..., None] + self.fl(marks)
        for b in self.txt:
            t = b(t) * mask[..., None]
        t = self.kn(t)
        odds = torch.einsum("btd,bkd->btk", self.q(h), self.k(t)).float() / math.sqrt(self.q.out_features)
        odds = odds.masked_fill(mask[:, None] == 0, -1e4)
        return torch.cat([odds, self.sil(h).float()], -1), self.du(t)[..., 0].float()


class MelNet(nn.Module):
    """Received audio + a phoneme for every frame -> the mel spectrum of clean speech."""

    def __init__(self, dim: int = 256, listen: int = 6, speak: int = 8):
        super().__init__()
        self.i = nn.Linear(N_FEATURES, dim)
        self.enc = nn.ModuleList([Block(dim, 7, (1, 2, 4)[k % 3]) for k in range(listen)])
        self.ph = nn.Linear(dim, 64)
        self.pe, self.fl, self.j = nn.Embedding(64, dim), nn.Linear(6, dim), nn.Linear(2 * dim, dim)
        self.dec = nn.ModuleList([Block(dim, 7, (1, 2, 4, 1)[k % 4]) for k in range(speak)])
        self.spl = nn.LayerNorm(4 * dim)
        self.sp = nn.Sequential(nn.Linear(4 * dim, dim), nn.GELU(), nn.Linear(dim, 2 * dim * speak))
        self.nl, self.o = nn.LayerNorm(dim), nn.Linear(dim, 100)

    def forward(self, audio, ids, flags):
        """audio [B, T, N_FEATURES], ids [B, T], flags [B, T, 6] -> mel [B, T, 100], phoneme odds by ear alone [B, T, 64]"""
        h = self.i(audio)
        for b in self.enc:
            h = b(h)
        z = self.j(torch.cat([h, self.pe(ids) + self.fl(flags)], -1))
        # the talker: mean and spread of everything heard while somebody speaks
        speech = ((ids > 9) | (ids == 1)).float()[..., None]
        n, both = speech.sum(1).clamp(min=1), torch.cat([h, z], -1)
        mean = (both * speech).sum(1) / n
        spread = (((both - mean[:, None]) ** 2 * speech).sum(1) / n + 1e-5).sqrt()
        film = self.sp(self.spl(torch.cat([mean, spread], -1))).view(len(z), len(self.dec), 2, 1, -1)
        for k, b in enumerate(self.dec):
            z = b(z, (film[:, k, 0], film[:, k, 1]))
        return self.o(self.nl(z)), self.ph(h)


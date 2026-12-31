"""The three networks as ONNX files, for the receiver.

    python -m nascosto.c6_neural.train.export VOCOS PLACE.pt MEL.pt OUT
    python -m nascosto.c6_neural.train.export VOCOS --filters               (only VOCOS/mel_filters.npy, for prepare.py)

VOCOS: config.yaml and pytorch_model.bin of charactr/vocos-mel-24khz (MIT). Needs torch, vocos and onnx.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import os
import sys

import numpy as np
import torch
from torch import nn

from .nets import N_FEATURES, MelNet, PlaceNet


class _Place(nn.Module):
    def __init__(self, net):
        super().__init__()
        self.net = net

    def forward(self, audio, ids, marks):
        odds, log_frames = self.net(audio, ids, marks, torch.ones_like(ids, dtype=torch.float32))
        return torch.log_softmax(odds, -1), log_frames


class _Mel(nn.Module):
    def __init__(self, net):
        super().__init__()
        self.net = net

    def forward(self, audio, ids, flags):
        return self.net(audio, ids, flags)[0].transpose(1, 2)


class _Vocos(nn.Module):
    """Vocos up to its spectrum: voice.py does the inverse transform."""

    def __init__(self, net):
        super().__init__()
        self.net = net

    def forward(self, mel):
        size, phase = self.net.head.out(self.net.backbone(mel)).transpose(1, 2).chunk(2, 1)
        size = torch.exp(size).clip(max=1e2)
        return size * torch.cos(phase), size * torch.sin(phase)


def _write(net, args, path, inputs: dict, outputs: dict) -> None:
    torch.onnx.export(net.eval(), args, path, input_names=list(inputs), output_names=list(outputs),
                      dynamic_axes={**inputs, **outputs}, opset_version=17, dynamo=False)


def main(argv: list[str]) -> None:
    from vocos import Vocos
    folder, *rest = argv
    vocos = Vocos.from_hparams(os.path.join(folder, "config.yaml"))
    vocos.load_state_dict(torch.load(os.path.join(folder, "pytorch_model.bin"), weights_only=True))
    if rest == ["--filters"]:
        np.save(os.path.join(folder, "mel_filters.npy"), vocos.feature_extractor.mel_spec.mel_scale.fb.numpy().T)
        return
    place, mel, out = PlaceNet(), MelNet(), rest[2]
    place.load_state_dict(torch.load(rest[0]))
    mel.load_state_dict(torch.load(rest[1]))
    os.makedirs(out, exist_ok=True)
    t, k = 200, 30
    audio, ids = torch.randn(1, t, N_FEATURES), torch.randint(13, 60, (1, k))
    with torch.no_grad():
        _write(_Place(place), (audio, ids, torch.zeros(1, k, 4)), os.path.join(out, "place.onnx"),
               {"audio": {1: "t"}, "ids": {1: "k"}, "marks": {1: "k"}}, {"odds": {1: "t", 2: "k1"}, "log_frames": {1: "k"}})
        _write(_Mel(mel), (audio, torch.randint(0, 64, (1, t)), torch.zeros(1, t, 6)), os.path.join(out, "mel.onnx"),
               {"audio": {1: "t"}, "ids": {1: "t"}, "flags": {1: "t"}}, {"mel": {2: "t"}})
        _write(_Vocos(vocos), (torch.randn(1, 100, t),), os.path.join(out, "vocos.onnx"),
               {"mel": {2: "t"}}, {"re": {2: "t"}, "im": {2: "t"}})


if __name__ == "__main__":
    main(sys.argv[1:])

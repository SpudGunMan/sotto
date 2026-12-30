"""Convert the word recognizer's model from NVIDIA's NeMo format to what sherpa-onnx reads.

    curl -LO https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi/resolve/main/stt_en_fastconformer_hybrid_large_streaming_multi.nemo
    pip install "nemo_toolkit[asr]" "torch==2.8.*" "torchaudio==2.8.*" "torchvision==0.23.*" onnx onnxruntime
    python nascosto/c1_phoneme/tools/export_words_model.py stt_en_fastconformer_hybrid_large_streaming_multi.nemo OUT

Leaves OUT/model.int8.onnx (132 MB) and OUT/tokens.txt, for CtcWords(OUT). Needs its own environment, 6 GB of disk and a
minute. The model is NVIDIA's, CC BY 4.0. --ahead: how far it listens ahead; more didn't make fewer errors here.
Follows sherpa-onnx's scripts/nemo/fast-conformer-hybrid-transducer-ctc/export-onnx-ctc.py (Apache-2.0).
SPDX-License-Identifier: Apache-2.0
"""
from __future__ import annotations

import argparse
import os

NAME = "stt_en_fastconformer_hybrid_large_streaming_multi"
AHEAD = {               # ms: steps of 80 ms
    0: 0,
    80: 1,
    480: 6,
    1040: 13,
}


def _second(x):
    return x[1] if isinstance(x, (list, tuple)) else x


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("nemo")
    ap.add_argument("out")
    ap.add_argument("--ahead", type=int, choices=sorted(AHEAD), default=80)
    a = ap.parse_args(argv)

    import nemo.collections.asr as nemo_asr
    import onnx
    from onnxruntime.quantization import QuantType, quantize_dynamic
    import torch

    os.makedirs(a.out, exist_ok=True)
    full, small = (os.path.join(a.out, f) for f in ("model.onnx", "model.int8.onnx"))
    m = nemo_asr.models.ASRModel.restore_from(a.nemo, map_location="cpu")
    enc = m.encoder
    enc.set_default_att_context_size([70, AHEAD[a.ahead]])
    m.change_decoding_strategy(decoder_type="ctc")
    m.eval()
    with open(os.path.join(a.out, "tokens.txt"), "w", encoding="utf-8") as f:
        pieces = list(m.joint.vocabulary) + ["<blk>"]
        f.writelines(f"{s} {i}\n" for i, s in enumerate(pieces))
    m.set_export_config({"decoder_type": "ctc", "cache_support": True})
    with torch.no_grad():
        m.export(full)

    cfg, layers = enc.streaming_cfg, len(enc.layers)
    chunk = _second(cfg.chunk_size)
    norm = m.cfg.preprocessor.normalize
    meta = {
        "vocab_size": m.decoder.vocab_size,
        "window_size": chunk + _second(cfg.pre_encode_cache_size),
        "chunk_shift": chunk,
        "normalize_type": "" if norm == "NA" else norm,
        "cache_last_channel_dim1": layers,
        "cache_last_channel_dim2": cfg.last_channel_cache_size,
        "cache_last_channel_dim3": enc.d_model,
        "cache_last_time_dim1": layers,
        "cache_last_time_dim2": enc.d_model,
        "cache_last_time_dim3": enc.conv_context_size[0],
        "subsampling_factor": 8,
        "model_type": "EncDecHybridRNNTCTCBPEModel",
        "version": "1",
        "model_author": "NVIDIA NeMo",
        "url": f"https://huggingface.co/nvidia/{NAME}",
        "license": "CC BY 4.0",
        "comment": f"Only the CTC branch, {a.ahead} ms ahead, 8 bits",
    }
    model = onnx.load(full)
    del model.metadata_props[:]
    for k, v in meta.items():
        model.metadata_props.add(key=k, value=str(v))
    onnx.save(model, full)
    quantize_dynamic(model_input=full, model_output=small, weight_type=QuantType.QUInt8)
    os.remove(full)
    print(f"{small}: {os.path.getsize(small) / 1e6:.0f} MB")


if __name__ == "__main__":
    main()

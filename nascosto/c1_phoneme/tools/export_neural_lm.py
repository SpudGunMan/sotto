"""Export a small Hugging Face causal LM (default: SmolLM2-135M, Apache-2.0) to a compact KV-cached
int8 ONNX model + standalone BPE table for NeuralWordLM.

    pip install torch transformers onnx onnxruntime onnxscript
    python nascosto/c1_phoneme/tools/export_neural_lm.py OUT

Leaves OUT/lm.int8.onnx (~125 MB) and OUT/bpe.json (~1 MB), for NeuralWordLM(OUT).
The LM head is pruned to lowercase English word-stream tokens ([a-z' ]+) plus EOS so the model
spends zero probability mass on uppercase, punctuation, code, or non-ASCII tokens.
At runtime NeuralWordLM needs only numpy and onnxruntime.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import json
import os
import re

DEFAULT_MODEL = "HuggingFaceTB/SmolLM2-135M"
ALLOWED_RE = re.compile(r"^[a-z' ]+$")


def _export(model_name: str, out_dir: str, quantize: bool = True) -> None:
    import onnx
    from onnxruntime.quantization import QuantType, quantize_dynamic
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from transformers.cache_utils import DynamicCache

    os.makedirs(out_dir, exist_ok=True)
    tok = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name, dtype=torch.float32)
    model.eval()

    cfg = model.config
    n_layers = int(cfg.num_hidden_layers)
    n_kv_heads = int(getattr(cfg, "num_key_value_heads", cfg.num_attention_heads))
    head_dim = int(getattr(cfg, "head_dim", cfg.hidden_size // cfg.num_attention_heads))
    vocab_size = int(cfg.vocab_size)
    bos_id = int(tok.bos_token_id if tok.bos_token_id is not None else tok.eos_token_id)
    eos_id = int(tok.eos_token_id)

    # Keep only lowercase word-stream tokens [a-z' ]+ plus EOS
    orig_ids: list[int] = []
    tokens: list[str] = []
    eos_idx = -1
    for i in range(vocab_size):
        if i == eos_id:
            eos_idx = len(orig_ids)
            orig_ids.append(i)
            tokens.append("")
            continue
        s = tok.decode([i])
        if s and ALLOWED_RE.match(s):
            orig_ids.append(i)
            tokens.append(s)

    if eos_idx < 0:
        raise RuntimeError(f"EOS token {eos_id} not found in vocab")

    # Extract BPE merges from tokenizer.json for zero-dependency runtime tokenization
    tok_json = json.loads(tok.backend_tokenizer.to_str())
    raw_merges = tok_json.get("model", {}).get("merges", [])
    merges: list[str] = []
    for m in raw_merges:
        if isinstance(m, str):
            merges.append(m)
        elif isinstance(m, (list, tuple)) and len(m) == 2:
            merges.append(f"{m[0]} {m[1]}")

    # Map GPT-2/SmolLM byte-level space symbol (Ġ) to actual space for pure-Python BPE
    vocab_map = tok_json.get("model", {}).get("vocab", {})
    allowed_set = set(orig_ids)
    raw_vocab = {k: v for k, v in vocab_map.items() if v in allowed_set}

    meta = {
        "model_name": model_name,
        "bos_id": bos_id,
        "eos_id": eos_id,
        "eos_idx": eos_idx,
        "n_layers": n_layers,
        "n_kv_heads": n_kv_heads,
        "head_dim": head_dim,
        "orig_ids": orig_ids,
        "tokens": tokens,
        "raw_vocab": raw_vocab,
        "merges": merges,
    }
    bpe_path = os.path.join(out_dir, "bpe.json")
    with open(bpe_path, "w", encoding="utf-8") as f:
        json.dump(meta, f)

    # Prune lm_head to the allowed subset so ONNX is smaller and faster
    keep = torch.tensor(orig_ids, dtype=torch.long)
    pruned_head = torch.nn.Linear(cfg.hidden_size, len(orig_ids), bias=False)
    with torch.no_grad():
        pruned_head.weight.copy_(model.lm_head.weight[keep])

    class StepWrapper(torch.nn.Module):
        def __init__(self, base, head):
            super().__init__()
            self.base = base
            self.head = head

        def forward(self, input_ids: torch.Tensor, position_ids: torch.Tensor, *past_kv: torch.Tensor):
            cache = DynamicCache()
            for layer_idx in range(n_layers):
                cache.update(past_kv[2 * layer_idx], past_kv[2 * layer_idx + 1], layer_idx)
            out = self.base(
                input_ids=input_ids,
                position_ids=position_ids,
                past_key_values=cache,
                use_cache=True,
                return_dict=True,
            )
            logits = self.head(out.last_hidden_state[:, -1, :])  # [1, n_allowed]
            present = []
            for layer_idx in range(n_layers):
                k, v = out.past_key_values.layers[layer_idx].keys, out.past_key_values.layers[layer_idx].values
                present.append(k)
                present.append(v)
            return (logits, *present)

    wrapper = StepWrapper(model.model, pruned_head).eval()

    # Dummy inputs for tracing: 1 token with past_len=2
    dummy_ids = torch.tensor([[bos_id]], dtype=torch.long)
    dummy_pos = torch.tensor([[2]], dtype=torch.long)
    dummy_past = []
    input_names = [
        "input_ids",
        "position_ids",
    ]
    output_names = [
        "logits",
    ]
    dynamic_axes = {}
    for layer_idx in range(n_layers):
        dummy_past.append(torch.zeros((1, n_kv_heads, 2, head_dim), dtype=torch.float32))
        dummy_past.append(torch.zeros((1, n_kv_heads, 2, head_dim), dtype=torch.float32))
        kn, vn = f"past_k_{layer_idx}", f"past_v_{layer_idx}"
        pkn, pvn = f"present_k_{layer_idx}", f"present_v_{layer_idx}"
        input_names.extend([kn, vn])
        output_names.extend([pkn, pvn])
        dynamic_axes[kn] = {2: "past_len"}
        dynamic_axes[vn] = {2: "past_len"}
        dynamic_axes[pkn] = {2: "total_len"}
        dynamic_axes[pvn] = {2: "total_len"}

    full_path = os.path.join(out_dir, "lm.onnx")
    with torch.no_grad():
        torch.onnx.export(
            wrapper,
            (dummy_ids, dummy_pos, *dummy_past),
            full_path,
            input_names=input_names,
            output_names=output_names,
            dynamic_axes=dynamic_axes,
            opset_version=17,
            dynamo=False,
        )

    if quantize:
        q_path = os.path.join(out_dir, "lm.int8.onnx")
        quantize_dynamic(
            model_input=full_path,
            model_output=q_path,
            weight_type=QuantType.QUInt8,
        )
        os.remove(full_path)
        # Clean up any external data file left by full export
        ext = full_path + ".data"
        if os.path.exists(ext):
            os.remove(ext)
        print(f"{q_path}: {os.path.getsize(q_path) / 1e6:.1f} MB ({len(orig_ids)}/{vocab_size} tokens)")
    else:
        print(f"{full_path}: {os.path.getsize(full_path) / 1e6:.1f} MB ({len(orig_ids)}/{vocab_size} tokens)")
    print(f"{bpe_path}: {os.path.getsize(bpe_path) / 1e6:.2f} MB")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", help="Output directory for lm.int8.onnx and bpe.json")
    ap.add_argument("--model", default=DEFAULT_MODEL, help=f"Hugging Face model ID (default: {DEFAULT_MODEL})")
    ap.add_argument("--fp32", action="store_true", help="Keep fp32 ONNX instead of dynamic int8 quantization")
    a = ap.parse_args(argv)
    _export(a.model, a.out, quantize=not a.fp32)


if __name__ == "__main__":
    main()

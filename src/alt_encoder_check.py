"""Bài 6 QUEUE item 11 (optional, stub): can the secondary video encoders be used on one RTX 3060 (12 GB)?
Checks hub metadata only (no weight download): repository exists, weight file sizes, whether custom remote code is required,
and a rough fp16 inference memory estimate (2 x weights + activations for batch 2 x 16 frames). Prints a JSON verdict.
  V-JEPA 2  : facebook/vjepa2-vitl-fpc64-256 - native in transformers (VJEPA2Model); run with
              feats.py --set {luna25,nlst,lidc,cir} --encoder vjepa2 --views all   (input 16 frames resized to 256 px).
  VideoMAE v2: OpenGVLab/VideoMAEv2-Base - hub code needs trust_remote_code=True (executes repository code). NOT enabled in
              feats.py; needs an explicit decision (review the remote code first) before it is added.
-> results/alt_encoder_check.json"""
import json, sys
from huggingface_hub import HfApi

CANDS = {"vjepa2": "facebook/vjepa2-vitl-fpc64-256", "videomaev2": "OpenGVLab/VideoMAEv2-Base"}


def main():
    api = HfApi(); out = {}
    for k, rid in CANDS.items():
        try:
            info = api.model_info(rid, files_metadata=True); files = {s.rfilename: (s.size or 0) for s in info.siblings}
            w = sum(v for f, v in files.items() if f.endswith((".safetensors", ".bin", ".pth")) and "optimizer" not in f)
            remote = any(f.endswith(".py") for f in files) and not k == "vjepa2"
            gb = w / 1e9; est = 0.5 * gb + 2.0  # assumes fp32 weights on the hub -> fp16 in memory, + ~2 GB activations (batch 2 x 16 frames)
            out[k] = dict(repo=rid, weight_GB_on_hub=round(gb, 2), needs_remote_code=bool(remote), est_fp16_inference_GB=round(est, 1), fits_12GB=bool(est < 11), library=getattr(info, "library_name", None))
        except Exception as e:
            out[k] = dict(repo=rid, error=str(e)[:200])
    json.dump(out, open("/home/smart/paper6/results/alt_encoder_check.json", "w"), indent=1); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()

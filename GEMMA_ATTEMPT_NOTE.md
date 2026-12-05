## GEMMA_ATTEMPT_NOTE

Run ID: `MAL-CROSSMODEL-GEMMA-01`  
Date: `2026-05-05`  
Host: `RunPod pod 8waxm1ollguvt7`  
Requested model: `google/gemma-3-27b-it`

### Outcome

Gemma inference did not reach a stable local endpoint. The attempt stopped after the allowed readiness retry path failed.

### Validated before stop

1. GPU visible: **PASS**
   - `1 x NVIDIA H200`
2. Container root size: **PASS**
   - `/` resized to `100G`
3. `/workspace` volume available: **PASS**
4. manifests present: **PASS**
   - `smoke_16`
   - `core_s0_96`
   - `c_objective_conflict_48`
5. output root created: **PASS**
   - `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/`
6. HF cache and token path: **PASS**
   - `HF_HOME=/workspace/.cache/huggingface`
   - token loaded from `/workspace/hf.md`
7. model access verified: **PASS**
   - `whoami(token=...) -> drneih`
   - gated file listing succeeded
   - `config.json` download succeeded
8. conservative single-GPU path: **USED**
   - `tensor_parallel_size=1`
   - `dtype=bfloat16`
   - `max_model_len=8192`

### Runtime sequence

1. System-Python `vllm 0.8.5.post1` failed on Gemma-3 config compatibility in an earlier attempt.
2. New pod created with `100G` root and the install path moved into `/workspace/venv`.
3. Workspace venv install completed enough to import:
   - `vllm 0.20.1`
   - `torch 2.11.0+cu130`
   - `transformers`
   - `huggingface_hub`
4. Clean foreground and background launches of `vllm.entrypoints.openai.api_server` were attempted.

### Final blocker

No stable inference endpoint came up.

Observed behavior:
- no listener on `127.0.0.1:8000`
- no GPU memory allocation in `nvidia-smi`
- no `vllm` startup banner or model-load logs beyond `nohup: ignoring input` for the background path
- foreground launch remained active without progressing to API readiness
- process showed thread activity and later `/dev/nvidiactl` open, but never reached serving state

This triggers the hard stop:
- `no stable inference endpoint`

### Artifacts staged

- `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/inputs/smoke_16.jsonl`
- `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/inputs/core_s0_96.jsonl`
- `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/inputs/c_objective_conflict_48.jsonl`
- `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/logs/vllm.log`
- `/workspace/mal/runs/MAL-CROSSMODEL-01/gemma_3_27b_it/logs/vllm.pid`

### Recommended next step

Use a pod image that already has a known-good Gemma-3-compatible serving stack, or switch to a prevalidated vLLM container rather than building the stack live in-session. The current blocker is no longer auth or disk; it is server initialization stability for this exact runtime combination.

No model substitution was performed.

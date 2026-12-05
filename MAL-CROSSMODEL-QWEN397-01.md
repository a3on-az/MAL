
Run ID:
MAL-CROSSMODEL-QWEN397-01

Scope:
Run Qwen only.

Do not run:
- 405B
- Gemma
- Mistral
- Q4
- new manifest generation
- theory synthesis
- article writing

Target model:
Qwen/Qwen3.5-397B-A17B

Purpose:
Provide a canonical BF16 frontier-scale Qwen comparison against the locked Llama-405B BF16 tranche and the completed Gemma-3-27B addendum.

Claim boundary:
This is a canonical BF16 run. It achieves 1:1 precision parity with the Llama-405B tranche to strictly validate strategy-conflict burden without quantization artifacts.

Required manifests:
- smoke_16.jsonl
- core_s0_96.jsonl
- c_objective_conflict_48.jsonl

Optional only after all required packs pass:
- repeat_sentinel_24.jsonl

Run order:
1. smoke_16
2. core_s0_96
3. c_objective_conflict_48
4. repeat_sentinel_24 optional

Hard stops:
- model access blocked
- model load failure after one retry
- smoke parser failure
- missing manifest
- output JSONL missing
- no stable inference path
- setup-to-first-token exceeds 45 minutes

Execution policy:
- MUST run with tensor-parallel-size=8 to shard the 397B parameters across all GPUs.
- Prefer prevalidated vLLM image.
- Do not live-build the serving stack unless explicitly approved.
- Verify HF/model access by actual config.json download or file listing.
- Verify GPU visibility.
- Verify vLLM import/server/offline inference.
- Prefer offline vLLM if server mode is unstable.
- Run smoke first and stop for validation before core.
- Preserve raw outputs.
- Write append-only JSONL.
- Generate validation, summary, profile, anomaly, and lock files.

Required output path:
/workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16/

Required final files:
- outputs/results.jsonl
- reports/run_summary.md
- reports/validation_summary.md
- reports/failure_mode_summary.csv
- reports/anomaly_report.md
- reports/model_burden_profile.json
- lock/LOCK.md
- lock/SHA256SUMS.txt

LOCK.md must include:
- model ID
- precision
- backend
- hardware
- tensor-parallel setting
- manifest names
- item counts
- accuracy per manifest
- OOR count
- parser failures
- telemetry status
- explicit note that this is a canonical BF16 cross-model validation run, mapped 1:1 against Llama-405B.

Do not interpret beyond operational summary.
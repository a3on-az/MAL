# MAL-CROSSMODEL-01 Model Run Matrix

Generated: 2026-05-04T03:57:12Z
Scope: CPU-only materialization of per-model per-alias run directories. No GPU, model download, or inference was started.

## Status summary
- READY: 3 model alias(es)
- BLOCKED_PENDING_MODEL_ID_POLICY: 1 model alias(es)

## Model details
### qwen_32b
- family: Qwen
- status: READY
- backend_preference: vllm
- dtype: bfloat16
- gpu_target: 1x_H200

### ministral_3_14b_instruct_bf16
- family: Mistral
- status: READY
- backend_preference: vllm
- dtype: bfloat16
- gpu_target: 1x_H200

### gemma_27b
- family: Gemma
- status: READY
- backend_preference: vllm
- dtype: bfloat16
- gpu_target: 1x_H200

### llama_405b_fp8
- family: Llama
- status: BLOCKED_PENDING_MODEL_ID_POLICY
- backend_preference: vllm_or_compatible
- dtype: fp8
- gpu_target: 1x_H200
- candidate_model_id: meta-llama/Llama-3.1-405B-Instruct-FP8
- candidate_source: /workspace/mal/source_archives/claude_runtime_2026-05-02/outputs/MAL-405B-CHAR-01-FP8/run.yaml
- block_reason: 02_MODEL_LIST.yaml marks optional_405b model_id as TBD. Archived FP8 runs indicate a candidate artifact, but policy forbids silent substitution.


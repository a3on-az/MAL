# H200 Launch Note

Generated: 2026-05-04T03:57:12Z

## Hardware decision
- Selected runtime target: `1x_H200`
- Reason: B200 unavailable; H200 available and appropriately sized for the restored Qwen + Ministral + Gemma cross-model tranche.

## Ready models retargeted
- `qwen_32b`
- `ministral_3_14b_instruct_bf16`
- `gemma_27b`

## Runtime shape
- `tensor_parallel_size: 1`
- `gpu_count: 1`
- `gpu_type: H200`
- `gpu_target: 1x_H200`

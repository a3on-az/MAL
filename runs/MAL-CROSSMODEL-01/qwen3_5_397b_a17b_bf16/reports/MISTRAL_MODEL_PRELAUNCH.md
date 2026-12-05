# Mistral Model Prelaunch Check

Generated: 2026-05-04T03:57:12Z (instance local rebuild pass)

## Accepted model
- model_alias: `ministral_3_14b_instruct_bf16`
- model_id: `mistralai/Ministral-3-14B-Instruct-2512-BF16`
- family: `Mistral`
- dtype: `bfloat16`
- backend: `vllm`

## Prelaunch verification
1. Metadata access
- Hugging Face model metadata endpoint and tokenizer config were previously verified reachable.

2. vLLM compatibility
- Treat `vllm >= 1.12.0` and `mistral_common >= 1.8.6` as the required baseline before launch.

3. Mistral-specific tokenizer/config flags
- Use `--tokenizer_mode mistral --config_format mistral --load_format mistral`.

4. No silent substitution
- Do not substitute a different Mistral model without updating `02_MODEL_LIST.yaml`.

## Failure policy
If this exact model fails to load at GPU runtime, mark `MISTRAL_MODEL_BLOCKED` and continue with Qwen + Gemma.

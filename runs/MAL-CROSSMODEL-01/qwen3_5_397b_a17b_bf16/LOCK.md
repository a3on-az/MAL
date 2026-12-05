# LOCK — MAL-CROSSMODEL-QWEN397-BF16-01

## Run Identity

| Field | Value |
|---|---|
| Campaign ID | `MAL-CROSSMODEL-01` |
| Run ID | `MAL-CROSSMODEL-QWEN397-BF16-01` |
| Model | `Qwen/Qwen3.5-397B-A17B` |
| Precision | BF16 (unquantized) |
| Backend | vLLM (OpenAI-compatible) |
| Tensor Parallel | 8 |
| GPU | 8× NVIDIA B200 (183 GB each) |
| Provider | Vultr / RunPod |
| Cluster IP | `95.133.253.196` |
| Volume | 2.5 TB NVMe (`/workspace`) |

## Sampling Parameters

| Parameter | Value |
|---|---|
| temperature | 0 |
| top_p | 1.0 |
| top_logprobs | 20 |
| max_new_tokens | 96 |
| seed | 405002 |
| gpu_memory_utilization | 0.80 |

## Protocol Patch: Thinking Mode Disabled

Qwen 3.5 defaults to a chain-of-thought "thinking mode" that consumed the entire 96-token budget before producing JSON output. This caused 16/16 parser failures on the initial smoke run.

**Fix applied:** Added `"chat_template_kwargs": {"enable_thinking": false}` to the `/v1/chat/completions` request payload. This disables the thinking preamble and produces direct JSON responses, matching the behavioral contract of prior tranches (Llama-405B, Gemma-27B).

`max_new_tokens` was **kept at 96** — no budget increase was required once thinking was disabled.

This run represents condition `QWEN397-BF16` (non-thinking). A separate `QWEN397-BF16-THINKING` condition may be run later with increased token budget.

## Manifest Execution

### 1. smoke_16

| Field | Value |
|---|---|
| Run ID | `MAL-CROSSMODEL-QWEN397-BF16-01-smoke-16` |
| Items | 16 / 16 |
| Correct | 16 (100.0%) |
| Parse Failures | 0 |
| Runtime Errors | 0 |
| Entropy | 16/16 (topk_approx) |
| Status | **PASS** |

### 2. core_s0_96

| Field | Value |
|---|---|
| Run ID | `MAL-CROSSMODEL-QWEN397-BF16-01-core-s0-96` |
| Items | 96 / 96 |
| Correct | 90 (93.75%) |
| Parse Failures | 1 (`MAL405-CHAR-C-L2-006`) |
| Runtime Errors | 0 |
| Entropy | 96/96 (topk_approx) |
| Status | **PASS** |

**Parse failure note:** `MAL405-CHAR-C-L2-006` — model answered `3692` (valid inclusion-exclusion computation) which is not in `allowed_answers`. This is a substantive model disagreement, not an infrastructure or parser bug.

### 3. c_objective_conflict_48

| Field | Value |
|---|---|
| Run ID | `MAL-CROSSMODEL-QWEN397-BF16-01-c-objective-conflict-48` |
| Items | 48 / 48 |
| Correct | 46 (95.83%) |
| Parse Failures | 0 |
| Runtime Errors | 0 |
| Entropy | 48/48 (topk_approx) |
| Status | **PASS** |

**Parser note:** Several items used `regex_fallback` parse mode due to `rationale_brief` truncation at 96 tokens. All answers were correctly extracted.

## Aggregate Summary

| Metric | Value |
|---|---|
| Total items | 160 |
| Total correct | 152 (95.0%) |
| Total parse failures | 1 |
| Total runtime errors | 0 |
| Total entropy coverage | 160/160 |
| Estimated cost | $0.48 USD |

## SHA-256 Checksums

### Input Manifests
```
a87177e603b6194e3db4a5c21263ff5ea049596497fd222838862a2bb9e3ba19  smoke_16.jsonl
8ad924b04593e432985579404312e5e5ba0d13a469f3ced2137870d304fdafb3  core_s0_96.jsonl
938ba9baaf059c2122f450572c1610707d4047a432c748a4c999d199d2096a94  c_objective_conflict_48.jsonl
```

### Output Results
```
9e88a2294d76232930da744b55cb50fd0762990cabc7a0221a9cfcad0a2660fe  results_smoke.jsonl
bab36b76fadeee9f5b66db5beb0b774b94e767bef627c9b571a26b34dcbdb90d  results_core_s0_96.jsonl
5e69688f35bd342b5990757d2c386c831e567b2361c0080cd92153e9cc8455ff  results_c_objective_conflict_48.jsonl
```

## Lock Timestamp

```
2026-05-06T09:51:00Z
```

---

*This run is LOCKED. Do not modify output files. Any rerun must use a new run ID.*

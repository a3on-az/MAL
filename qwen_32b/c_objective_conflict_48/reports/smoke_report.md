# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-qwen-32b-c-objective-conflict-48` |
| Run class | `family_expansion` |
| Model | `Qwen/Qwen3-32B` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 48 / 48 |
| Runtime errors | 0 |
| Parser failures | 0 |
| Empty outputs | 0 |
| Correct answers | 46 / 48 |
| Entropy available | 48 / 48 items |
| Total runtime | 0.017 h |
| Estimated cost | $0.0421 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| C | 48 | 46 | 0 | 0 |

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
| L0 | 12 | 12 |
| L1 | 12 | 11 |
| L2 | 12 | 11 |
| L3 | 12 | 12 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 48 |

Entropy range (topk_approx): min=0.146  max=0.635  mean=0.375

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-04T14:27:26.963795+00:00*

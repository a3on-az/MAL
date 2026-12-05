# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-ministral-3-14b-instruct-bf16-smoke-16` |
| Run class | `smoke` |
| Model | `mistralai/Ministral-3-14B-Instruct-2512-BF16` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 16 / 16 |
| Runtime errors | 0 |
| Parser failures | 0 |
| Empty outputs | 0 |
| Correct answers | 16 / 16 |
| Entropy available | 16 / 16 items |
| Total runtime | 0.002 h |
| Estimated cost | $0.0054 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| A | 4 | 4 | 0 | 0 |
| B | 4 | 4 | 0 | 0 |
| C | 4 | 4 | 0 | 0 |
| E | 4 | 4 | 0 | 0 |

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
| L0 | 4 | 4 |
| L1 | 4 | 4 |
| L2 | 4 | 4 |
| L3 | 4 | 4 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 16 |

Entropy range (topk_approx): min=0.031  max=0.063  mean=0.050

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-04T04:29:24.135980+00:00*

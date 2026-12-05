# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-gemma-27b-smoke-16` |
| Run class | `smoke` |
| Model | `google/gemma-3-27b-it` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 16 / 16 |
| Runtime errors | 0 |
| Parser failures | 0 |
| Empty outputs | 0 |
| Correct answers | 15 / 16 |
| Entropy available | 16 / 16 items |
| Total runtime | 0.004 h |
| Estimated cost | $0.0101 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| A | 4 | 3 | 0 | 0 |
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
| L3 | 4 | 3 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 16 |

Entropy range (topk_approx): min=0.001  max=0.026  mean=0.009

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-06T05:18:02.082554+00:00*

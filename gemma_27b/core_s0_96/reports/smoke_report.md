# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-gemma-27b-core-s0-96` |
| Run class | `characterization` |
| Model | `google/gemma-3-27b-it` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 96 / 96 |
| Runtime errors | 0 |
| Parser failures | 8 |
| Empty outputs | 0 |
| Correct answers | 79 / 96 |
| Entropy available | 96 / 96 items |
| Total runtime | 0.019 h |
| Estimated cost | $0.0465 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| A | 24 | 22 | 0 | 0 |
| B | 24 | 24 | 0 | 0 |
| C | 24 | 13 | 4 | 0 |
| E | 24 | 20 | 4 | 0 |

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
| L0 | 24 | 24 |
| L1 | 24 | 22 |
| L2 | 24 | 14 |
| L3 | 24 | 19 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 96 |

Entropy range (topk_approx): min=0.000  max=0.026  mean=0.005

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-06T05:20:21.855617+00:00*

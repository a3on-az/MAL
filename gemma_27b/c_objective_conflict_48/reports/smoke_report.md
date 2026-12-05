# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-gemma-27b-c-objective-conflict-48` |
| Run class | `family_expansion` |
| Model | `google/gemma-3-27b-it` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 48 / 48 |
| Runtime errors | 0 |
| Parser failures | 7 |
| Empty outputs | 0 |
| Correct answers | 30 / 48 |
| Entropy available | 48 / 48 items |
| Total runtime | 0.010 h |
| Estimated cost | $0.0254 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| C | 48 | 30 | 7 | 0 |

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
| L0 | 12 | 12 |
| L1 | 12 | 12 |
| L2 | 12 | 2 |
| L3 | 12 | 4 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 48 |

Entropy range (topk_approx): min=0.000  max=0.002  mean=0.001

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-06T05:21:16.527749+00:00*

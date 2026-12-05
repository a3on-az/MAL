# MAL-405B-SMOKE-01 Report

## Status

**PASS**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `MAL-CROSSMODEL-01-qwen-32b-core-s0-96` |
| Run class | `characterization` |
| Model | `Qwen/Qwen3-32B` |
| Backend | `vllm` |
| GPU node | H200 × 1 (RunPod) |
| Items completed | 96 / 96 |
| Runtime errors | 0 |
| Parser failures | 2 |
| Empty outputs | 0 |
| Correct answers | 90 / 96 |
| Entropy available | 96 / 96 items |
| Total runtime | 0.032 h |
| Estimated cost | $0.0785 USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
| A | 24 | 23 | 0 | 0 |
| B | 24 | 23 | 0 | 0 |
| C | 24 | 20 | 2 | 0 |
| E | 24 | 24 | 0 | 0 |

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
| L0 | 24 | 24 |
| L1 | 24 | 21 |
| L2 | 24 | 21 |
| L3 | 24 | 24 |

---

## Entropy Distribution

| Mode | Count |
|------|------:|
| topk_approx | 96 |

Entropy range (topk_approx): min=0.209  max=0.623  mean=0.406

---

## Recommendation

**Proceed to MAL-405B-CHAR-01.** All smoke gates cleared. Infrastructure validated.

---

*Generated: 2026-05-04T14:25:04.989159+00:00*

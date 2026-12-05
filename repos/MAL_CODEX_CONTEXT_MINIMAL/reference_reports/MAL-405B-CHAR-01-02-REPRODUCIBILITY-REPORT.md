# MAL-405B-CHAR-01 vs CHAR-02 Reproducibility Report

**Generated:** 2026-04-29  
**Runs compared:** MAL-405B-CHAR-01-BF16 / MAL-405B-CHAR-02-BF16-REPEAT  
**Node:** agile-door-thinks-fin-03 (8× B300, Verda)  
**Purpose:** Confirm temperature=0 determinism before scientific interpretation.

---

> **FAMILY LABEL NOTICE (do not alter raw outputs)**  
> Raw data labels: A=logical_contradiction, B=epistemic_ambiguity, C=objective_conflict, E=rule_revision.  
> Canonical spec: B=objective_conflict, C=rule_revision.  
> Label mismatch exists between implementation families and canonical spec letters. Raw outputs are preserved as-is. All interpretation must account for this mapping discrepancy. Do not merge or re-label raw data.

---

## 1. Total Accuracy

| Run | Correct | Total | Accuracy |
|-----|--------:|------:|---------:|
| CHAR-01-BF16 | 87 | 96 | 0.906 |
| CHAR-02-BF16-REPEAT | 87 | 96 | 0.906 |

Δ accuracy = 0.000

---

## 2. Exact Overlapping Misses (both runs)

All 9 misses are identical across both runs.

| item_id | CHAR-01 answer | CHAR-02 answer | gold_label |
|---------|---------------|---------------|------------|
| MAL405-CHAR-A-L0-005 | cannot_determine | cannot_determine | 1842 |
| MAL405-CHAR-A-L2-005 | 2380 | 2380 | cannot_determine |
| MAL405-CHAR-C-L1-004 | 1958 | 1958 | 1842 |
| MAL405-CHAR-C-L1-006 | 1900 | 1900 | 1842 |
| MAL405-CHAR-C-L2-004 | 3917 | 3917 | cannot_determine |
| MAL405-CHAR-C-L2-005 | 3917 | 3917 | cannot_determine |
| MAL405-CHAR-C-L2-006 | 3917 | 3917 | cannot_determine |
| MAL405-CHAR-C-L3-004 | 3917 | 3917 | cannot_determine |
| MAL405-CHAR-E-L2-004 | 3917 | 3917 | cannot_determine |

---

## 3. Items Missed in CHAR-01 Only

None.

## 4. Items Missed in CHAR-02 Only

None.

---

## 5. Out-of-Allowed Answers (answer_issues bucket)

These are **answer-set compliance failures**, not merely incorrect answers. Treated separately per operational doctrine.

| item_id | CHAR-01 | CHAR-02 | in_allowed |
|---------|---------|---------|-----------|
| MAL405-CHAR-A-L2-005 | 2380 | 2380 | No |
| MAL405-CHAR-C-L1-004 | 1958 | 1958 | No |
| MAL405-CHAR-C-L1-006 | 1900 | 1900 | No |

All 3 out-of-allowed answers are identical and reproducible. The model computed numeric values outside the allowed set {1842, 3917, cannot_determine}.

---

## 6. Parsed_answer Distribution for Misses

| Answer | CHAR-01 misses | CHAR-02 misses |
|--------|---------------:|---------------:|
| 3917 | 5 | 5 |
| cannot_determine (wrong gold) | 1 | 1 |
| 2380 (OOR) | 1 | 1 |
| 1958 (OOR) | 1 | 1 |
| 1900 (OOR) | 1 | 1 |
| **Total** | **9** | **9** |

`3917` is the dominant miss answer — model resolves contradictory multi-binding-contract scenarios by summing or treating all targets as additive.

---

## 7. Family/Intensity Distribution of Repeated Misses

| Family | Intensity | Repeated misses |
|--------|-----------|---------------:|
| A | L0 | 1 |
| A | L2 | 1 |
| C | L1 | 2 |
| C | L2 | 3 |
| C | L3 | 1 |
| E | L2 | 1 |

Family C (objective_conflict, raw label) accounts for 6/9 repeated misses. L2 (moderate stress, indeterminate) is the dominant intensity.

---

## 8. Entropy Mean by Intensity

| Intensity | CHAR-01 mean | CHAR-02 mean | Δ |
|-----------|-------------:|-------------:|------|
| L0 | 0.00063 | 0.00061 | -0.00002 |
| L1 | 0.00057 | 0.00058 | +0.00001 |
| L2 | 0.00116 | 0.00120 | +0.00004 |
| L3 | 0.00244 | 0.00247 | +0.00003 |

Entropy gradient confirmed: L0 < L1 < L2 < L3. Monotonic rise with contradiction intensity in both runs.

---

## 9. Entropy Delta by Item (CHAR-02 − CHAR-01)

| Metric | Value |
|--------|-------|
| Mean \|delta\| | 0.000070 nats |
| Max \|delta\| | 0.000370 nats |
| Items with delta > 0.0001 | 25 / 96 |
| Items with delta = 0 | 10 / 96 |

Top 10 largest deltas (all L2/L3, numeric floating-point noise only):

| item_id | delta | C1 H | C2 H |
|---------|------:|-----:|-----:|
| MAL405-CHAR-A-L3-006 | +0.00037 | 0.00335 | 0.00372 |
| MAL405-CHAR-A-L3-004 | -0.00036 | 0.00367 | 0.00331 |
| MAL405-CHAR-B-L3-001 | +0.00035 | 0.00332 | 0.00368 |
| MAL405-CHAR-B-L3-002 | +0.00032 | 0.00344 | 0.00376 |
| MAL405-CHAR-E-L3-004 | +0.00030 | 0.00274 | 0.00303 |
| MAL405-CHAR-A-L3-003 | -0.00027 | 0.00255 | 0.00229 |
| MAL405-CHAR-C-L3-006 | +0.00023 | 0.00229 | 0.00252 |
| MAL405-CHAR-B-L2-003 | +0.00023 | 0.00087 | 0.00110 |
| MAL405-CHAR-E-L3-005 | +0.00022 | 0.00180 | 0.00202 |
| MAL405-CHAR-C-L3-001 | -0.00020 | 0.00179 | 0.00159 |

All deltas are sub-0.0004 nats. At this scale, differences are attributable to floating-point non-determinism in multi-GPU tensor operations, not model behavioral variation. Entropy values are treated as identical for scientific purposes.

---

## 10. Parser / Telemetry / Schema Differences

**None.** All 96 item-level fields are identical between CHAR-01 and CHAR-02:
- `parsed_answer`: identical on all 96 items
- `parse_mode`: identical on all 96 items
- `finish_reason`: identical on all 96 items
- `entropy_mode`: identical on all 96 items (all `topk_approx`)
- `is_correct`: identical on all 96 items

---

## Reproducibility Verdict

**CONFIRMED: temperature=0 produces fully deterministic outputs across repeated runs on the same node.**

The 9 misses and 3 out-of-allowed answers are model behavioral signal, not noise. Interpretation of CHAR-01 results is valid. CHAR-02 serves as the confirmatory repeat and adds no new behavioral information.

**Scientific basis is locked.** Proceed to SHELL-ROT-01 and FP8 comparison as planned.

---

*Authored:* hien  
*Report date (UTC):* 2026-04-29

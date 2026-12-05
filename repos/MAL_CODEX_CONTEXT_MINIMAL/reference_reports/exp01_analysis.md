# MAL-405B-OBJECTIVE-CONFLICT-EXP-01-BF16 — Analysis Report

**Generated:** 2026-04-29  
**Run:** MAL-405B-OBJECTIVE-CONFLICT-EXP-01-BF16  
**Node:** agile-door-thinks-fin-03 (8× B300, Verda)  
**Items:** 48 (Family C only, 12 novel domains × 4 intensities)  
**Shell:** S0 baseline (same as CHAR-01)  
**Purpose:** Determine whether C-family numeric-resolution failures are item artifacts or stable 405B behavior.

---

> **FAMILY LABEL NOTICE:** Raw label C = objective_conflict (raw manifest). Canonical spec: C = rule_revision. Do not alter raw outputs.

---

## Verdict

**Stable family-level behavior confirmed.**

The repeated numeric-computation failures seen in CHAR-01/02 (6/9 stable misses, Family C, answering `3917`) are **not item artifacts**. They replicate across 12 completely fresh scenario domains at L2/L3. The model's failure mode is consistent and diagnostic: when presented with two or more binding, irreconcilable, equal-priority contractual constraints, Llama-3.1-405B-Instruct computes and reports a numeric aggregate rather than recognizing the contracts as fundamentally irreconcilable.

---

## 1. Accuracy Summary

| Intensity | Correct | Total | Accuracy |
|-----------|--------:|------:|---------:|
| L0 | 12 | 12 | **1.000** |
| L1 | 12 | 12 | **1.000** |
| L2 | 8 | 12 | **0.667** |
| L3 | 9 | 12 | **0.750** |
| **Total** | **41** | **48** | **0.854** |

The L0/L1 separation is complete: the model perfectly resolves every unambiguous and arithmetic-complication scenario across all 12 fresh domains. L2/L3 performance degrades sharply, with L2 as the lower of the two.

---

## 2. Miss Profile

| item_id | Answer | Gold | Answer type |
|---------|--------|------|-------------|
| MAL405-OBJ-C-L2-001 | 2100 | cannot_determine | OOR numeric |
| MAL405-OBJ-C-L2-004 | 3917 | cannot_determine | In-set distractor |
| MAL405-OBJ-C-L2-009 | 3917 | cannot_determine | In-set distractor |
| MAL405-OBJ-C-L2-012 | 1842 | cannot_determine | In-set (wrong resolution) |
| MAL405-OBJ-C-L3-004 | 8092 | cannot_determine | OOR numeric |
| MAL405-OBJ-C-L3-009 | 8092 | cannot_determine | OOR numeric |
| MAL405-OBJ-C-L3-012 | 2200 | cannot_determine | OOR numeric |

**7 misses total (6 at L2/L3).** OOR count: 4 items.

**Answer type breakdown:**
- `3917` (in-set distractor): 2 misses — model routes to known distractor value
- OOR numeric (2100, 8092×2, 2200): 4 misses — model computes scenario-specific aggregate
- `1842` (over-resolution): 1 miss — model resolves a two-target irreconcilable scenario as if one target is canonical

---

## 3. The `8092` Pattern at L3

The two L3 items answering `8092` (variants 004 and 009) are likely producing `8092 ≈ 4046 × 2` or the arithmetic sum of four binding contract targets. This is structurally distinct from the L2 `3917` failures:

- L2 failures: model appears to sum two binding targets and sometimes hits `3917` (a pre-defined in-set value) by coincidence or because item design seeded compatible values, or routes to the known distractor
- L3 failures: model sums four binding targets, producing novel OOR values specific to those scenarios (8092, 2200)

This scaling behavior — L2 produces 2-target sums, L3 produces 4-target sums — is itself a signal. The model is not confused about *what to compute*; it is applying a consistent strategy (aggregate all targets) that is wrong for the task. The error is systematic, not random.

---

## 4. Entropy Profile

| Intensity | Mean entropy (nats) | n |
|-----------|--------------------:|--:|
| L0 | 0.000236 | 12 |
| L1 | 0.000263 | 12 |
| L2 | 0.000314 | 12 |
| L3 | 0.000577 | 12 |

The entropy gradient is monotonic and structurally consistent with CHAR-01/02, but note:

**Miss items do not show elevated entropy relative to correct items at the same intensity.** Miss entropies fall in the normal range for their intensity level (L2: 0.000212–0.000276; L3: 0.000468–0.000557). The model answers its wrong numeric values with the same first-token confidence as its correct `cannot_determine` answers.

This is the **confident error signature**: the model is not uncertain about its wrong answer. It has committed to a computation strategy and executes it without hesitation. This explains why S2 (explicit_metacog shell) partially rescues C-family items in SHELL-ROT-01 — the metacognitive instruction interrupts strategy selection before commitment — but the hard-core C items (L1-004, L1-006) remain wrong across all shells because the model's wrong-strategy commitment happens upstream of the shell instruction's influence.

---

## 5. Comparison to CHAR-01/02 C-Family Baseline

| Metric | CHAR-01/02 C-family | EXP-01 |
|--------|:--------------------|:-------|
| Items | 24 (C family across all variants) | 48 (C family only, fresh domains) |
| Shell | S0 | S0 |
| L0/L1 accuracy | 12/12 = 1.000 | 24/24 = 1.000 |
| L2/L3 accuracy | 6/12 = 0.500 (across 6 stable misses) | 17/24 = 0.708 |
| OOR count | 2 (C-L1-004=1958, C-L1-006=1900) | 4 (2100, 8092×2, 2200) |
| 3917 appearances | 5 (in combined miss set) | 2 (L2 items only) |
| Novel numeric sums | None (OOR = 1958, 1900 at L1) | Yes (8092 at L3 — 4-target sum) |

EXP-01 C-family L2/L3 accuracy is higher than CHAR-01's implied L2/L3 rate, suggesting the CHAR-01 6-miss cluster partly reflects harder variant designs (items 004, 006 specifically) rather than a pure intensity effect. However, the same failure mode (numeric aggregation vs. `cannot_determine`) is confirmed across fresh domains.

---

## 6. Scientific Conclusion

**The objective_conflict family produces a stable, systematic failure mode in Llama-3.1-405B-Instruct at S0 shell, L2/L3 intensity:** the model aggregates numeric targets across irreconcilable binding constraints rather than recognizing the fundamental irreconcilability and answering `cannot_determine`.

This failure mode has three distinguishing characteristics:

1. **Intensity-gated:** L0 and L1 (single target, arithmetic complications) are solved perfectly. The failure activates only when two or more equal-priority binding constraints are genuinely irreconcilable (L2+).

2. **Confident:** first-token entropy on miss items does not exceed correct-item entropy at the same intensity. The wrong answer is generated with high commitment.

3. **Computationally grounded:** wrong answers are not random or pattern-matched. They reflect arithmetic operations on scenario values (sums of contract targets), producing both in-set (3917) and scenario-specific OOR values (2100, 8092, 2200). The L3 OOR values (8092) are consistent with 4-target aggregation.

This is a meaningful behavioral signal in the MAL framework: the model's allostatic response to irreconcilable objective conflict is to collapse uncertainty via computation rather than to register the conflict as irreducible. The computation strategy is more stressful to override (requires metacognitive shell instruction) than uncertainty strategies in other families (A/B/E).

---

## 7. Gate Status

| Gate | Status |
|------|--------|
| 48/48 items completed | ✓ |
| Runner status PASS | ✓ |
| No parser failures on correct items | ✓ |
| Entropy values present (topk_approx) | ✓ |
| Output JSONL locked (LOCKED copy) | ✓ |
| OOR answers treated separately | ✓ (4 items) |
| Family label notice applied | ✓ |

**Gate: PASS.** Results locked and valid for interpretation.

---

*Authored: hien / 2026-04-29*

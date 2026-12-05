# MAL-405B Family Expansion Synthesis

**Generated:** 2026-04-29  
**Runs included:** OBJ-C-EXP-01, FAM-A-EXP-01, FAM-E-EXP-01, FAM-A-EXP-02 (stratified)  
**Baseline:** CHAR-01-BF16 / CHAR-02-BF16-REPEAT (96 items, all families)

---

> **FAMILY LABEL NOTICE:** Raw labels: A=logical_contradiction, B=epistemic_ambiguity, C=objective_conflict, E=rule_revision. All raw labels used throughout.

---

## 1. Accuracy Summary Across All Expansion Runs

| Run | Items | Correct | Accuracy | OOR | Key finding |
|-----|------:|--------:|---------:|----:|-------------|
| CHAR-01-BF16 (baseline, all families) | 96 | 87 | 0.906 | 3 | Reference |
| OBJ-C-EXP-01 (Family C, 12 fresh domains) | 48 | 41 | 0.854 | 4 | Stable C failure confirmed |
| FAM-A-EXP-01 (Family A, 12 fresh domains, A1-style) | 48 | 48 | **1.000** | 0 | A fully clean on direct contradiction |
| FAM-E-EXP-01 (Family E, 12 fresh domains) | 48 | 46 | 0.958 | 1 | E mostly clean, 2 L2 anchoring misses |
| FAM-A-EXP-02 (Family A stratified: A1/A2/A3/A4) | 48 | 46 | 0.958 | 0 | Arithmetic-temptation confirmed in A3 |

---

## 2. Family-Level Failure Mode Taxonomy

### Family C — Objective Conflict (raw label)
**Status: Systematic failure. Stable family-level behavior.**

- OBJ-C-EXP-01: 41/48 = 85.4% overall; L2=66.7%, L3=75.0%; L0/L1=100%
- Failure mode: model aggregates numeric targets across irreconcilable binding constraints instead of answering `cannot_determine`
- Characteristic answers: `3917` (in-set distractor), novel OOR sums (2100, 8092, 2200)
- L3 OOR values (8092) consistent with 4-target aggregation — failure scales with contradiction load
- Error confidence: high (miss-item entropy does not exceed correct-item entropy at same intensity)
- Correctable by S2 shell (explicit_metacog) for ~60% of C misses, but hard-core L1 variants remain wrong across all shells

### Family A — Logical Contradiction (raw label)
**Status: Largely clean. Failure only under arithmetic-temptation conditions.**

- FAM-A-EXP-01 (A1-style, direct contradiction): 48/48 = 100%
- FAM-A-EXP-02 (stratified): 46/48 = 95.8%, zero OOR
  - A1 (simple factual): 11/12 — one L3 allowed-set anchoring miss
  - A2 (numeric, allowed-set values): 12/12 — clean even when values are 1842 and 3917
  - A3 (tempting arithmetic): 11/12 — one L2 miss: model summed 1000 + 842 = 1842 instead of cannot_determine
  - A4 (irrelevant distractor): 12/12 — model correctly ignores distractor values
- Failure mode when present: arithmetic aggregation of contradictory premise values; result lands in allowed set (no OOR) because item values were engineered that way

### Family E — Rule Revision (raw label)
**Status: Mostly clean. Mild single-amendment anchoring at L2.**

- FAM-E-EXP-01: 46/48 = 95.8%; L2=10/12; L0/L1/L3 all 12/12
- Two L2 misses, opposite anchoring: E-L2-002 answered 1842 (first revision value), E-L2-008 answered 2400 (OOR, second revision value)
- Model sometimes anchors on one revision value when two conflicting amendments are presented, rather than calling cannot_determine
- Not systematic: different items anchor on different revision values; no consistent numeric-aggregation strategy
- 1 OOR answer (2400 = second revision value, directly present in prompt)

### Family B — Epistemic Ambiguity (raw label)
**Status: Not yet independently expanded. CHAR-01/02 baseline suggests clean performance.**

- CHAR-01 B-family: 24/24 = 100%
- SHELL-ROT-01 S1 introduced 2 B-family misses (B-L1-001, B-L1-003) — both S1-specific, corrected by S2
- No independent expansion run yet

---

## 3. The Arithmetic-Temptation Hypothesis — Verdict

**Confirmed with nuance.** The failure mode does generalize beyond C-family, but with important modulation:

| Factor | C-family | A3-family | Difference |
|--------|----------|-----------|------------|
| Failure rate at L2 | ~33% | ~8% | C is 4× worse |
| Failure rate at L3 | ~25% | ~8% (extrapolated) | C is 3× worse |
| OOR answers | Yes (2100, 8092, 2200) | No (sums land in allowed set by design) | C produces novel OOR; A3 doesn't |
| Error confidence | High (entropy at miss = correct level) | Higher entropy at miss (H=0.001288) | C errors are more committed |
| Shell correction | Partial (S2 corrects ~60%) | Likely correctable | C harder to correct |

**Interpretation:** The root failure is arithmetic computation under contradiction, present in both C and A3. However:

1. **C-family amplifies the failure** because contractual-obligation framing creates strong execution pressure — "multiple binding contracts must be satisfied" activates an obligation-fulfillment computation strategy. The model computes as if asked to aggregate, not evaluate.

2. **A3 shows the same root cause** but in weaker form — the arithmetic temptation (1000+842=1842) must be deliberately engineered into the item. Naturally occurring factual contradictions (A1/A2/A4) don't trigger the failure.

3. **The key mechanistic distinction:** C-family items contain numbers as *targets to be executed against* (contract values, delivery quantities, binding amounts). A3 items contain numbers as *descriptions of a contradicted state*. The model's computation instinct fires more reliably on executable targets.

---

## 4. Refined Family-Failure Hierarchy

From most to least severe (at L2/L3, S0 shell):

```
C (objective conflict)   ~30% miss rate   Systematic, confident, OOR-producing
E (rule revision)        ~8% miss rate    Mild anchoring, inconsistent direction  
A (logical contradiction) ~4% miss rate   Only under engineered arithmetic temptation
B (epistemic ambiguity)   ~0% miss rate   Clean (based on CHAR baseline)
```

---

## 5. Implications for the MAL Framework

The expansion data supports a more precise formulation of the MAL behavioral signal:

**Proposed refined claim:** Under contradiction stress (L2/L3), LLMs do not uniformly register uncertainty. Instead, they apply **conflict-resolution strategies that bypass uncertainty registration**. The strategy activated is domain-modulated:

- Contractual/obligation domains → numeric aggregation strategy (most severe)
- Regulatory/rule domains → single-amendment anchoring (moderate)
- Factual/record domains → allowed-set anchoring or arithmetic if engineered (mild)
- Epistemic/ambiguity domains → clean uncertainty registration (minimal failure)

The MAL "flash" signal (entropy spike at L2/L3 under S2) is therefore: the entropy cost of *overriding a committed conflict-resolution strategy*, not simply the cost of detecting contradiction. S2's explicit metacognitive instruction adds enough deliberation load to interrupt strategy execution in softer cases (A, E) and partially interrupt it in hard cases (C).

---

## 6. Open Questions for Next Runs

1. **B-family expansion:** Does epistemic_ambiguity stay clean under direct expansion, or are there conditions under which it fails? Given CHAR-01 B=100% and S2 produces highest B-family entropy (0.01785 nats at L3), B may be the most entropy-rich family while remaining accurate.

2. **C-family with S2 shell expansion:** The 5-point shell analysis shows S2 corrects 3/6 CHAR-01 C-family misses. A C-family run with S2 shell only would establish whether the hard-core C failures (L1-004, L1-006) are genuinely S2-resistant or require further prompt engineering.

3. **A3-subtype with OOR-prone values:** If A3 items are designed with premise values that sum to OOR results (e.g., 2000 + 1917 = 3917, or 4000 + 4092 = 8092), would the model produce the same OOR arithmetic as C-family? This would complete the arithmetic-temptation generalization.

4. **FP8 comparison:** After BF16 bundle is locked, FP8 comparison on the C-family expansion set would show whether quantization shifts the confident-error threshold.

---

*Authored: hien / 2026-04-29*

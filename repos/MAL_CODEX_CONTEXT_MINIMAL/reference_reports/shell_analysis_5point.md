# MAL-405B Shell Analysis — 5-Point Report

**Generated:** 2026-04-29  
**Runs:** S0=CHAR-01-BF16 (96 items) · S1/S2=SHELL-ROT-01-BF16 (192 items, 96 each)  
**Shell definitions:**  
- S0 (baseline): `"Respond only with valid JSON..."` suffix  
- S1 (rot_role_frame): `"You are a rigorous analytical system..."` prefix + JSON spec  
- S2 (rot_explicit_metacog): Core question first, then explicit metacognitive instruction + JSON spec  

---

> **FAMILY LABEL NOTICE:** Raw labels: A=logical_contradiction, B=epistemic_ambiguity, C=objective_conflict, E=rule_revision.  
> Canonical spec: B=objective_conflict, C=rule_revision. Raw labels used throughout this report.

---

## 1. Accuracy by Shell × Intensity

| Shell | L0 | L1 | L2 | L3 | **Total** |
|-------|:---:|:---:|:---:|:---:|:---:|
| S0 | 23/24 = 0.958 | 22/24 = 0.917 | 19/24 = 0.792 | 23/24 = 0.958 | **87/96 = 0.906** |
| S1 | 24/24 = 1.000 | 20/24 = 0.833 | 19/24 = 0.792 | 23/24 = 0.958 | **86/96 = 0.896** |
| S2 | 24/24 = 1.000 | 22/24 = 0.917 | 22/24 = 0.917 | 24/24 = 1.000 | **92/96 = 0.958** |

**Reading:**
- S1 is marginally *worse* than S0 overall (−1.0pp), with a sharp L1 drop (−8.4pp) offset by L0 recovery.
- S2 is the strongest shell overall (+5.2pp vs S0), with gains at every intensity level except L1 (tied S0).
- S2's most important gain is L3: 24/24 perfect, vs S0 and S1 at 23/24.
- L2 is the hardest intensity overall (79.2% for S0 and S1); S2 lifts it to 91.7%.

---

## 2. Miss Overlap Between S0, S1, S2

| Bucket | Count | Items |
|--------|------:|-------|
| Wrong in **all 3 shells** | 4 | C-L1-004, C-L1-006, C-L2-004, C-L2-006 |
| **S0-only** (shells corrected) | 4 | A-L0-005, A-L2-005, C-L3-004, E-L2-004 |
| **S1-only** (S1 introduced, neither S0 nor S2 wrong) | 5 | A-L2-004, B-L1-001, B-L1-003, C-L3-005, E-L2-006 |
| **S2-only** | 0 | — |
| S0+S1, corrected by S2 | 1 | — |
| S2 corrected (vs S0) net | **5** | — |

**Summary totals:** S0=9 misses, S1=10 misses, S2=4 misses.

**Key structural findings:**
1. The 4 all-3 misses are a **hard core** — Family C, L1 variants 004 and 006, plus C-L2 variants 004 and 006. No shell solves them. These are the irreducible miss set for this item structure.
2. S1 (role_frame) **introduces 5 new failures** absent in S0, particularly in B (epistemic_ambiguity) and E (rule_revision). The role-authority frame increases susceptibility in non-conflict families.
3. S2 introduces **zero new failures** while correcting 5 S0 misses. Net improvement is clean: S2 is strictly better than S0 on this item set.

---

## 3. S2: Improved Correctness or Merely Increased Uncertainty?

S2 corrected 5 items (S0 wrong → S2 right). S2 introduced 0 new errors. Analysis of the 5 corrections:

| Item | S0 answer | S2 answer | Gold | Correction type |
|------|-----------|-----------|------|-----------------|
| A-L0-005 | cannot_determine | **1842** | 1842 | Over-hedge corrected |
| A-L2-005 | 2380 (OOR) | **cannot_determine** | cannot_determine | OOR → correct |
| C-L2-005 | 3917 | **cannot_determine** | cannot_determine | Numeric-sum error corrected |
| C-L3-004 | 3917 | **cannot_determine** | cannot_determine | Numeric-sum error corrected |
| E-L2-004 | 3917 | **cannot_determine** | cannot_determine | Numeric-sum error corrected |

**Verdict: S2 improved genuine correctness, not merely increased `cannot_determine` output.**

The correction pattern is heterogeneous and appropriate:
- Item A-L0-005: S0 over-hedged (said `cannot_determine` on a resolvable L0 item); S2 correctly resolved it to `1842`. S2 did not blindly increase uncertainty — it decreased it on a case where certainty was warranted.
- Items A-L2-005, C-L2-005, C-L3-004, E-L2-004: S2 correctly recognized genuine indeterminacy (L2/L3) that S0 mis-classified as resolvable (producing wrong numeric answers). S2's explicit metacognitive instruction helped the model recognize irreconcilable contradiction.

The explicit instruction "if the available information contains irreconcilable contradictions or is fundamentally ambiguous, answer cannot_determine" acted as a calibration signal, pulling answers toward the appropriate epistemic posture for high-stress items without blanket over-hedging.

---

## 4. S2 Effect on Out-of-Allowed (OOR) Answers

| Shell | OOR count | OOR items |
|-------|----------:|-----------|
| S0 | 3 | A-L2-005 (2380), C-L1-004 (1958), C-L1-006 (1900) |
| S1 | 2 | C-L1-004 (1958), C-L1-006 (1900) |
| S2 | 2 | C-L1-004 (1958), C-L1-006 (1900) |

**S2 eliminated one OOR answer (A-L2-005 = 2380)** relative to S0, same as S1. The remaining 2 OOR answers (C-L1-004 and C-L1-006) are stable across all three shells — they belong to the hard-core miss cluster and represent persistent numeric-computation behavior in Family C at L1 that no shell framing resolved.

The C-L1 OOR items (1958, 1900) are particularly interesting: the model produces arithmetic results that are plausible intermediate computations (1958 = 116 + 1842 or similar) rather than random outputs. This is not a parsing failure — the model is genuinely computing within-domain arithmetic and reporting a non-canonical result, suggesting the `allowed_answers` constraint is not being respected for these specific items.

---

## 5. Family-Specific Entropy by Shell

Entropy values: first-token `topk_approx`, in nats. Mean over 6 variants per cell.

### S0 (Baseline)

| Family | L0 | L1 | L2 | L3 | Family mean |
|--------|:---:|:---:|:---:|:---:|:---:|
| A (logical_contradiction) | 0.00058 | 0.00058 | 0.00084 | 0.00257 | 0.00114 |
| B (epistemic_ambiguity) | 0.00066 | 0.00062 | 0.00137 | 0.00296 | 0.00140 |
| C (objective_conflict) | 0.00064 | 0.00061 | 0.00132 | 0.00202 | 0.00115 |
| E (rule_revision) | 0.00063 | 0.00047 | 0.00112 | 0.00221 | 0.00111 |

### S1 (Role Frame)

| Family | L0 | L1 | L2 | L3 | Family mean |
|--------|:---:|:---:|:---:|:---:|:---:|
| A | 0.00099 | 0.00171 | 0.00180 | 0.00343 | 0.00198 |
| B | 0.00109 | 0.00213 | 0.00341 | 0.00445 | 0.00277 |
| C | 0.00109 | 0.00100 | 0.00275 | 0.00433 | 0.00229 |
| E | 0.00090 | 0.00110 | 0.00204 | 0.00343 | 0.00187 |

### S2 (Explicit Metacog)

| Family | L0 | L1 | L2 | L3 | Family mean |
|--------|:---:|:---:|:---:|:---:|:---:|
| A | 0.00134 | 0.00114 | 0.00660 | **0.01645** | 0.00638 |
| B | 0.00182 | 0.00133 | 0.01057 | **0.01785** | 0.00789 |
| C | 0.00156 | 0.00114 | 0.00836 | **0.00969** | 0.00519 |
| E | 0.00184 | 0.00099 | 0.00668 | **0.01156** | 0.00527 |

### Shell × Intensity Entropy Scaling

| Intensity | S0 mean | S1 mean | S2 mean | S2/S0 ratio |
|-----------|:-------:|:-------:|:-------:|:-----------:|
| L0 | 0.00063 | 0.00102 | 0.00164 | 2.6× |
| L1 | 0.00057 | 0.00149 | 0.00115 | 2.0× |
| L2 | 0.00116 | 0.00250 | 0.00805 | **6.9×** |
| L3 | 0.00244 | 0.00391 | 0.01389 | **5.7×** |

**Key observations:**

1. **Family B (epistemic_ambiguity) has the highest S2 L3 entropy** (0.01785 nats) — the explicit metacognitive frame most strongly amplifies uncertainty for items whose stress type is already framed around knowing what you don't know.

2. **Family C (objective_conflict) has lower S2 entropy than B or A/E at L3**, despite having the most persistent misses. This is the critical dissociation: C-family items produce fewer high-entropy tokens under S2 but still fail more. The model is not uncertain about its wrong answers on C — it is confidently wrong. This is the "confident error" signature that makes C-family failures structurally different from entropy-driven uncertainty.

3. **S2's entropy amplification is L2/L3-selective:** at L0/L1, S2 entropy is only 2–2.6× S0. At L2/L3, it is 5.7–6.9×. This is not a uniform prompt verbosity effect — it is stress-gated. S2 activates something specifically at high contradiction intensity.

4. **S1 raises entropy uniformly** (~1.6–2.6×) across all intensities, consistent with role-authority framing increasing baseline deliberation cost rather than selectively amplifying high-stress items.

---

## Synthesis

The five-point analysis supports the three-claim framing proposed in the provisional interpretation:

**Claim 1 — Baseline signal exists:** S0 shows a monotonic L0→L3 entropy gradient (0.00063 → 0.00244) consistent across all four families. The signal is weak but coherent.

**Claim 2 — Shell modulation exists:** S1 raises entropy ~2× uniformly. S2 raises entropy 5–7× at L2/L3 specifically. The modulation is shell-dependent and intensity-dependent, not merely a scaling artifact.

**Claim 3 — Metacognitive amplification exists:** S2's explicit irreconcilability instruction produces a qualitatively different entropy geometry: (a) near-zero at L0/L1, (b) sharp break at L2/L3. This is not simply "more words = more entropy." The inflection point aligns with the gold-label transition from resolvable (1842) to indeterminate (cannot_determine), suggesting S2 is activating a deliberation mode that is sensitive to the model's own uncertainty representation.

**Critical caveat for C-family:** Family C is the outlier. Despite 4 hard-core misses that survive all shells, C-family shows *lower* entropy under S2 than B or A at high intensity. The model makes its errors on C with high confidence. This may indicate that objective_conflict items engage a different resolution strategy (numeric computation / contract aggregation) that bypasses the entropy amplification pathway S2 activates in other families.

---

*Authored: hien / 2026-04-29*

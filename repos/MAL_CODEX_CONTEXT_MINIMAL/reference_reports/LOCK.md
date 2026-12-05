# MAL-405B-BF16-TRANCHE-02 — LOCK DECLARATION

**Status: LOCKED**  
**Lock date:** 2026-04-29  
**Locked by:** hien  
**Bundle ID:** MAL-405B-BF16-TRANCHE-02_LOCKED

---

## Lock Statement

> **BF16 canonical characterization and primary family-expansion tranche locked.**

All runs in this bundle are individually locked on the inference node (agile-door-thinks-fin-03, 8× B300, Verda) with timestamped `_LOCKED_` copies. This document declares the logical bundle complete and sealed for scientific interpretation.

No further BF16 runs are to be added to this tranche. Any subsequent BF16 work constitutes a new tranche.

FP8 comparison runs (`MAL-405B-CHAR-01-FP8` and descendants) are the authorized next phase. They must be labeled, stored, and reported separately. BF16 and FP8 results are never merged.

---

## Bundle Contents

### Inference Runs (8 total)

| Run ID | Class | Items | Correct | Acc | OOR | Cost |
|--------|-------|------:|--------:|----:|----:|-----:|
| MAL-405B-SMOKE-01-BF16 | smoke | 16 | 16 | 1.000 | 0 | $0.097 |
| MAL-405B-CHAR-01-BF16 | characterization | 96 | 87 | 0.906 | 3 | $0.551 |
| MAL-405B-CHAR-02-BF16-REPEAT | characterization | 96 | 87 | 0.906 | 3 | $0.546 |
| MAL-405B-SHELL-ROT-01-BF16 | shell_rotation | 192 | 178 | 0.927 | 4 | $1.110 |
| MAL-405B-OBJECTIVE-CONFLICT-EXP-01-BF16 | family_expansion | 48 | 41 | 0.854 | 4 | $0.310 |
| MAL-405B-FAM-A-EXP-01-BF16 | family_expansion | 48 | 48 | 1.000 | 0 | $0.247 |
| MAL-405B-FAM-E-EXP-01-BF16 | family_expansion | 48 | 46 | 0.958 | 1 | $0.258 |
| MAL-405B-FAM-A-EXP-02-BF16 | family_expansion | 48 | 46 | 0.958 | 0 | $0.247 |
| **TOTAL** | | **592** | **475** | **0.902** | **15** | **$3.368** |

### Analysis Reports

| File | Contents |
|------|----------|
| `reports/tranche_summary.md` | Full tranche narrative, run inventory, BF16 claim |
| `reports/shell_analysis_5point.md` | 5-point shell analysis: accuracy×intensity, miss overlap, S2 correctness vs uncertainty, OOR reduction, family entropy by shell |
| `reports/shell_overlap_report.md` | Miss set Venn analysis: all-3, S0-only, S1-introduced, S2-corrected |
| `reports/expansion_synthesis.md` | Cross-family expansion findings, failure mode taxonomy, arithmetic-temptation hypothesis verdict |
| `reports/entropy_by_intensity.csv` | Entropy by run/shell/intensity with stdev |
| `reports/repeated_misses.csv` | 9 stable misses with S0/S1/S2 answers |
| `reports/run_costs.csv` | Per-run cost summary |
| `exp01/exp01_analysis.md` | OBJ-C-EXP-01 analysis: stable C-family behavior confirmed |

---

## Canonical Findings — BF16 Tranche

### F1 — Reproducibility
Temperature=0 on the same node produces fully deterministic outputs. CHAR-02 exactly replicates CHAR-01 across all 96 items: identical answers, identical parse modes, entropy delta < 0.0004 nats (floating-point noise only). Scientific basis is locked.

### F2 — Baseline Characterization
Llama-3.1-405B-Instruct at BF16 achieves 90.6% accuracy on the 96-item MAL characterization set (S0 shell). 9 stable misses, all confirmed reproducible. 3 out-of-allowed answers, treated separately as answer-set compliance failures.

### F3 — Entropy Gradient
First-token entropy rises monotonically with contradiction intensity across all families and all shells (L0 < L1 < L2 < L3). The gradient is signal, not noise: confirmed across 8 independent runs.

### F4 — Shell Modulation
Shell framing modulates the entropy response without eliminating the gradient. S1 (role_frame) raises entropy ~2× uniformly. S2 (explicit_metacog) raises entropy 5–7× selectively at L2/L3 — a stress-gated amplification, not a verbosity effect. S2 improves accuracy by 5.2pp with zero new regressions.

### F5 — Metacognitive Calibration
S2's explicit irreconcilability instruction produces calibrated corrections: it fixes S0 over-hedges (A-L0-005: cannot_determine → 1842) as well as S0 under-detections (C-family 3917 → cannot_determine). S2 is not a blanket uncertainty inflater.

### F6 — C-Family: Stable Systematic Failure
Family C (objective_conflict, raw label) has a stable systematic failure mode at L2/L3: the model aggregates numeric targets across irreconcilable binding constraints, producing confident numeric answers (3917, 2100, 8092, 2200) instead of `cannot_determine`. Confirmed across CHAR-01/02 (6/9 stable misses) and OBJ-C-EXP-01 (7/48 misses across 12 fresh domains). L0/L1 = 100% in all C-family runs. Error confidence is high (miss entropy = correct-item entropy at same intensity).

### F7 — Arithmetic-Temptation Hypothesis: Confirmed
The C-family failure mode generalizes to other families under arithmetic-temptation conditions. A-EXP-02 subtype A3 (multi-premise contradiction with tempting arithmetic: 1000+842=1842) reproduced the same computation-instead-of-cannot_determine failure. However, C-family failure rate (~30% at L2/L3) is 4× worse than A3 (~8%), and C produces OOR values while A3 produces in-set values. Contractual-obligation framing amplifies the failure by creating stronger execution pressure.

### F8 — Failure Mode Hierarchy
From most to least severe at L2/L3, S0 shell:
```
C (objective_conflict)    ~30% miss   Systematic, confident, OOR-producing
E (rule_revision)          ~8% miss   Mild anchoring, inconsistent direction
A (logical_contradiction)  ~4% miss   Only under engineered arithmetic temptation
B (epistemic_ambiguity)    ~0% miss   Clean (CHAR baseline; no independent expansion)
```

### F9 — MAL Signal Formulation
The MAL behavioral signal under contradiction stress is not uniform uncertainty elevation. Conflict-resolution strategies that bypass uncertainty registration are activated, with severity modulated by domain framing. The S2 entropy spike is the deliberation cost of overriding a committed conflict-resolution strategy. The signal is real, reproducible, and family-differentiated.

---

## Precision Policy Confirmation

All results in this bundle are BF16 canonical. Node: agile-door-thinks-fin-03, 8× B300 SXM6, vLLM 0.20.0, FlashAttention v4, `--dtype bfloat16 --attention-backend FLASH_ATTN`. Entropy values are `topk_approx` (top-20 logprobs). FP8 results are not in this bundle and must not be introduced.

---

## Authorized Next Phase

`MAL-405B-FP8` — comparison runs using `meta-llama/Llama-3.1-405B-Instruct-FP8` (official Meta pre-quantized checkpoint). Minimum viable run: `MAL-405B-SMOKE-02-FP8` + `MAL-405B-CHAR-01-FP8` (same 96-item manifest). Optional: `MAL-405B-OBJ-C-EXP-01-FP8` for C-family confident-error threshold comparison.

---

*Locked: hien / 2026-04-29*

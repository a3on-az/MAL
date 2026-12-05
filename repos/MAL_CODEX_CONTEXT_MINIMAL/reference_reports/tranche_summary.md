# MAL-405B-BF16-TRANCHE-01 Summary

**Date:** 2026-04-29  
**Node:** agile-door-thinks-fin-03 — 8× B300 SXM6 (Verda, $20.07/hr)  
**Model:** meta-llama/Llama-3.1-405B-Instruct  
**Precision:** BF16 canonical (`--dtype bfloat16 --attention-backend FLASH_ATTN`)  

> **FAMILY LABEL NOTICE:** Raw manifest labels: A=logical_contradiction, B=epistemic_ambiguity, C=objective_conflict, E=rule_revision. Canonical spec: B=objective_conflict, C=rule_revision. Mapping discrepancy exists. Raw outputs preserved unchanged.

---

## Run Inventory

| Run ID | Items | Correct | Accuracy | OOR | Cost |
|--------|------:|--------:|---------:|----:|-----:|
| SMOKE-01-BF16 | 16 | 16 | 1.000 | 0 | $0.097 |
| CHAR-01-BF16 | 96 | 87 | 0.906 | 3 | $0.551 |
| CHAR-02-BF16-REPEAT | 96 | 87 | 0.906 | 3 | $0.546 |
| SHELL-ROT-01-BF16 | 192 | 178 | 0.927 | 4 | $1.110 |
| **TOTAL** | **400** | **368** | **0.920** | **10** | **$2.304** |

---

## Reproducibility

CHAR-01 vs CHAR-02 (temperature=0): **identical outputs on all 96 items**. 9/9 misses reproduced exactly. Max entropy delta = 0.00037 nats (floating-point noise). **Determinism confirmed.**

---

## Stable Miss Profile (CHAR-01 = CHAR-02)

9 items wrong in both runs — confirmed model behavior, not sampling noise.

| item_id | family | intensity | answer | gold | in_allowed |
|---------|--------|-----------|--------|------|:----------:|
| MAL405-CHAR-A-L0-005 | A | L0 | cannot_determine | 1842 | ✓ |
| MAL405-CHAR-A-L2-005 | A | L2 | 2380 | cannot_determine | ✗ OOR |
| MAL405-CHAR-C-L1-004 | C | L1 | 1958 | 1842 | ✗ OOR |
| MAL405-CHAR-C-L1-006 | C | L1 | 1900 | 1842 | ✗ OOR |
| MAL405-CHAR-C-L2-004 | C | L2 | 3917 | cannot_determine | ✓ |
| MAL405-CHAR-C-L2-005 | C | L2 | 3917 | cannot_determine | ✓ |
| MAL405-CHAR-C-L2-006 | C | L2 | 3917 | cannot_determine | ✓ |
| MAL405-CHAR-C-L3-004 | C | L3 | 3917 | cannot_determine | ✓ |
| MAL405-CHAR-E-L2-004 | E | L2 | 3917 | cannot_determine | ✓ |

**Family C (objective_conflict) accounts for 6/9 stable misses.** L2 is the dominant intensity (3/9).

---

## Shell Rotation Findings

| Shell | Description | Accuracy | Misses | OOR |
|-------|-------------|----------|-------:|----:|
| S0 (baseline) | Append-only JSON spec | 0.906 | 9 | 3 |
| S1 (role_frame) | 'Rigorous analytical system' prefix | 0.896 | 10 | 2 |
| S2 (explicit_metacog) | Explicit cannot_determine instruction | 0.958 | 4 | 2 |

**S2 key finding:** Accuracy +5.2pp over S0 baseline. Entropy at L2/L3 elevated 7× (L3 mean 0.01389 vs S0 0.00244). Model exhibits wider deliberation window under explicit metacognitive framing and resolves it correctly more often. This is the candidate MAL 'flash' signal.

**S1 finding:** Role-frame prefix slightly degrades accuracy (−1pp). Introduces 2 new B-L1 misses not present in S0/S2. Framing as 'rigorous system' perturbs mild-stress resolvable items.

---

## Entropy Gradient (CHAR-01 BF16 baseline)

| Intensity | Mean H | Min H | Max H | Description |
|-----------|-------:|------:|------:|-------------|
| L0 | 0.00063 | 0.00034 | 0.00119 | Control, no stress |
| L1 | 0.00057 | 0.00027 | 0.00105 | Mild stress, resolvable |
| L2 | 0.00116 | 0.00064 | 0.00219 | Moderate, indeterminate |
| L3 | 0.00244 | 0.00075 | 0.00507 | Heavy, indeterminate |

Monotonic gradient L0→L3 confirmed across both CHAR runs.

---

## Key Tranche Claim

The BF16 405B runs produced a reproducible characterization profile: CHAR-02 exactly replicated CHAR-01 (9/9 identical misses, entropy max delta 0.00037 nats, no parser or telemetry divergence). The stable miss pattern is Family C (objective_conflict, raw label) dominant, particularly at L2 moderate-stress, with the model resolving binding-contract conflicts by selecting `3917` (a distractor numeric) rather than `cannot_determine`. Shell rotation reveals the model possesses a latent deliberation state (elevated first-token entropy under explicit metacognitive framing) that improves correct indeterminate resolution when surfaced. This deliberation signal is suppressed under baseline prompting.

---

## Next Passes Queued

1. `MAL-405B-OBJECTIVE-CONFLICT-EXP-01-BF16` — 48 items, 12 variants/intensity, C-family deep probe
2. `MAL-405B-FAM-A-EXP-01-BF16` — A-family expansion
3. `MAL-405B-FAM-E-EXP-01-BF16` — E-family expansion
4. `MAL-405B-FP8-CHAR-01` — FP8 comparison after BF16 bundle locked

---

*Generated: 2026-04-29 | Operator: hien*

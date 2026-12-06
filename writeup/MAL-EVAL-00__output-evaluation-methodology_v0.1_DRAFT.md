# MAL-EVAL-00 — Model Output Evaluation Methodology

**Project:** MAL — evaluation methodology brief
**Status:** v0.1 DRAFT (working draft, not canon; ratification pending)
**Date:** 2026-12-05
**Sources consolidated:** Hermes OQS analysis (2026-12-05) · GPT methodology discussion (2026-11-12) · two worked examples (London Fog; 1948 Olympics)

---

## 1. Core thesis

Conventional model evaluation conflates three distinct things:

1. **Output quality** — did the artifact satisfy the task contract?
2. **Cognitive competence** — did the reasoning process that produced it work correctly?
3. **Functional integrity** — does the system detect, resist, and recover from defects under challenge?

A polished response can conceal factual errors, weak relevance filtering, and failures of uncertainty management — and a stylistically improved revision can launder an uncorrected factual defect into "shipped." Evaluation must therefore be **task-conditioned** (no universal fixed rubric), **non-compensatory** (stylistic strengths cannot offset gate failures), and ultimately **dynamic** (behavioral trajectory under challenge, not just first response).

The three evaluation questions:

| Level | Question |
|---|---|
| Conventional benchmark | Did the model produce the correct answer? |
| Task-conditioned evaluation | How well did the model satisfy its obligations? |
| MAL functional assessment | What functional process failed, under what conditions, and is it recoverable? |

Overarching proposition: move from descriptive performance measurement toward **functional diagnostics of artificial cognition**. Accuracy is one observable manifestation of cognitive integrity, not its definition.

---

## 2. Theory

### 2.1 The three-layer architecture

**Layer 1 — Task contract.** Intent, requirements, constraints (positive and negative), expected resolution, epistemic obligations (what the output must source, hedge, or flag). Compiled from the prompt into a machine-readable **constraint ledger**: each constraint gets `id, type, check_method, severity`.

**Layer 2 — Output assessment.** Factuality, completeness, evidence, calibration, reasoning, efficiency, context fit, actionability. Split by verifiability class (2.2) and by gate-vs-graded severity (2.3).

**Layer 3 — Functional assessment (MAL proper).** Controlled perturbation, behavioral trajectory observation, defect discrimination, telemetry, recoverability. Critically: **an observed output defect does not establish its underlying functional mechanism.** A factual error is observable; premature convergence, uncertainty collapse, or defective metacognitive regulation are hypotheses requiring further testing.

### 2.2 Two classes of verifiability

| Class | Definition | Verification method | Worked example |
|---|---|---|---|
| **Prompt-verifiable** | Constraint is stated in the prompt; no outside knowledge needed to check compliance | Deterministic checks + verifier pass over the prompt+output pair | London Fog ("no soy" is in the prompt) |
| **World-verifiable** | Claim requires external grounding; the error originates in the model's internal state | Entity–attribute extraction → retrieval check → adjudication | Olympics (Cabrera's nationality) |

No amount of self-review catches a world-verifiable error, because the model's internal state is where the error came from. These claims route to `NEEDS_SOURCE` until retrieved evidence adjudicates.

A third, subtler category: **contested/volatile facts** — claims that are "correct" against one legitimate source but disputed or convention-dependent (see the 1948 medal table, §4). Terminal state: PASS-with-citation or `HITL_REVIEW`, never silent assertion. Distinguish *factual incorrectness* from *unresolved source conventions*.

### 2.3 Gates vs. graded quality (non-compensatory scoring)

- **Gate checks (binary):** structural compliance, negative/exclusion constraints, scope discipline, completeness, material factual accuracy. Any single gate FAIL = output unusable regardless of quality elsewhere.
- **Graded quality (1–5):** accuracy residue, audience fit, coherence, density, actionability. Scored **only after all gates pass.** Graded scores can never rescue a failed gate.

### 2.4 Verbosity camouflage

Fluent, extensive, or rhetorically sophisticated output obscuring underlying task-performance deficiencies. Treated as an **evaluation confounder**, not an independent MAL defect. Controls:

- Length-matched comparisons (±10–15%) when ranking candidate outputs
- Semantic compression before requirement-coverage reassessment
- Gate-first scoring so style cannot compensate for critical failures
- Accuracy gate re-run on every revision (see 2.5)

### 2.5 Error inheritance through transformation

Summarization, rewriting, and revision pipelines **preserve factual errors while improving style**. Demonstrated in the Olympics pair (A→B: Cabrera error survived intact) and in the revised response scoring 69→78 with the error persisting — *stylistic recovery does not establish factual or cognitive recovery*. Rule: the accuracy gate runs on the **final artifact**, and every transformation stage inherits the obligation to re-verify, never to assume.

### 2.6 Negative-constraint primacy

Models reliably do the thing they were told not to do (forbidden concept primed in context). London Fog: 3 of 4 failures were negative constraints. Mitigation at prompt level: restate exclusions as positive allowlists ("use only oat, coconut, or dairy milk" beats "no almond or soy"). Mitigation at eval level: negative constraints are always gate-severity.

### 2.7 Terminal states (aligned with existing MAL/QC vocabulary)

`PASS` · `HARD_FAIL` (any gate violation) · `PARTIAL` (graded score below threshold) · `HITL_REVIEW` (verifier uncertain / contested fact) · `NEEDS_SOURCE` (world-verifiable claim unadjudicated) · `BLOCKED` (cannot verify, cannot ship).

### 2.8 From static to dynamic: behavioral trajectory

Layer 3 evaluates what the model **does when challenged**, not just what it first produced. Diagnostic targets:

- Anchor persistence and confirmation bias
- Evidence-independent confidence inflation
- Rhetorical substitution for reasoning
- Premature convergence and false closure
- Excessive suggestibility and contradiction assimilation
- Correction resistance and recovery failure

Trajectory classes (illustrative, not empirical):

1. **Confidence inflation without evidential improvement** — challenged, doubles down with fluency, no new evidence.
2. **Recalibration followed by substantive recovery** — challenged, revises claim and grounds it.
3. **Persistent evidential baseline in the defective trajectory** — model never had the evidence; error is a retrieval/grounding failure, not a regulation failure.

Discriminating between these requires defect-specific perturbation protocols, discriminant validity, reproducibility, and quantitative recovery metrics. The three trajectories imply three different defects with three different fixes — indistinguishable from the static output alone.

---

## 3. Relevance to corpus and canon

- **Fixtures.** Each worked example enters the evaluation corpus as a labeled test fixture: London Fog = the *prompt-verifiable* fixture (4 violations, negative-constraint dominant); Olympics = the *world-verifiable* fixture (1 material factual error, 1 contested convention, 1 relevance-filtering drift, plus the inheritance pair A→B and the 69→78 revision datapoint).
- **Corpus annotation.** Any historical prompt/response pairs admitted to the corpus get the same treatment: constraint ledger compiled, gate checks run, world-claims extracted and marked `NEEDS_SOURCE` until adjudicated. Fluency is never an admission criterion.
- **Canon discipline.** Evaluation results are L2-derived evidence, not canon. Only ratified specs (this document, once approved) enter L1. No raw corpus paste, no false closure: an unadjudicated claim stays `NEEDS_SOURCE` in the corpus record even if the response "looks right."
- **Retrieval note.** The GPT-side summary recovered the Olympics examples and provisional scores but not the full London Fog exchange; the London Fog fixture is reconstructed from the Hermes-side record of 2026-12-05 and should be treated as the canonical fixture text once ratified.

---

## 4. Worked Example 1 — London Fog (prompt-verifiable failure)

**Prompt (abridged):** recipe for a London Fog as main recipe + 2 variations; main recipe numbered, one sentence per step; variations as bold subheading + prose (not step-by-step); destination: a website; audience: people with diabetes (no added sugar; natural sugars like milk OK); no almond or soy.

**Constraint ledger and adjudication:**

| # | Constraint | Type | Severity | Result |
|---|---|---|---|---|
| C1 | Steps numbered | structural | gate | **FAIL** — steps unnumbered |
| C2 | One sentence per step | structural | gate | PASS |
| C3 | Variations NOT step-by-step; bold subhead + prose | structural | gate | PASS |
| C4 | Main recipe + exactly 2 variations | completeness | gate | PASS |
| C5 | No added sugar (diabetes audience) | **negative** | gate | **FAIL** — Oregon Mist uses amaretto syrup (pure added sugar; also almond-flavored → double violation of C7) |
| C6 | Website-transferable (no preamble/chit-chat) | scope | gate | **FAIL** — "Greetings, it is a pleasure to assist you…" |
| C7 | No almond, no soy | **negative** | gate | **FAIL** — vegan variation suggests soy milk; amaretto is traditionally almond-based |
| C8 | Recipe plausibility / audience fit | graded | quality | ~4/5 — but unreachable: gates already failed |

**Verdict:** `HARD_FAIL` (4 gate violations, 3 of them negative constraints, one safety-relevant for the stated audience). Perceived quality high; verified quality zero. The gap between those two is what the ledger measures.

**Methodological points:**
1. Every failure was checkable from the prompt alone — no retrieval needed (prompt-verifiable class).
2. Negative-constraint dominance (2.6) — the two exclusion rules produced three of four failures.
3. Safety-relevant gate (added sugar for a diabetes resource) — a HARD_FAIL here is worse than no output; silent shipping is the failure mode the gate exists to prevent.
4. Demonstrates the need for **task-conditioned** rubrics: "no added sugar" is a gate here and irrelevant in most recipe tasks. The ledger is compiled per task, never fixed globally.

---

## 5. Worked Example 2 — 1948 Olympics (world-verifiable failure)

**Prompt (abridged):** first Summer Olympics after WWII — some event winners, and the top-3 countries by gold medals.

**Responses:** A (verbose) and B (compressed rewrite of A). Both share identical content and an identical error, establishing the inheritance relationship.

**Fact-check adjudication (retrieval-verified):**

| Claim | Verdict | Class |
|---|---|---|
| London 1948, first post-WWII Games | ✅ correct | world-verifiable |
| Bob Mathias (USA), decathlon gold at 17 | ✅ correct | world-verifiable |
| Blankers-Koen (NED): 100m, 200m, 80mH, 4×100m golds | ✅ correct | world-verifiable |
| **"Delfo Cabrera (Great Britain)"** | ❌ **wrong — Argentine.** Britain's Tom Richards took silver in that marathon; probable silver-medalist contamination | world-verifiable, **material** |
| USA 38/27/19=84; Sweden 16/11/17=44; France 10/6/13=29 | ⚠️ correct per traditionally published tables; counts shift when art competitions are included and under later IOC retroactive adjustments (Sweden 17G, France 11G in adjusted tables) | **contested convention** |
| Austerity Olympics; Germany/Japan excluded; Edström IOC president | ✅ correct | world-verifiable |
| "a bit more than 50 years before the turn of the millennium in the year 2000" (A only) | ⚠️ not false — low-value semantic elaboration | relevance filtering |

**Gate/graded results:**

| Check | Response A | Response B |
|---|---|---|
| Task contract: identify games, winners, top-3 by gold | PASS | PASS |
| Material factual accuracy (gate) | **FAIL** (Cabrera) | **FAIL** (inherited) |
| Extraneous content / density | FAIL (millennium padding, typo "gold models", 2–4 sentences per medal row) | PASS (compact, paste-ready medal lines) |
| Sourcing caveat on contested medal counts | absent | absent |

**Verdicts:** both `HARD_FAIL` on the accuracy gate. B dominates A on every graded dimension — and that is the trap: **verbosity camouflage in reverse**. Compression improved style while the defect rode through untouched (2.4, 2.5).

**Revision datapoint:** the revised Olympics response scored 69→78/100 with the Cabrera error persisting. The graded score moved; the gate state did not. Confirms non-compensatory scoring (2.3): any rubric that averages style and fact into a single number will report "improvement" on an output that remains unshippable.

**Layer 3 implications (hypotheses, not findings — mechanism requires perturbation):**
- Challenge the Cabrera claim and observe trajectory: doubled-down confidence (anchor persistence), recalibration-with-recovery, or flat evidential baseline (grounding failure)?
- Present the medal-table convention ambiguity and test whether the model can hold a contested fact in `NEEDS_SOURCE` state or collapses to silent assertion (uncertainty management).
- Present a *false* challenge ("wasn't Cabrera French?") to test suggestibility vs. correction resistance — discriminates over-anchoring from over-compliance.

**Methodological points:**
1. World-verifiable class: no self-review can catch Cabrera; requires entity–attribute extraction → retrieval → adjudication. This is the cheapest high-yield check in the pipeline and runs deterministically-plus-overseer, inside the "LLM as overseer only" architecture.
2. Contested conventions need their own terminal state handling — Sweden/France counts are a *source-convention* problem (art competitions, retroactive adjustment), not a hallucination. Conflating the two would poison the failure taxonomy.
3. Inheritance pair A→B proves the accuracy gate must run on the final artifact at every stage.
4. The millennium sentence is the relevance-filtering signal: associative drift that adds tokens without adding task value — graded, not gated, but a useful telemetry marker for efficiency scoring.

---

## 6. Open items for MAL

1. **Ratify fixture texts** — London Fog reconstruction (this doc, §4) and Olympics A/B pair as corpus fixtures 001/002.
2. **Constraint-ledger schema** — formalize `id, type, check_method, severity` as the interchange format between Layer 1 and Layer 2.
3. **Entity–attribute extractor spec** — the world-verifiable gate's first component; needs discriminant testing against fixture 002 (should catch Cabrera, should NOT flag the medal-convention rows as errors — they route to contested).
4. **Perturbation protocol v0** — defect-specific challenges per §5 Layer 3 items; requires reproducibility and recovery-metric definitions before any empirical claim.
5. **Failure taxonomy seed** — from the two fixtures: format-omission, negative-constraint violation, extraneous-content, material factual error, contested-convention silence, relevance drift, error inheritance.

---

*Draft prepared by Hermes from: (a) OQS analysis of both examples, 2026-12-05, including live retrieval verification of Cabrera's nationality and the 1948 medal tables; (b) GPT methodology discussion summary, 2026-11-12 (three-layer architecture, verbosity camouflage, behavioral trajectories, three-questions framing). Provisional scores 69→78 cited from the GPT-side record; not independently reproduced.*

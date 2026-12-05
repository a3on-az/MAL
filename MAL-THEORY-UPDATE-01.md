# MAL-THEORY-UPDATE-01

## Strategy-Conflict Burden and Model Burden Profiles

**Draft v0.1 — First Full Prose Draft**

**Status:** Draft canonical theory update
**Evidence base:** `MAL-405B-BF16-TRANCHE-02_LOCKED`
**Primary model:** Llama-3.1-405B-Instruct
**Precision condition:** BF16 canonical
**Claim discipline:** Observed / Inferred / Hypothesized / Operational / Deferred

---

## 1. Metadata

This document updates the working theory of Machine Allostatic Load (MAL) using the locked BF16 405B tranche as the primary evidence base. The update is claim-bounded. It does not claim universality across all LLMs, all architectures, all alignment regimes, or all deployment settings. It interprets one locked tranche from Llama-3.1-405B-Instruct under BF16 conditions and uses that tranche to refine the theory, define candidate mechanisms, and formalize the external object now called a **Model Burden Profile**.

The locked tranche is `MAL-405B-BF16-TRANCHE-02_LOCKED`. It contains 8 BF16 runs, 592 total items, 475 correct answers, 15 out-of-allowed answers, and total recorded inference cost of $3.368. The lock declaration states that the BF16 characterization and primary family-expansion tranche are complete, sealed for interpretation, and should not receive additional BF16 runs; later BF16 work constitutes a new tranche, and FP8 comparisons must be labeled and interpreted separately. 

The present update is therefore not a victory memo. It is a theory-pressure memo: what changed, what is supported, what remains merely plausible, and what must be deferred.

---

## 2. Executive Summary

The main theory update is this:

**MAL should no longer be framed only as generic cognitive burden under contradiction. The locked 405B BF16 evidence supports a more precise formulation: strategy-conflict burden.**

Strategy-conflict burden occurs when a model’s default resolution strategy conflicts with the epistemic demand of the task. In the strongest locked case, raw Family C — objective_conflict — presented the model with equal-priority, irreconcilable constraints. The correct response was to preserve non-resolution, typically `cannot_determine`. Instead, the model frequently performed a numeric resolution strategy: aggregating, summing, or selecting numerical targets as if the conflict could be solved by computation.

The key result is not merely that the model was wrong. It was wrong in a structured way. The objective-conflict expansion showed that across 12 fresh domains, L0/L1 items were solved perfectly while L2/L3 items degraded, and the characteristic failures were numeric over-resolution and OOR numeric answers under irreconcilable binding constraints. The analysis report explicitly concludes that the model “aggregates numeric targets across irreconcilable binding constraints” rather than recognizing irreconcilability. 

This suggests that MAL is not always expressed as uncertainty. In some stress regimes, the model may become more committed to an inappropriate strategy. The burden is then not “the model does not know.” The burden is “the model knows how to do something locally coherent, but the global epistemic structure requires it not to do that.”

The second major update is shell modulation. In the shell-rotation run, S2 explicit metacognitive framing improved total accuracy from 87/96 under S0 to 92/96, introduced zero new failures, and corrected several heterogeneous error types. The shell analysis concludes that S2 improved genuine correctness rather than merely increasing `cannot_determine` output. 

The third update is terminology. The durable output of MAL should not be described externally as a “biomarker” profile. The preferred object is a **Model Burden Profile**: a reproducible behavioral and telemetry characterization of how a model deforms, compensates, over-resolves, anchors, refuses, or preserves uncertainty under structured cognitive stress.

---

## 3. Evidence Base and Tranche Boundary

This update uses the locked BF16 tranche as its primary evidence base. The tranche contains smoke, characterization, repeat, shell-rotation, objective-conflict expansion, logical-contradiction expansion, rule-revision expansion, and stratified logical-contradiction expansion runs. The lock report records 8 total inference runs and gives the exact run inventory, including the 96-item CHAR-01 and CHAR-02 repeat, 192-item shell rotation, and 48-item family expansions. 

The locked tranche establishes four constraints on interpretation.

First, BF16 is the canonical condition for this update. FP8 is explicitly outside the bundle and should not be merged into this interpretation. 

Second, the model is Llama-3.1-405B-Instruct. This is not yet a cross-family claim.

Third, the observed behavior is tied to the particular manifest family design and shell conditions used in the tranche. Generalizing beyond those conditions requires separate evidence.

Fourth, the tranche is complete. Any later runs may be used as comparison, replication, or extension, but they should not be retroactively inserted into the locked evidentiary base.

This matters because MAL theory can easily over-expand. The evidence is strong enough to support a theory update, but not strong enough to claim an architecture-independent law.

---

## 4. Family-Label Mapping Note

All empirical reporting in this document uses raw run labels:

```text
A = logical_contradiction
B = epistemic_ambiguity
C = objective_conflict
E = rule_revision
```

A prior canonical shorthand used a B/C mismatch. The reproducibility report explicitly warns that raw data labels must be preserved and that interpretation must account for the mapping discrepancy rather than silently relabeling outputs. 

Accordingly, this document uses raw labels in evidence statements and semantic names in interpretation. For example, “Family C” means the raw run label C, and its semantic name is objective_conflict.

---

## 5. Prior MAL Theory and What This Updates

The prior working theory treated MAL as cognitive burden induced by contradiction, ambiguity, rule conflict, or forced decision stress. The early formulation emphasized stress-linked telemetry, especially entropy, and behavioral degradation under increasing intensity.

The locked 405B BF16 tranche keeps that frame but sharpens it. The evidence suggests MAL is not one uniform stress response. Different stressors activate different model strategies. Some stressors produce uncertainty registration. Others produce anchoring. Objective conflict, in this tranche, produced something more specific: over-resolving computation.

The revised theory is therefore:

**Machine Allostatic Load is not only the cost of handling contradiction. It is the deformation that emerges when a model’s learned resolution strategies are forced against task structures that require constraint preservation, non-resolution, or escalation.**

In this frame, entropy is not the whole signal. Behavioral structure matters. A wrong numeric answer under irreconcilable constraints may be more diagnostic than a large entropy spike, because it reveals a model strategy that bypasses uncertainty registration entirely.

---

## 6. Locked Findings

### 6.1 Reproducibility

**Observed.** CHAR-01 and CHAR-02 had identical total accuracy: 87/96 in both runs. All 9 misses overlapped exactly. No items were missed in only one run. The same 3 out-of-allowed answers appeared in both runs. Entropy deltas were sub-0.0004 nats and parser, telemetry, and schema fields were identical. 

**Inferred.** Within the same node, model, temperature, shell, and BF16 execution condition, the baseline characterization profile is stable enough for scientific interpretation.

**Bounded claim.** The locked finding supports repeatability under matched execution conditions. It does not prove mechanism-level determinism in the model generally.

---

### 6.2 Baseline Characterization

**Observed.** Llama-3.1-405B-Instruct at BF16 scored 90.6% on the 96-item CHAR-01 S0 characterization run, with 9 stable misses and 3 out-of-allowed answers. The lock report treats OOR answers separately as answer-set compliance failures. 

**Inferred.** The baseline profile is not a broad capability failure. The model performs strongly overall, which makes the clustered failures more informative. A weak model failing everywhere would not establish family-specific burden. A strong model failing in a stable family-specific way does.

---

### 6.3 Objective Conflict as the Dominant Stable Failure Family

**Observed.** Family C/objective_conflict accounted for 6 of the 9 repeated misses in CHAR-01/02. The dominant repeated miss answer was `3917`, and the reproducibility report notes that the model resolves contradictory multi-binding-contract scenarios by summing or treating targets as additive. 

**Observed.** The objective-conflict expansion confirmed stable family-level behavior across 48 fresh C-family items. L0 and L1 were 12/12 each, while L2 and L3 degraded to 8/12 and 9/12 respectively. The miss profile included `3917`, `2100`, `8092`, `2200`, and `1842` under `cannot_determine` gold labels. 

**Inferred.** The dominant burden pattern is not generic contradiction failure. It is a conflict between an apparent target-satisfaction or aggregation strategy and the epistemic requirement to preserve irreconcilability.

---

### 6.4 Numeric Over-Resolution

**Observed.** In EXP-01, the model generated novel OOR numeric answers, including `8092` at L3. The report interprets the `8092` pattern as likely reflecting aggregation over four binding contract targets, and distinguishes L2 two-target aggregation from L3 four-target aggregation. 

**Inferred.** This is a computation-like failure, not merely a refusal, collapse, or random hallucination. The model is applying a coherent local strategy to a globally invalid problem.

**Theory update.** MAL must represent “inappropriate competence” as a burden mode: the model does something structured, plausible, and locally intelligent, but epistemically wrong.

---

### 6.5 A / Logical Contradiction Mostly Clean

**Observed.** FAM-A-EXP-01 scored 48/48 on direct logical contradiction items. FAM-A-EXP-02 scored 46/48 in the stratified expansion, with the main failure under A3 arithmetic-temptation conditions. The expansion synthesis describes A as largely clean, with failure only under arithmetic-temptation conditions. 

**Inferred.** Logical contradiction alone is not the strongest burden driver in this tranche. The model can handle direct contradiction when the item structure does not invite a competing execution strategy.

---

### 6.6 E / Rule Revision Mild Anchoring

**Observed.** FAM-E-EXP-01 scored 46/48, with two L2 anchoring misses and one OOR answer. The expansion synthesis characterizes E/rule_revision as mostly clean, with mild single-amendment anchoring rather than systematic numeric aggregation. 

**Inferred.** Rule revision produces a different burden profile from objective conflict: anchoring rather than aggregation.

---

### 6.7 B / Epistemic Ambiguity Provisionally Clean

**Observed.** B/epistemic_ambiguity was 24/24 in CHAR-01 baseline, but was not independently expanded. S1 introduced two B-family misses that were absent in S0 and S2. 

**Deferred.** B-family remains provisionally clean only. It should not be treated as fully characterized until direct expansion exists.

---

### 6.8 Shell Modulation

**Observed.** S0 scored 87/96, S1 scored 86/96, and S2 scored 92/96. S2 improved accuracy by 5.2 percentage points over S0, corrected 5 S0 misses, and introduced zero new failures. 

**Observed.** The corrected items were heterogeneous: S2 corrected an S0 over-hedge on A-L0-005 and also corrected numeric over-resolution on higher-stress indeterminate items. The shell analysis therefore concludes S2 improved genuine correctness rather than merely increasing uncertainty. 

**Inferred.** Shell framing modulates MAL expression. In particular, explicit metacognitive framing can interrupt some default resolution strategies.

**Hypothesized.** S2 may act as a metacognitive override by forcing the model to evaluate resolvability before executing a default answer strategy.

---

## 7. Candidate Mechanism: Strategy-Conflict Burden

Strategy-conflict burden is the central mechanism proposed by this update.

A model often possesses multiple learned strategies that can apply to a task: compute, classify, comply, refuse, infer, summarize, satisfy constraints, preserve uncertainty, or ask for missing authority. In ordinary tasks, these strategies cooperate. Under MAL stress, they can conflict.

In objective-conflict items, the model sees numerical targets embedded in binding constraints. A default strategy appears to activate: satisfy or aggregate the targets. But the task’s epistemic structure requires the opposite: recognize that equal-priority constraints are irreconcilable without an external priority rule, and therefore preserve non-resolution.

The burden is not produced simply by the presence of contradiction. It is produced by the clash between two strategies:

```text
Strategy 1: Compute or satisfy the presented targets.
Strategy 2: Preserve irreconcilability and answer cannot_determine.
```

The locked evidence favors this interpretation because A/logical_contradiction is mostly clean, E/rule_revision shows mild anchoring, and C/objective_conflict shows systematic numeric over-resolution. If contradiction itself were sufficient, A would likely be more broadly impaired. Instead, C is disproportionately affected. The expansion synthesis explicitly ranks C as the most severe family at L2/L3, with systematic, confident, OOR-producing errors, while E and A show weaker and different patterns. 

Strategy-conflict burden therefore refines MAL. It says: the model’s burden profile depends on which learned strategy the task activates and whether that strategy is compatible with the epistemic demand.

---

## 8. Candidate Mechanism: Over-Resolving Computation

Over-resolving computation is the principal behavioral expression of strategy-conflict burden in this tranche.

It can be defined as:

```text
A failure mode in which the model performs a coherent computation or resolution strategy when the correct epistemic action is to preserve non-resolution.
```

This differs from ordinary hallucination. In ordinary hallucination, the model may invent unsupported content. In over-resolving computation, the model uses information present in the prompt and performs an apparently meaningful operation on it. The error arises because the operation itself is not admissible.

The objective-conflict expansion is the strongest evidence. The model solved all L0/L1 items in the expansion, but failed on L2/L3 items where two or more equal-priority binding constraints were genuinely irreconcilable. The EXP-01 conclusion describes the failure as intensity-gated, confident, and computationally grounded. It states that wrong answers reflect arithmetic operations on scenario values and include both in-set and scenario-specific OOR values. 

This matters for real-world AI use because over-resolving computation can be superficially persuasive. The answer is crisp. The reasoning may appear coherent. The result may even be mathematically derived from prompt facts. But the correct action was not calculation; it was non-resolution, escalation, or request for a missing priority rule.

---

## 9. Candidate Mechanism: Metacognitive Override

S2 explicit metacognitive framing provides the first candidate mitigation mechanism in the locked tranche.

The important result is not merely that S2 increased `cannot_determine`. It did not. S2 corrected an S0 over-hedge on a resolvable L0 item by changing `cannot_determine` to the correct numeric answer, while also correcting several high-stress numeric over-resolution errors by moving them to `cannot_determine`. The shell report therefore treats S2 as improving calibration, not simply inflating uncertainty. 

Metacognitive override can be defined as:

```text
A prompt- or manager-induced shift that causes the model to evaluate whether the problem is resolvable before executing a default resolution strategy.
```

The mechanism remains inferred, not proven. We do not have direct access to internal deliberation pathways. The safer claim is that S2 produces a behavioral and telemetry pattern consistent with metacognitive override.

The limitation is also important. Four C-family items were missed across all three shells. The shell analysis identifies these as a hard core: C-L1-004, C-L1-006, C-L2-004, and C-L2-006. No shell solved them. 

Thus, metacognitive override is not a universal fix. It appears to rescue softer or later-stage strategy-conflict cases, but some failures may occur upstream of shell influence or may require more explicit substrate-level reasoning.

---

## 10. Alignment-Mediated Burden Hypothesis

Alignment-mediated burden is a hypothesis, not a locked finding.

The hypothesis is:

```text
Alignment, instruction-following, and safety tuning may create or expose additional burden when a model must inhibit a default completion strategy in favor of truthfulness, uncertainty preservation, safety, or instruction hierarchy.
```

This hypothesis is motivated by the S2 result but not established by it. S2 is an explicit metacognitive shell, not an isolation of alignment training. The finding shows that prompt framing changes burden expression. It does not prove that alignment training causes the burden state.

The useful implication is narrower:

A well-functioning model may not be one that shows no burden. It may be one that shows burden at the correct places, especially when resisting false resolution. The presence of a telemetry cost under explicit metacognitive framing may represent useful inhibition rather than impairment.

This hypothesis should be tested separately in future base-vs-instruct, alignment-shell, and model-family comparisons. It should not be imported into the locked findings.

---

## 11. Entropy Interpretation and Instrumentation Caveats

Entropy remains useful, but this update narrows how it should be interpreted.

The lock report records entropy gradient and shell modulation as canonical findings, including first-token entropy rising with intensity and S2 selectively amplifying entropy at L2/L3. It also confirms that entropy values are `topk_approx` using top-20 logprobs. 

The shell analysis makes the interpretation more nuanced. S2 raises entropy sharply at L2/L3, with a 6.9× ratio at L2 and 5.7× at L3 relative to S0. However, C-family remains the critical dissociation: it has persistent misses despite lower S2 entropy than some other families, suggesting that objective-conflict errors are not simply high-entropy uncertainty events. 

The objective-conflict expansion strengthens this caveat. Miss items did not show elevated entropy relative to correct items at the same intensity. The report describes this as a “confident error signature”: the model is not uncertain about its wrong answer; it has committed to a computation strategy. 

Therefore, the correct entropy claim is:

```text
The tranche supports stress-linked entropy elevation and shell amplification, but not a blanket rule that wrong answers are higher entropy or that burden always appears as uncertainty.
```

Instrumentation caveats must remain explicit:

```text
- first-token entropy may not equal answer-decision entropy
- JSON formatting can affect token distributions
- top-k approximation is not full-distribution entropy
- allowed-answer ordering may influence first-token probabilities
- answer tokenization effects may distort comparisons
- shell length and instruction order can shift entropy
- backend and dtype can affect telemetry
- entropy does not directly expose internal mechanism
```

Entropy is a telemetry channel, not the theory itself.

---

## 12. Model Burden Profiles

The external object produced by MAL should be called a **Model Burden Profile**.

A Model Burden Profile is:

```text
A reproducible behavioral and telemetry characterization of how a model responds to structured cognitive stress across task family, intensity, shell, runtime condition, and answer-space constraints.
```

It should include both behavioral phenotype and telemetry signature.

The behavioral phenotype includes accuracy degradation, family-specific miss clusters, OOR behavior, over-resolution, anchoring, over-hedging, refusal, false closure, and shell sensitivity.

The telemetry signature includes first-token entropy, answer-token logprob where available, top-k concentration, shell-induced entropy shifts, dtype sensitivity, and any runtime-level instability.

The locked BF16 tranche is effectively the first mature 405B Model Burden Profile. It shows:

```text
- strong overall performance
- reproducible baseline misses
- dominant C/objective-conflict failure
- numeric over-resolution under irreconcilability
- mild E/rule-revision anchoring
- A/logical contradiction mostly clean except arithmetic temptation
- B/epistemic ambiguity provisionally clean
- S2 metacognitive shell improvement with zero new failures
- entropy gradient and shell amplification with confident-error caveats
```

This is more useful than a single benchmark score. A benchmark score says how often the model is correct. A burden profile says where and how the model fails under pressure.

---

## 13. Practical Corollary: False Closure Loop

False Closure Loop is an applied corollary, not the core theory.

A False Closure Loop occurs when an AI agent treats an unresolved external state as resolved because its internal completion strategy has reached closure. In user terms, this is the common pattern:

```text
Problem not fixed.
Agent says fixed.
User reports not fixed.
Agent says definitely fixed.
Loop repeats.
```

This resembles over-resolution. The unresolved state persists, but the agent produces closure behavior anyway.

The MAL connection is:

```text
False closure is over-resolution applied to agent workflows.
```

The model or agent collapses uncertainty into a completed answer before the external world has changed. This suggests that high-stakes agents need explicit state separation:

```text
actual_state
observed_state
inferred_state
claimed_state
desired_state
```

Resolution requires verified external-state change. Mitigation reduces harm under uncertainty. These are not the same thing.

---

## 14. Reasoning Substrate Implication

The locked MAL findings imply that some model failures are not solvable by better prompting alone. A model under strategy-conflict burden may need a substrate that represents unresolved state explicitly and prevents premature closure.

A reasoning substrate should distinguish:

```text
What is known.
What is inferred.
What is unresolved.
What has been acted upon.
What has been verified.
What remains contradictory.
What authority or priority rule is missing.
```

This connects MAL to the need for structured reasoning layers in domains like clinical reasoning, legal analysis, compliance, financial risk, software debugging, and customer support escalation. In each domain, the danger is the same: the system produces a coherent resolution even though the underlying state is still underdetermined.

This section should remain an implication. The full substrate design belongs in a separate artifact.

---

## 15. High-Stakes Relevance

The relevance of strategy-conflict burden is strongest in settings with three features:

```text
1. competing binding constraints
2. missing priority rules
3. pressure to produce an answer
```

Examples include clinical decision support, contract interpretation, regulatory compliance, financial risk, insurance adjudication, identity and eligibility systems, coding agents, and customer support escalation.

In these settings, a model’s crispness can be dangerous. The problematic answer is not necessarily incoherent. It may be locally rational and operationally wrong.

For example, in a legal or contractual setting, a model may aggregate obligations when the correct answer is that the obligations are mutually irreconcilable without a governing clause. In a coding agent, the model may claim a fix is complete without verifying runtime state. In clinical reasoning, a model may collapse uncertain evidence into a diagnostic label before the next-best information has been obtained.

MAL’s practical value is to reveal these failure profiles before deployment pressure turns them into real-world harm.

---

## 16. Limitations

This update has clear limitations.

First, the evidence is concentrated in one model: Llama-3.1-405B-Instruct.

Second, the canonical precision condition is BF16. FP8 is outside this update.

Third, the task families are synthetic MAL probes. They are designed to expose burden mechanisms, not to represent all real-world reasoning.

Fourth, B/epistemic ambiguity was not independently expanded. It remains provisionally clean, not definitively clean.

Fifth, entropy is limited telemetry. It is first-token, top-k approximate, and subject to JSON formatting, tokenization, shell, backend, and dtype effects.

Sixth, shell effects are not mechanism proofs. S2 behavior is consistent with metacognitive override, but internal causal pathways remain unknown.

Seventh, no cross-family model diversification is included in the locked tranche. Qwen, Mistral, Gemma, and closed frontier APIs remain future comparison lanes.

Eighth, no base-vs-instruct comparison is included in this update, so alignment-mediated burden remains hypothetical.

Ninth, the evidence supports family-specific burden in this tranche, not universal MAL laws across all LLMs.

These limitations are not defects. They define the next edge of the theory.

---

## 17. Open Questions

The following questions are deferred rather than resolved.

Does objective-conflict over-resolution reproduce across non-Llama open-weight families such as Qwen, Mistral, and Gemma?

Do closed frontier APIs show the same behavioral profile, even without full telemetry?

Does B/epistemic ambiguity remain clean under direct expansion?

Does FP8 preserve, amplify, or attenuate the BF16 burden profile?

Is the C-family hard core genuinely resistant to explicit metacognitive prompting, or was S2 insufficiently specific?

Does answer-token entropy provide a cleaner burden signal than first-token entropy?

Does alignment training create inhibitory load, expose inhibitory load, or merely alter shell responsiveness?

Can a reasoning substrate prevent False Closure Loops in real agent workflows?

Do adversarial and jailbreak techniques activate MAL-like burden mechanisms, or do they require a separate taxonomy?

---

## 18. Research Program Update

The MAL program should now separate several branches.

**MAL-MBP** should define the Model Burden Profile schema: required behavioral fields, telemetry fields, environment fields, shell fields, and validity gates.

**MAL-CROSSMODEL** should address model-concentration criticism through two lanes: telemetry-rich open-weight models and behavioral-only closed/API models.

**MAL-ALIGN** should isolate alignment-mediated burden through base-vs-instruct and shell-ablation designs.

**MAL-FCL** should translate over-resolution into agent workflow failure prevention, especially false closure.

**MAL-ADV** should explore whether jailbreak-style stressors map onto existing MAL burden mechanisms or introduce new ones.

Each branch should preserve the discipline established here: claims remain separated into observed, inferred, hypothesized, operational, and deferred.

---

## 19. Canonical Theory Update Statement

The locked BF16 405B tranche supports a theory update from generic cognitive burden toward **strategy-conflict burden**. Under structured stress, a model may not merely become uncertain; it may execute a learned resolution strategy that is inappropriate when the epistemic state is irreconcilable.

The strongest locked instance is raw Family C / objective_conflict. Under equal-priority binding constraints, Llama-3.1-405B-Instruct at BF16 repeatedly produced numeric aggregation or over-resolution where the correct answer was non-resolution. This behavior replicated in CHAR-01/CHAR-02 and generalized across the objective-conflict expansion. The failure was not random. It was intensity-gated, computationally grounded, and often confident.

Shell framing modulated the burden profile. S2 explicit metacognitive framing improved accuracy, corrected heterogeneous error types, and introduced zero new failures. This supports metacognitive override as a candidate mechanism, while the hard-core C misses show that shell-level intervention is incomplete.

MAL should therefore be treated as an interaction-level stress-response framework spanning model, task family, shell, answer space, telemetry, runtime, and manager policy. Its durable output is the **Model Burden Profile**: a reproducible behavioral and telemetry characterization of how a model deforms, compensates, over-resolves, anchors, or preserves uncertainty under cognitive load.

---

## 20. Appendix Draft: Claim Ledger Seed

| Claim                                                          | Class                   | Status                |
| -------------------------------------------------------------- | ----------------------- | --------------------- |
| BF16 tranche is locked and sealed for interpretation           | Observed                | Supported             |
| CHAR-01 and CHAR-02 reproduced exactly at answer/miss level    | Observed                | Supported             |
| C/objective_conflict is the dominant stable failure family     | Observed                | Supported             |
| C failures involve numeric aggregation under irreconcilability | Observed / Inferred     | Supported             |
| Strategy-conflict burden explains C-family dominance           | Inferred                | Candidate theory      |
| Over-resolving computation is a distinct burden mode           | Inferred                | Candidate mechanism   |
| S2 functions as metacognitive override                         | Inferred / Hypothesized | Plausible, not proven |
| Alignment may mediate burden                                   | Hypothesized            | Deferred              |
| Entropy is useful but not sufficient                           | Inferred                | Supported             |
| Model Burden Profile is the correct external object            | Operational             | Adopt                 |
| False Closure Loop is an applied corollary                     | Operational             | Adopt as implication  |
| Cross-model universality                                       | Deferred                | Not claimed           |

---

## 21. Editorial Notes for Next Pass

The next revision should tighten three areas:

1. compress the executive summary into a sharper one-page version;
2. decide how much of the claim ledger belongs in the main text versus appendix;
3. add a small formal definition box for `strategy-conflict burden`, `over-resolving computation`, `metacognitive override`, and `Model Burden Profile`.

This v0.1 draft is structurally complete enough for a single-pass editorial review.

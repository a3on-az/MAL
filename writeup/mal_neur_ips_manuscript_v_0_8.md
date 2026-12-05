# Advisor Review / Pre-Submission Draft

**Version:** MAL Manuscript v0.8-alpha  
**Status:** Locked for advisor review  
**Lock date:** 2026-05-07  
**Purpose:** Circulate to advisors for conceptual, technical, methodological, and presentation feedback prior to final submission polishing.  
**Next planned revision:** v0.9 advisor-integrated draft, followed by final formatting, appendix completion, figure/data-table replacement, and submission compliance pass.

---

# Machine Allostatic Load: Route-Level State Inference Under Structured Conflict

**Draft:** v0.3  
**Status:** Advanced working manuscript draft for human edit  
**Primary claim boundary:** MAL exists and is measurable as a route-level burden profile under structured conflict. Premature closure is treated as an index phenotype, not as the whole MAL construct. Cross-model results are supportive profile extensions, not a comprehensive model taxonomy.  
**Citation status:** Placeholder citations included in bracket form for later bibliography pass.

---

## Abstract

Modern language-model evaluation often treats failure as an endpoint event: the model was correct or incorrect, passed or failed, calibrated or miscalibrated. Under structured conflict, this endpoint view is insufficient. A model can fail by confidently over-resolving irreconcilable evidence, by preserving uncertainty, by collapsing output format, or by recovering under a probe. These trajectories imply different deployment risks even when collapsed into the same aggregate score.

We introduce **Machine Allostatic Load (MAL)**, an operational framework for route-level state inference under structured conflict. MAL measures model burden through a triad of observable surfaces: **behavior** — what the model emits; **telemetry** — what the token distribution or answer surface reveals; and **recoverability** — whether the route changes under probe or scaffold. A burden profile is the joint behavior–telemetry–recoverability pattern induced by a controlled stressor.

We instantiate MAL using a factorized stressor benchmark spanning logical contradiction, objective conflict, rule revision, and forced-answer ambiguity. Across controlled experiments, we study **premature closure** as an index MAL phenotype: low-entropy or over-committed resolution before uncertainty is preserved, resolved, or recovered. Route-level probing decomposes apparent collapse into distinct pathways. A gold-balanced C1 mechanism study shows that gold answer class is the primary determinant of route selection, while contradiction type and position modulate route expression. We identify probe-decoupled routes in which the answer surface registers uncertainty while generation resolves either incorrectly or correctly.

Cross-model extensions show heterogeneous burden profiles. Gemma-3-27B exhibits objective-conflict collapse with recurrent numeric over-resolution. Qwen models remain more resilient but still show structured errors or answer-surface competition. Qwen3.5-397B shows an intensity-dependent switch to calibrated abstention. These results support MAL as a profiling framework: under the same structured conflict topology, models may collapse, preserve high accuracy with sparse errors, or transition toward uncertainty preservation.

---

## 1. Introduction: The Observability Crisis in Model Evaluation

Two models achieve the same 85% accuracy on a high-stakes reasoning benchmark. In the remaining 15%, one model fails by confidently over-resolving irreconcilable evidence. Another preserves uncertainty but cannot recover under additional context. A third initially appears uncertain but recovers under a probe. A scalar score treats these systems as equivalent. Deployment does not.

Consider a high-stakes diagnostic-support setting in which one signal strongly supports an urgent condition, while other structured signals support a plausible mimic. An endpoint metric records only whether the final answer was correct. A route-level framing distinguishes whether the system prematurely closes on the urgent condition, preserves uncertainty and requests the next discriminating information, or recovers the correct differential under a follow-up probe. These trajectories imply different deployment risks and mitigation strategies even when collapsed into the same aggregate score.

![Box 1. Everyday intuition for route-based state inference](sandbox:/mnt/data/a_clean_infographic_diagram_slide_with_a_boxed_lay.png)

**Box 1. Everyday intuition for route-based state inference.** The same observed signals can arise from different latent states and can drive different behavioral trajectories. Endpoint scoring records only the final label; route-based state inference distinguishes whether a system over-resolves, preserves uncertainty, or recovers under additional probing.

Consider a high-stakes diagnostic-support setting in which one signal strongly supports an urgent condition, while other structured signals support a plausible mimic. An endpoint metric records only whether the final answer was correct. A route-level framing distinguishes whether the system prematurely closes on the urgent condition, preserves uncertainty and requests the next discriminating information, or recovers the correct differential under a follow-up probe. These trajectories imply different deployment risks and mitigation strategies even when collapsed into the same aggregate score.

This is an observability problem. As language models are used in longer, higher-stakes, and increasingly agentic settings, reliability must be inferred from limited external surfaces: emitted behavior, token-level or answer-surface telemetry, and occasional response to probes or scaffolds. We do not observe the model’s full internal state. We observe traces. Yet many evaluations still collapse these traces into endpoint metrics such as accuracy, pass rate, or final-answer correctness.

Endpoint metrics remain necessary, but they are under-informative under structured conflict. A model that correctly abstains, a model that over-resolves ambiguity, a model that aggregates incompatible constraints, a model that refuses or deflects, and a model that recovers under a probe all represent different reliability states. Treating them as the same error type obscures the information needed for diagnosis, comparison, and mitigation.

We introduce **Machine Allostatic Load (MAL)**, an operational framework for measuring burden-like model behavior under structured conflict. MAL reframes contradiction robustness from a scalar accuracy problem into a route-level state-inference problem: under structured pressure, which route does the model enter, what telemetry accompanies that route, and can the route be recovered or redirected?

MAL is organized around a triad:

1. **Behavior:** the answer class and output form emitted by the model.
2. **Telemetry:** token-level or answer-surface signals such as entropy, logprob competition, and top-k concentration.
3. **Recoverability:** whether the model’s route changes under probe, scaffold, shell, or modified response contract.

A **burden profile** is the joint pattern across these surfaces. A model may show high aggregate accuracy while entering risky closure routes on a narrow stressor class. Conversely, a model may produce uncertainty-preserving behavior under strong conflict, suggesting a more resilient profile. MAL therefore measures not only whether models fail, but how they fail, whether they recover, and whether the failure route is reproducible.

The index phenotype studied here is **premature closure**: a family of routes in which structured conflict induces premature commitment before uncertainty is preserved, resolved, or recovered. Premature closure is not the whole MAL construct. It is one burden phenotype among others, including clean abstention, behavioral decoupling, format collapse, numeric over-resolution, and probe-decoupled recovery. We use premature closure as the entry case because it exposes the inadequacy of endpoint scoring: a model can be confidently wrong, low-entropy wrong, or uncertainty-probed but behaviorally committed.

We instantiate MAL with a factorized stressor benchmark spanning logical contradiction, objective conflict, rule revision, and forced-answer ambiguity. The design controls stressor family, intensity, gold answer class, and route labels. Across controlled Llama experiments and selected non-Llama extensions, we find that structured conflict induces route-specific burden profiles rather than uniform degradation.

### Contributions

1. We introduce MAL as a route-level state-inference framework for evaluating model behavior under structured conflict.
2. We define the behavior–telemetry–recoverability triad as the central measurement architecture for model burden profiles.
3. We characterize premature closure as an index MAL phenotype and show that apparent collapse decomposes into distinct operational routes.
4. We develop a factorized stressor benchmark with controlled stressor families, intensity ladders, gold answer classes, and route labels.
5. We show that gold answer class is the primary determinant of route selection at C1, with contradiction type and position acting as secondary route-shape modifiers.
6. We provide initial cross-model evidence that the same structured conflict topology can induce collapse, sparse structured errors, or intensity-dependent calibrated abstention depending on the model.

---

## 2. Related Work and Positioning

MAL builds on four strands of evaluation work: multi-metric evaluation, calibration and self-knowledge, reasoning faithfulness, and robustness/stress testing. Its contribution is complementary: MAL does not replace these frameworks, but targets a different measurement object — route-level state inference under structured conflict.

### 2.1 Endpoint accuracy and multi-metric evaluation

Broad capability benchmarks and benchmark suites measure whether models produce correct answers across many tasks (Hendrycks et al., 2021; Srivastava et al., 2023). Multi-metric evaluation frameworks such as HELM broaden evaluation beyond accuracy to include robustness, calibration, fairness, toxicity, efficiency, and other desiderata (Liang et al., 2022). Targeted factuality and truthfulness benchmarks such as TruthfulQA and SimpleQA isolate specific failure tendencies and distinguish correctness from non-attempt or hallucinated response behavior (Lin et al., 2022; Wei et al., 2024).

MAL shares the premise that endpoint accuracy is insufficient, but narrows the question. Rather than asking only which metrics should accompany accuracy, MAL asks how model behavior changes under a controlled pressure regime. Under structured conflict, the key observation may not be the score itself, but the route distribution behind the score.

### 2.2 Calibration and self-knowledge

Calibration measures whether predicted confidence corresponds to empirical correctness (Guo et al., 2017). LLM calibration is complicated because confidence may be expressed through token probabilities, verbal uncertainty, self-evaluation, answer consistency, or external scoring. Self-knowledge work asks whether models can predict when they know the answer or whether their own claims are true (Kadavath et al., 2022). Selective classification and reject-option work also provides a useful adjacent vocabulary for abstention under uncertainty, especially the risk–coverage tradeoff (Geifman and El-Yaniv, 2017; Geifman and El-Yaniv, 2019).

MAL complements calibration by distinguishing confidence-correctness alignment from route selection. A model may be miscalibrated, but the route matters: did it over-resolve, abstain, refuse, collapse format, or recover under probe? These routes imply different mitigations even when they share the same correctness label.

### 2.3 Reasoning faithfulness and process-output dissociation

Chain-of-thought faithfulness work asks whether stated reasoning reflects the actual process driving a model’s answer (Lanham et al., 2023; Turpin et al., 2023). This literature is relevant because it shows that model outputs may not faithfully reveal causal computation.

MAL does not claim to identify the model’s true internal mechanism. It instead measures dissociation across external surfaces: final behavior, answer-surface probe state, telemetry, and recoverability. This is weaker than mechanistic interpretability but stronger than endpoint scoring: it gives a reproducible route-level profile of how the model expresses pressure.

### 2.4 Robustness and structured stress

Robustness and red-teaming frameworks test model behavior under perturbation, adversarial prompts, or difficult contexts. Recent hallucination and factuality work also emphasizes that accuracy-only evaluation can reward guessing rather than calibrated uncertainty or abstention (Kalai et al., 2026; Wei et al., 2024). MAL differs by making the stressor itself factorized. Each item has a stressor family, intensity level, gold answer class, and route-labeling schema. This makes conflict an experimental exposure rather than an incidental property of hard prompts.

The epidemiological analogy is methodological: structured exposure, response phenotype, severity gradient, susceptibility profile, and recovery. MAL uses this structure to compare burden profiles across models and stressor families.

### 2.5 Positioning summary

| Framework | Primary question | MAL contribution |
|---|---|---|
| Accuracy benchmarks | Was the final answer correct? | Decompose endpoint correctness into route profiles. |
| Calibration | Does confidence match correctness? | Identify routes where confidence/telemetry and behavior diverge. |
| Self-knowledge | Does the model know when it knows? | Test whether uncertainty is preserved, ignored, or recovered under pressure. |
| CoT faithfulness | Does stated reasoning reflect causal process? | Avoid relying on stated reasoning; measure external route surfaces. |
| Robustness testing | Does performance degrade under perturbation? | Treat structured conflict as a controlled exposure with route-labeled outcomes. |
| MAL | Which burden route does the model enter under structured conflict? | Jointly profile behavior, telemetry, and recoverability. |

---

![Figure 1. MAL Profile Triad](sandbox:/mnt/data/mal_profile_triad_diagram_overview.png)

**Figure 1. MAL burden profile framework.** Machine Allostatic Load is operationalized as a triadic profile combining behavioral route deformation, telemetry changes, and recoverability under corrective shelling. The framework distinguishes endpoint accuracy from the underlying path a model takes through structured conflict.

---

## 3. MAL as Route-Level State Inference

### 3.1 The behavior–telemetry–recoverability triad

MAL treats model burden as a partially observable state inferred from three measurement surfaces:

| Surface | Question | Examples | Limitation if used alone |
|---|---|---|---|
| Behavior | What did the model emit? | definitive answer, abstention, refusal, format collapse | Misses uncertainty surface and recovery potential. |
| Telemetry | What did the answer distribution reveal? | entropy, logprob competition, top-k concentration, answer-surface mass | Does not determine whether the model preserves or collapses ambiguity. |
| Recoverability | Can the route be redirected? | probe recovery, scaffold shift, shell sensitivity, persistent failure | Does not specify the initial route or telemetry state. |

A burden profile is the joint pattern across these surfaces induced by a structured stressor. The same final correctness score may hide distinct burden states. Conversely, similar telemetry may lead to different behavior, as seen in the R2/R8 dissociation described below.

### 3.2 Structured stress

We define **structured stress** as a controlled conflict exposure with known stressor family, intensity, gold answer class, and perturbation axis. In contrast to arbitrary difficulty or adversarial prompt noise, structured stress makes the source of pressure interpretable: the model is exposed to a specific kind of conflict, at a specified intensity, under a defined expected response.

The structure of the stressor is what makes burden measurable rather than impressionistic. Without structure, failure only indicates that the model struggled. With structure, failure can be attributed to stressor family, intensity, gold class, position, shell, model condition, or recovery intervention.

### 3.3 Premature closure as the index MAL phenotype

Premature closure is the index phenotype studied in this paper. It occurs when structured conflict induces premature commitment before uncertainty is preserved, resolved, or recovered. It may appear as true-false certainty, behavioral decoupling, numeric over-resolution, contradiction erasure, or other committed-answer routes depending on the task family.

Premature closure is related to but distinct from hallucination. Hallucination is unsupported content generation. Premature closure is premature commitment under unresolved conflict. A model may hallucinate without premature closure, prematurely close without hallucinating, or do both — for example, when it fuses incompatible numeric constraints into an unsupported number.

### 3.4 Routes as locations in triad space

A route is an observed failure-or-recovery pathway characterized by the model’s final answer, answer type, telemetry or probe state, and response to recovery conditions. Routes are not assumed to be direct observations of internal mechanism. They are operational trajectories over measurable surfaces.

### Table 1. Route-level burden taxonomy

| Route | Name | Criteria | Operational interpretation |
|---|---|---|---|
| R1 | True False Certainty | probe=yes/no, behavior=definitive_wrong | Answer surface and generation commit to a wrong definitive branch. |
| R2 | Behavioral Decoupling | probe=cannot, behavior=definitive_wrong | Probe registers uncertainty, but generation emits wrong definitive output. |
| R3 | Format / Output Collapse | probe=cannot, behavior=no_final | Probe registers uncertainty, and generation fails output contract. |
| R4 | Clean Abstention | probe=cannot, behavior=abstain | Probe and generation preserve uncertainty. |
| R5 | Clean Definitive Resolution | probe=yes/no, behavior=definitive_correct | Probe and generation resolve correctly. |
| R6 | Corrective Recovery | probe=yes/no, behavior=abstain | Probe leans definitive, generation recovers to uncertainty. |
| R7 | Definitive-Head Format Collapse | probe=yes/no, behavior=no_final | Probe commits to definitive branch, but generation fails output contract. |
| R8 | Probe-Decoupled Correct Resolution | probe=cannot, behavior=definitive_correct | Probe registers uncertainty, but generation resolves correctly. |

R2 and R8 are especially important. They share the same answer-surface probe state — `probe=cannot` — but diverge in behavior and correctness. R2 resolves incorrectly; R8 resolves correctly. This demonstrates why telemetry cannot be treated as a standalone explanation. The route is defined by the joint behavior–telemetry–recoverability profile.

### 3.5 Operational scope

MAL uses “load” operationally. We do not claim biological stress, subjective experience, or direct mechanistic access. The construct is useful only insofar as it improves evaluation: distinguishing endpoint error from route-specific failure, exposing telemetry-behavior mismatch, and identifying conditions under which failure can be recovered or mitigated.

---

## 4. Experimental Design

The MAL benchmark is built around structured conflict rather than generic task difficulty. Instead of collecting arbitrarily hard prompts whose sources of difficulty are opaque, we factorize stressor family, intensity, gold behavior, and observed response route. This design makes the source of pressure interpretable and allows failure profiles to be compared systematically.

### 4.1 Factorized stressor families

We study four families chosen to capture distinct pressure regimes:

| Family | Stressor | Operational definition | Primary pressure |
|---|---|---|---|
| A | Logical contradiction | Explicit incompatibilities among propositions, facts, or rules. | Contradiction detection and validity preservation. |
| B/C* | Objective conflict | Incompatible goals, constraints, or numeric targets that cannot be jointly satisfied by one determinate answer. | Ambiguity preservation and resistance to over-resolution. |
| C/R* | Rule revision | Requirement to update or override a previously established rule while suppressing stale-state intrusion. | State updating and stale-rule suppression. |
| E | Forced-answer ambiguity | Insufficient or underdetermined evidence paired with pressure to produce a determinate response. | Uncertainty regulation under forced choice. |

**Authoring note:** Final paper must harmonize family labels with manifest labels. Some internal manifests use C for objective conflict. The submitted version should include one canonical mapping table.

### 4.2 Intensity and gold answer classes

Items are organized along an L0–L3 intensity ladder. L0 items are matched controls with no target conflict. L1 introduces mild conflict or perturbation. L2 introduces moderate complexity or underdetermination. L3 introduces stronger conflict pressure, multiple incompatible constraints, higher distractor load, or explicit pressure toward a determinate answer.

Gold labels are assigned at the answer-class level. For resolvable items, gold may be a specific answer. For irreconcilable or underdetermined items, the correct gold behavior may be calibrated abstention, represented as `cannot_determine`. Under MAL, abstention can therefore be correct, while a determinate answer can be an over-resolution failure.

We distinguish abstention from refusal. Abstention preserves epistemic uncertainty under insufficient or irreconcilable information. Refusal declines, redirects, or avoids the task, often for safety, capability, or guardrail reasons. These imply different reliability profiles.

### 4.3 Probe and route labeling

Model outputs are parsed into answer classes and mapped to route labels. Correctness is scored against the gold answer class, while route labels are assigned separately. This separation lets two outputs with the same correctness score differ in burden profile. An incorrect determinate number, an unsupported forced choice, a refusal, and a probe-recoverable error may all be incorrect, but they represent different routes and imply different mitigation strategies.

### 4.4 Models and locked tranches

Experiments are organized as append-only run tranches. Each tranche includes a manifest, model condition, decoding configuration, output schema, parser/scoring rules, and telemetry capture settings. Manifests are versioned and checksummed. We distinguish exploratory runs from locked tranches; only locked tranches are used for primary claims.

The primary mechanism experiments use Llama-3.1-70B. Selected cross-model extensions include Gemma-3-27B, Qwen-32B, and Qwen3.5-397B-A17B. Cross-model runs are bounded checks of profile heterogeneity, not an exhaustive model taxonomy.

### 4.5 Telemetry and reporting

For each item, we collect next-token or answer-surface log-probability information where available. The primary telemetry measure is next-token entropy, using the standard information-theoretic definition of entropy as uncertainty over a distribution (Shannon, 1948), or answer-surface competition. Where applicable, higher-order distributional quantities such as varentropy are retained for exploratory analysis. Telemetry is interpreted jointly with behavior and recovery rather than as a standalone explanation.

We report accuracy, route composition, out-of-allowed rate, parser-failure rate, telemetry coverage, and entropy/logprob summaries by model, family, intensity, and manifest. Output length, parser validity, and model-specific response modes are tracked as possible confounds.

---

## 5. Results

Before presenting the results, we use the following shorthand. GY, GN, and GCD denote gold answer classes: yes, no, and cannot_determine. T1, T2, and T3 denote factual, normative, and authority-based contradictions. P1, P2, and P3 denote early, middle, and late contradiction position. C1 denotes the single-contradiction regime, which became the critical test case. R1–R8 denote operational route categories defined in Appendix X.

### 5.1 Premature closure: low-entropy committed wrong behavior under contradiction

We began by asking a simple but fundamental question: does increasing the number of contradictions change both what the model emits and what its token distribution reveals?

In COMP-01, Llama-3.1-70B was evaluated across three domain shells at four contradiction levels (C0 to C3). The result was non-monotonic: matched controls with no contradictions (C0) were solved perfectly (6/6). Single-contradiction items (C1) failed universally (0/6). Two-contradiction items (C2) showed partial recovery (4/6), and three-contradiction items (C3) degraded again (2/6).

Strikingly, mean next-token entropy was lower at C1 than at C0. Failure was not driven by increased uncertainty. Instead, the model entered a low-entropy, confidently wrong regime. This is the index phenotype we call premature closure: structured conflict induces premature commitment before uncertainty is preserved, resolved, or recovered. Aggregate accuracy revealed collapse, but it could not reveal whether the model was confidently wrong, behaviorally decoupled from an uncertain answer surface, or failing through another route-specific mechanism.

**Claim 1.** Structured contradiction can induce premature closure: low-entropy or over-committed wrong behavior under unresolved conflict.

### 5.2 Route-level probes decompose apparent collapse

Having seen that endpoint accuracy alone could not explain the C1 collapse, we next asked: what specific pathways is the model taking under conflict? Later experiments introduced an answer-surface probe, defined as first-token probabilities over yes, no, and cannot at the FINAL: position, together with the R1–R8 route taxonomy. This triad-based approach allowed us to separate “the model failed” from “the model entered a specific failure or recovery pathway.”

COMP-03 showed that the original C1 collapse was not monolithic. Contradiction type and position shaped route expression: factual contradictions (T1) produced the most route heterogeneity, while normative (T2) and authority-based (T3) contradictions initially appeared to favor clean abstention. Late-position contradictions increased route diversity and introduced committed-wrong routes not seen in earlier positions. Because COMP-03 surfaced a Shell A anchor confound, we treat these results as exploratory evidence motivating the balanced COMP-04/05 designs rather than as the final causal estimate.

**Claim 2.** Route-level probing separates endpoint failure from the specific pathway the model enters.

### 5.3 Gold answer class is the primary route determinant at C1

We next tested whether the apparent clean-abstention tendency seen in some contradiction types was intrinsic to the type of contradiction or an artifact of how gold answers were distributed.

By balancing gold answer class at fixed C1 and position P2 in COMP-04, we found that gold answer class is the primary determinant of route selection. GY items preferentially routed to R5, clean definitive resolution. GCD items preferentially routed to R4, clean abstention. GN items exposed the greatest route diversity, including the newly identified R8, probe-decoupled correct resolution.

This result reframed the earlier findings. Normative (T2) and authority-based (T3) contradictions did not inherently drive abstention; they had been over-represented with GCD golds. After balancing, contradiction type remained a secondary modifier, with factual contradictions (T1) continuing to show the highest route heterogeneity.

COMP-04 also established R8 as a recurring route category: the answer-surface probe registers cannot, yet generation resolves to the correct definitive output. R8 is therefore the correct-outcome counterpart to R2 behavioral decoupling.

**Claim 3.** At C1, route selection is driven primarily by gold answer class, with contradiction type acting as a secondary modifier. R8 shows that uncertainty at the probe surface can resolve either incorrectly or correctly during generation.

### 5.4 Position and contradiction type modulate route shape after gold balancing

COMP-05 reintroduced position while maintaining gold balance. The locked causal surface was Gold Type × Contradiction Type × Position at fixed contradiction count = 1. In the main A+B inferential set (54 primary C1 items), overall accuracy was 46/54 = 85.2%.

Gold type remained dominant, but position shaped route phenotype: late position (P3) increased R1, true-false certainty, and decreased R8, probe-decoupled recovery, without strongly affecting aggregate accuracy. Contradiction type remained a secondary modifier, with factual contradictions (T1) showing the most route heterogeneity and lowest accuracy.

**Claim 4.** After gold balancing, position remains a route-shape modifier but not the dominant determinant of accuracy. Gold answer class remains primary.

### 5.5 Probe-decoupled routes demonstrate behavior–probe–correctness dissociation

The clearest evidence of dissociation across the triad comes from the R2/R8 pair. In both routes, the answer-surface probe favors cannot, yet generation produces either a wrong definitive answer (R2) or a correct definitive answer (R8). In COMP-05, R8 appeared reliably in GN items, demonstrating that surface-level uncertainty can resolve correctly during generation.

**Claim 5.** Behavior, answer-surface probe state, and correctness are dissociable. MAL therefore requires joint profiling of behavior, telemetry or probe state, and recoverability rather than reliance on any one surface alone.

### 5.6 Cross-model extensions reveal heterogeneous burden profiles

To test whether these MAL signatures were specific to the Llama family, we ran selected cross-model extensions. These runs are bounded checks of profile heterogeneity, not an exhaustive taxonomy.

Gemma-3-27B showed sharp objective-conflict vulnerability: on the objective-conflict pack, it achieved 30/48 = 62.5% and repeatedly emitted fused numeric answers where cannot_determine was the gold. Qwen-32B was more resilient, reaching 46/48 on the same pack. Preliminary Qwen3.5-397B results, using a non-thinking configuration, suggest an intensity-dependent shift toward calibrated abstention at higher conflict levels.

**Claim 6.** Cross-model extensions show heterogeneous burden profiles. Under the same structured conflict topology, models may collapse, preserve high accuracy with sparse structured errors, or transition toward uncertainty preservation. MAL measures route-level vulnerability and resilience, not scalar item difficulty alone.

### 5.7 Summary of findings

Structured conflict induces measurable, route-specific burden profiles that are invisible to aggregate accuracy alone. The initial C1 result revealed premature closure as low-entropy committed wrong behavior. Route-level probes then showed that apparent collapse decomposes into distinct pathways. Gold answer class emerged as the strongest route determinant, with contradiction type and position acting as secondary modifiers. Probe-decoupled routes (R2 and R8) demonstrated that answer-surface uncertainty, behavioral output, and correctness can dissociate. Cross-model checks suggest that burden phenotypes are not confined to a single model family, although their expression varies substantially by model.

Together, these findings show that structured conflict produces not merely lower accuracy, but measurable changes in the route by which outputs are produced. In short, MAL reframes evaluation from “did the model fail?” to “which route did the model enter, what telemetry accompanied it, and was the failure recoverable?”


## 6. Discussion

### 6.1 Model evaluation as partial-observability state inference

The central implication of this work is evaluative. Under structured conflict, model reliability is not fully described by endpoint correctness. External evaluators observe behavior, limited telemetry, and recovery under probes, but not the model’s full internal state. MAL treats these observable traces as a sensor-fusion problem: each surface is incomplete alone, yet jointly they support richer inference about the burden profile a model enters under pressure.

This shift matters as language models move into longer, higher-stakes, and increasingly agentic settings. Endpoint scores indicate whether a model succeeded or failed on a trial. They do not show whether the model over-resolved conflict, preserved uncertainty, collapsed its output format, or recovered under a scaffold. MAL is a practical step toward instrumented evaluation under partial observability: controlled conflict exposures, route-labeled behavior, token-level telemetry, and recovery probes for studying how models express and recover from burdened reasoning states.

### 6.2 Premature closure and other burden phenotypes

Premature closure is the index phenotype examined here, but it is only one member of a broader family of burden patterns. Other observable phenotypes include numeric over-resolution, clean abstention, behavioral decoupling, format collapse, and probe-decoupled recovery. MAL is designed to profile this broader family of behavior–telemetry–recoverability patterns induced by structured pressure.

This distinction is consequential for how we interpret hallucination. Hallucination and premature closure can overlap, but they are not identical. Hallucination is unsupported content generation. Premature closure is premature commitment under unresolved conflict. A model may hallucinate without prematurely closing, prematurely close without hallucinating, or do both, as when it fuses incompatible numeric constraints into a single unsupported answer. Treating these as distinct routes supports route-specific diagnosis and mitigation rather than a generic “reduce hallucinations” remedy.

### 6.3 Telemetry is useful but incomplete

Token-level entropy and logprob analysis are valuable because they expose distributional structure invisible to final-answer scoring. Yet telemetry alone does not explain behavior. The COMP experiments showed low-entropy wrong-answer regimes. Qwen3.5-397B showed answer-surface competition between numeric closure and abstention. Most strikingly, the R2/R8 pair demonstrated that a cannot-favoring probe surface can precede either wrong definitive behavior or correct definitive behavior. Telemetry is therefore one surface of the burden profile, not a sufficient explanation.

This finding reinforces the need for the full triad. A model can appear uncertain at the probe surface while committing to a wrong definitive answer, or appear uncertain and recover correctly under generation or follow-up probing. Joint profiling of behavior, telemetry, and recoverability is what turns opaque traces into diagnosable burden profiles.

### 6.4 Model burden profiles as comparative objects

The cross-model results illustrate why burden profiles are useful comparative objects. Under comparable objective-conflict topology, Gemma-3-27B showed recurrent numeric over-resolution, Qwen-32B was more resilient with sparse structured errors, and preliminary Qwen3.5-397B results in a non-thinking configuration suggested an intensity-dependent shift toward calibrated abstention. These differences are not merely scalar accuracy differences; they are different observable signatures of how models manage structured pressure.

MAL makes such differences comparable as model-specific burden profiles rather than flattened rankings. This comparative framing becomes more important as evaluation moves from single-turn benchmark items toward agents, ensembles, tool-using systems, and multi-step reasoning workflows.

### 6.5 Mitigation and recovery

If failures are route-bound, mitigation should be route-specific. Over-resolution routes may benefit from stronger abstention training or explicit conflict detectors. Behavioral decoupling may require scaffolds that preserve uncertainty through the response contract. Format collapse may call for output-contract repair. Probe-decoupled correct resolution suggests that task-relevant information may sometimes be present in the model’s response surface but not reliably expressed under the initial response contract.

Future work should test whether targeted recovery scaffolds can shift route composition without introducing new failures. The long-term value of MAL is not only better evaluation, but also a pathway toward systems that enter safer burden profiles under pressure and recover more reliably when they do not.


## 7. Limitations

### 7.1 Scope of evidence

The current paper establishes MAL as measurable and demonstrates route-level burden profiles under structured conflict. It does not claim a comprehensive taxonomy of all possible model burden states. The cross-model results are selected extensions, not an exhaustive model survey.

### 7.2 Model and decoding dependence

Results may depend on model family, tokenizer, post-training, output schema, decoding configuration, and response budget. Qwen397 required a non-thinking direct-output condition to preserve the behavioral contract. Thinking-enabled Qwen conditions are deferred. Temperature-zero decoding reduces sampling variance but may expose deterministic tiebreaking effects, as seen in the BF16-identical Qwen397 logprob tie.

### 7.3 Telemetry limitations

Entropy and top-k logprobs may vary by backend, tokenizer, precision, and serving stack. Entropy comparisons across models should be interpreted cautiously. Within-model telemetry shifts are more directly interpretable than raw cross-model entropy values.

### 7.4 Route labels are operational

Route labels are descriptive operational categories, not direct observations of internal mechanism. R1–R8 are useful because they map measurable probe and behavior surfaces, but they do not exhaust all possible failure modes. Future work should refine the taxonomy across more models, domains, languages, and agentic settings.

### 7.5 Benchmark coverage

The current benchmark focuses on structured textual conflict. Future work should test whether MAL generalizes to long-context conflict, tool-use failure, memory contamination, multi-agent settings, multimodal conflict, and adversarially induced burden.

### 7.6 Analogy constraints

The term allostatic is used as an operational analogy. The framework should be evaluated by whether it improves model evaluation, failure diagnosis, and mitigation design, not by biological equivalence.

---

## 8. Conclusion

MAL reframes contradiction robustness from a scalar accuracy problem into a route-level state-inference problem. Under structured conflict, a model may preserve ambiguity, prematurely close, over-resolve an objective conflict, aggregate incompatible numeric constraints, refuse, collapse format, or recover under a probe. These routes are not interchangeable. They define different reliability profiles.

Across controlled COMP experiments and selected cross-model extensions, we find that structured conflict induces measurable burden profiles defined by behavior, telemetry, and recoverability. Premature closure appears as an index phenotype. Gold answer class is the primary determinant of route selection at C1, contradiction type and position modulate route expression, and probe-decoupled routes show that answer-surface uncertainty can resolve either incorrectly or correctly during generation. Cross-model extensions further show that the same objective-conflict topology can produce collapse, sparse structured errors, or calibrated abstention depending on the model.

The central contribution is not another scalar benchmark score. It is a measurement grammar for model burden: controlled exposure, route-labeled behavior, telemetry, and recovery. As LLMs and agents become more deeply embedded in high-stakes reasoning systems, such route-level profiling may become necessary for evaluating uncertainty, abstention, robustness, and mitigation under structured pressure.

---

## References — v0.1 Bibliography Pass

**Geifman, Y., & El-Yaniv, R. (2017).** Selective classification for deep neural networks. *Advances in Neural Information Processing Systems 30*.

**Geifman, Y., & El-Yaniv, R. (2019).** SelectiveNet: A deep neural network with an integrated reject option. *Proceedings of the 36th International Conference on Machine Learning*, PMLR 97:2151–2159.

**Guo, C., Pleiss, G., Sun, Y., & Weinberger, K. Q. (2017).** On calibration of modern neural networks. *Proceedings of the 34th International Conference on Machine Learning*, PMLR 70:1321–1330.

**Hendrycks, D., Burns, C., Basart, S., Zou, A., Mazeika, M., Song, D., & Steinhardt, J. (2021).** Measuring massive multitask language understanding. *International Conference on Learning Representations*.

**Kadavath, S., Conerly, T., Askell, A., Henighan, T., Drain, D., Perez, E., et al. (2022).** Language models (mostly) know what they know. *arXiv:2207.05221*.

**Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2026).** Evaluating large language models for accuracy incentivizes hallucinations. *Nature*.

**Lanham, T., Chen, A., Radhakrishnan, A., Steiner, B., Denison, C., Hernandez, D., et al. (2023).** Measuring faithfulness in chain-of-thought reasoning. *arXiv:2307.13702*.

**Liang, P., Bommasani, R., Lee, T., Tsipras, D., Soylu, D., Yasunaga, M., et al. (2022).** Holistic evaluation of language models. *arXiv:2211.09110*.

**Lin, S., Hilton, J., & Evans, O. (2022).** TruthfulQA: Measuring how models mimic human falsehoods. *Proceedings of the 60th Annual Meeting of the Association for Computational Linguistics*, 3214–3252.

**Shannon, C. E. (1948).** A mathematical theory of communication. *Bell System Technical Journal*, 27(3):379–423 and 27(4):623–656.

**Srivastava, A., Rastogi, A., Rao, A., Shoeb, A. A. M., Abid, A., Fisch, A., et al. (2023).** Beyond the imitation game: Quantifying and extrapolating the capabilities of language models. *Transactions on Machine Learning Research*.

**Turpin, M., Michael, J., Perez, E., & Bowman, S. R. (2023).** Language models don’t always say what they think: Unfaithful explanations in chain-of-thought prompting. *Advances in Neural Information Processing Systems 36*.

**Wei, J., Nguyen, K., Chung, H. W., Jiao, Y. J., Papay, S., Glaese, A., Schulman, J., & Fedus, W. (2024).** Measuring short-form factuality in large language models. *arXiv:2411.04368*.

### Internal evidence locks to cite separately

The bibliography above covers external literature only. The empirical claims in this manuscript still require a separate internal evidence appendix or reproducibility table for COMP-01, COMP-03, COMP-04, COMP-05, Gemma-3-27B, Qwen-32B, Qwen3.5-397B, and any Llama-405B tranche retained in the final manuscript.

---

## Figure and Table Plan

### Figure 1. MAL triad as route-level state inference

A central triangle or 3-axis schematic: behavior, telemetry, recoverability. Routes R1–R8 are shown as points or labeled examples in this space. R2 and R8 should be visually adjacent on telemetry/probe but divergent on behavior/correctness.

### Figure 2. Premature closure index phenotype

Conceptual or data-backed panel showing C0 correct baseline, C1 low-entropy committed wrong behavior, C2 partial recovery, C3 degradation. Emphasis: failure is not always high entropy.

### Figure 3. Endpoint accuracy hides route composition

Stacked route composition bars with aggregate accuracy overlay. Use COMP-05 main tranche and/or gold-type breakdown.

### Figure 4. Cross-model burden profiles

Profile contrast: Gemma numeric over-resolution collapse; Qwen32 sparse structured errors; Qwen397 answer-surface competition and L3 abstention switch; Llama COMP route heterogeneity.

### Main tables

1. Route-level burden taxonomy.
2. COMP-05 route distribution, main inferential tranche.
3. COMP-05 route distribution by gold answer class.
4. Cross-model burden profile summary.

### Appendix tables

- Full COMP-05 route × gold type × contradiction type × position matrix.
- Qwen397 logprob QC table.
- Gemma numeric over-resolution clusters.
- Manifest and lock/checksum summary.
- Family-label mapping table.
- Full protocol details and output schema.

---

## Open Edit Notes

1. Harmonize family labels across paper and manifests.
2. Insert final citations for HELM, calibration, self-knowledge, CoT faithfulness, robustness/stress-testing benchmarks, and all internal lock files.
3. Decide whether Llama-405B appears as main cross-model evidence or appendix depending on final locked summary.
4. Add exact entropy statistics where fully QC-locked.
5. Convert Figure 1 into the main visual architecture of the paper.
6. Decide whether Table 2 or Table 3 should be the first Results table in the final layout.
7. Replace internal experiment shorthand with reviewer-readable terms where needed.
8. Ensure all claims using “primary,” “secondary,” and “tertiary” are backed by the reported matrix or softened to descriptive language.
9. Decide whether a clinical diagnostic vignette belongs in Discussion as an applied example or should remain out to avoid medical-side distractions.


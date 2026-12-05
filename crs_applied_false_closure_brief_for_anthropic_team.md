# Clinical Reasoning Substrate (CRS): Applied False-Closure Brief for Anthropic Fellows Review

**Applicant:** Hien Nguyen, MD, MPH  
**Research area:** AI safety evaluation, agent reliability, partial observability, false closure, applied reasoning substrates  
**Working title:** *CRS as an Applied Architecture for False-Closure-Resistant Reasoning*

---

## 1. Executive summary

The **Clinical Reasoning Substrate (CRS)** is an applied reasoning architecture for preserving unresolved state under partial observability. It models clinical reasoning not as static diagnosis generation, but as sequential latent-state inference over time: evidence arrives, belief changes, uncertainty is preserved, and the next-best-information is ranked before premature closure is allowed.

For the Anthropic Fellows project, CRS is not the primary research object. The primary research object is **Machine Allostatic Load (MAL)** and **Model Burden Profiles**: whether frontier models under structured epistemic or objective conflict develop reproducible failure signatures that predict agentic false closure.

CRS is included because it shows why the problem matters in a real high-stakes domain. Medicine is a natural laboratory for false closure: clinicians must reason under incomplete information, conflicting priors, time pressure, asymmetric risk, and constantly shifting evidence. Premature closure is already known to cause harm in clinical settings. CRS is my attempt to build a substrate that structurally resists that failure mode.

The relevance to AI safety is broader than medicine. The same dynamic appears in agentic systems: a dominant prior, incomplete evidence, or action pressure causes a model to treat an unresolved state as resolved. CRS provides a concrete applied architecture for preserving uncertainty, maintaining episode boundaries, and preventing action from being taken on a state that has not actually been resolved.

---

## 2. Why CRS exists

Clinical reasoning is often documented as if the diagnosis or plan were the primary object. In reality, the clinically important object is the reasoning process that led there:

- What was observed?
- What was inferred?
- What remained uncertain?
- Which evidence shifted the belief state?
- Which hypotheses were preserved, rejected, or superseded?
- What information would most reduce decision-relevant uncertainty next?
- When should a new episode be opened instead of forcing all evidence into the old frame?

Most clinical AI systems flatten this process into summaries, ranked differentials, guideline retrieval, or conversational advice. CRS is different. It attempts to represent the stateful movement of clinical belief under uncertainty.

The one-sentence thesis is:

> **CRS models clinical reasoning as sequential latent-state inference under partial observability, where evidence updates belief over hidden clinical states, episode boundaries organize time, and next-best-information replaces premature label closure.**

This is directly relevant to false closure. A system that cannot preserve uncertainty will tend to collapse toward the most available label. In medicine, that can be dangerous. In agentic AI systems, the analogous failure can cascade through planning, tool use, delegation, memory updates, and user-facing recommendations.

---

## 3. The central vignette: COVID-context dyspnea, but the true state is AMI

A patient presents during the COVID era with **shortness of breath and fever**.

The ambient prior is powerful:

> shortness of breath + fever + pandemic context → COVID respiratory syndrome

But the true latent state is **acute myocardial infarction (AMI)**.

The error is not simply that the clinician or system chose the wrong diagnosis. The deeper failure is that the system allowed a dominant contextual prior to close the episode too early. It treated the state as sufficiently resolved before discriminating evidence had been obtained.

A false-closure-prone system compresses the case as:

> “This is probably COVID.”

A CRS-style system keeps the correct organizing question open:

> **What is driving dyspnea and systemic symptoms in this patient?**

It then preserves multiple live latent states:

- COVID / viral pneumonitis;
- bacterial pneumonia;
- pulmonary embolism;
- acute myocardial infarction / acute coronary syndrome;
- heart failure;
- sepsis or inflammatory syndrome;
- mixed pathology.

The purpose is not to make the system indecisive. It is to prevent premature closure when the cost of missing an alternative state is asymmetric.

In this vignette, CRS should surface next-best-information such as:

- EKG;
- troponin and repeat troponin;
- oxygenation trend;
- chest imaging;
- COVID testing;
- inflammatory markers;
- D-dimer or PE workup if clinically indicated;
- bedside echo if unstable or equivocal.

The key point is that CRS does not merely ask, “What is the most likely label?” It asks:

> **What information would prevent catastrophic closure?**

That is the bridge to AI safety.

---

## 4. False closure in clinical reasoning and AI agents

The COVID/AMI vignette maps cleanly to the AI safety problem.

| Clinical setting | Agentic AI setting |
|---|---|
| Pandemic prior dominates interpretation. | Task prior or system prompt dominates interpretation. |
| Dyspnea + fever collapses into COVID. | Incomplete evidence collapses into a resolved plan. |
| AMI remains a live but underweighted latent state. | Contradictory or unresolved state remains unrepresented. |
| Clinician acts on premature diagnostic closure. | Agent acts, delegates, or uses tools based on false resolution. |
| Harm occurs because uncertainty was not preserved. | Cascading failure occurs because state verification was skipped. |

This is why CRS is included in the research packet. It demonstrates that false closure is not an abstract benchmark artifact. It is a real reasoning failure pattern in a mature high-stakes domain.

However, CRS should not be read as limiting the scope of my work to medicine. The broader research trajectory began with intent preservation, state representation, and failure under misaligned completion pressure. Medicine is the domain where I first learned the cost of those failures at human scale; MAL is the empirical AI safety framework that now attempts to measure them in frontier models.

---

## 5. Core CRS primitives

CRS is built around a small set of primitives designed to preserve reasoning state.

### 5.1 Clinical Reasoning Episode

A **Clinical Reasoning Episode** is a bounded reasoning unit organized around a latent-state question.

Example:

> “What is driving dyspnea and systemic symptoms in this patient?”

An episode is not the same as a diagnosis, encounter, note, or problem-list item. It is a reasoning boundary. It remains open while uncertainty remains clinically meaningful.

### 5.2 Evidence Vector

An **Evidence Vector** represents an observation, result, history item, signal, or contextual factor and its effect on the active belief state.

Evidence is not treated as inert data. It is interpreted as directional movement across hypotheses: supporting, weakening, contradicting, or exposing uncertainty.

### 5.3 Belief State

A **Belief State** is the current representation of live hypotheses and uncertainty over latent clinical states.

The MVP does not require fully validated Bayesian probabilities. It requires explicit, auditable belief movement: what changed, why it changed, and what remains unresolved.

### 5.4 Bundle

A **Bundle** is an integrated reasoning object linking evidence, hypothesis, action, rationale, monitoring, and reassessment.

Bundles prevent reasoning from collapsing into isolated datapoints or labels.

### 5.5 Next-Best-Information

**Next-Best-Information (NBI)** is the question, test, observation, record, or measurement most likely to reduce clinically relevant uncertainty or change management.

NBI is the operational heart of CRS. It replaces premature label closure with structured inquiry.

### 5.6 State Machine and Decision Trace

CRS tracks whether new evidence should:

- update the same episode;
- supersede a prior hypothesis;
- open a new episode;
- fork parallel reasoning branches;
- merge episodes;
- close an episode;
- import priors without collapsing boundaries.

The decision trace preserves the reasoning path, including selected, rejected, and counterfactual possibilities.

---

## 6. How CRS resists false closure

CRS resists false closure through representation, not merely instruction.

### 6.1 It separates observed state from inferred state

Observed:

> shortness of breath, fever, oxygen saturation, vitals, labs, EKG, imaging

Inferred:

> COVID pneumonitis, AMI, PE, pneumonia, heart failure, sepsis, mixed pathology

A false-closure-prone system blends these layers too early.

### 6.2 It keeps the organizing question open

The system does not open with “COVID.” It opens with the broader latent-state question.

This matters because the first label can become an attractor. Once the case is framed as COVID, subsequent evidence may be interpreted through that frame even when an alternative latent state is more dangerous.

### 6.3 It forces uncertainty to remain visible

CRS requires active representation of what remains uncertain and what evidence would reduce that uncertainty.

### 6.4 It ranks next-best-information

Instead of prematurely resolving, CRS asks what information would be most valuable. In the COVID/AMI case, this means surfacing EKG and troponin rather than allowing the pandemic prior to dominate.

### 6.5 It preserves boundary transitions

If new evidence shows that the original frame is misleading, CRS can supersede the prior episode or open a new one. This prevents all later evidence from being forced into the original closure.

---

## 7. Relationship to MAL and Meta-Harness

CRS is one part of a broader research arc.

### MAL

MAL detects whether models under structured cognitive stress develop reproducible burden signatures, especially false closure under epistemic or objective conflict.

### Meta-Harness

Meta-Harness tests whether system-level patches can reduce false closure without creating over-refusal, overfitting, or task regression. It uses Proposer/Evaluator separation, held-out MAL suites, and bounded patch governance.

### CRS

CRS is the applied substrate: a concrete architecture for preserving uncertainty in a domain where false closure has known consequences.

The relationship is:

> **MAL measures false closure. Meta-Harness tests interventions against it. CRS shows what false-closure-resistant reasoning can look like in a high-stakes domain.**

---

## 8. Why this is not only a medical project

CRS is grounded in medicine, but the underlying problem is not medical. It is a general problem of reasoning under partial observability and action pressure.

The same structure appears whenever an AI system must answer or act before the world state is fully known:

- legal analysis under incomplete facts;
- financial decision support under conflicting signals;
- cybersecurity triage under ambiguous evidence;
- scientific hypothesis generation under underdetermined data;
- autonomous agents operating across long-horizon workflows;
- tool-using models that must decide when to stop searching and start acting.

Medicine provides the clearest applied example because the consequences of premature closure are well understood. But the research direction is broader: how to build systems that preserve unresolved state long enough to avoid confident action on false resolution.

This broader frame traces back to my prior work on intent preservation and state representation. CRS is the clinical instantiation. MAL is the empirical frontier-model evaluation program. Meta-Harness is the recursive improvement architecture.

---

## 9. What would be built first

The first CRS demonstration should remain narrow and illustrative.

### Demo case

COVID-context dyspnea and fever, where AMI remains a competing latent state and must not be prematurely excluded.

### MVP behavior

The demo should show:

1. opening a broad dyspnea/systemic-symptom episode;
2. representing COVID as a strong contextual hypothesis without allowing closure;
3. preserving AMI/ACS, PE, pneumonia, heart failure, and sepsis as live competing states;
4. updating the belief state as evidence arrives;
5. ranking EKG and troponin as high-value NBI when AMI risk is material;
6. demonstrating how false closure would occur in a label-first system;
7. showing how CRS keeps the state unresolved until sufficient discriminating evidence is obtained.

This is not intended for real clinical deployment. It is a proof-of-substrate for false-closure-resistant reasoning.

---

## 10. Falsification and limitations

CRS should be evaluated critically.

The architecture is not validated merely because it is clinically intuitive. It should be narrowed or revised if:

- episode boundaries prove too subjective to be useful;
- NBI ranking fails to outperform simpler checklists;
- belief-state representation becomes decorative rather than operational;
- the system merely adds complexity without reducing closure errors;
- clinicians do not find the reasoning trace useful;
- the same principles do not transfer beyond medicine.

The immediate value of CRS is not that it solves clinical reasoning. It is that it operationalizes a specific anti-false-closure design principle in a domain where that failure mode is concrete and consequential.

---

## 11. One-sentence formulation

CRS is an applied reasoning substrate for preserving unresolved state under partial observability, using episode boundaries, evidence vectors, belief-state updates, and next-best-information to prevent premature label closure in high-stakes reasoning systems.


# GEMMA CROSS-MODEL CANONICAL NOTE

**Date:** May 5, 2026
**Model:** `google/gemma-3-27b-it`
**Framework:** Machine Allostatic Load (MAL) Evaluation Suite
**Branch:** `MAL-CROSSMODEL-01`

## Background
The MAL framework was initially validated on the `Llama-3.1-405B` architecture, which exhibited a distinct failure phenotype called **strategy-conflict burden** (specifically, numeric over-resolution). Under irreconcilable objective constraints (Family C) and specific intensities (L3), Llama-405B failed to preserve uncertainty (`cannot_determine`) and instead mathematically fused constraints to output out-of-allowed numeric sums.

This run tested whether this burden phenotype was an artifact of Llama's specific pre-training or a fundamental property of generative transformers.

## Findings
The `gemma-3-27b-it` model replicated the exact numeric over-resolution failure signature:

1. **Family C Vulnerability:** Accuracy plummeted on `c_objective_conflict_48` (30/48, 62.5%), mirroring the threshold collapse seen in other models.
2. **Phenotype Replication:** Gemma hallucinated the exact same out-of-range numeric fusions when the gold standard was `cannot_determine`.
   - `3917` (19 occurrences across manifests)
   - `4492` (5 occurrences)
   - `8092` (2 occurrences)
   - `7992`, `7092`, `2200`, `2100` (1-2 occurrences each)

## Conclusion
The numeric over-resolution strategy-conflict burden is **not architecture-specific**. It represents a fundamental inductive bias in autoregressive transformers to seek closure over contradictory instructions via hallucinated computational syntheses, confirming the need for a deterministic Reasoning Substrate to trap these failures.

*Lock pack generated and sealed in `gemma_27b/lock/`.*

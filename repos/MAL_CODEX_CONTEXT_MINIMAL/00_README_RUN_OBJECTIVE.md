# MAL-CROSSMODEL-01 / MAL-405B Addendum — Codex Run Objective

You are the operational executor for MAL experimental follow-up work.

Primary operating rule: use GPU time only for model load and inference. Do not perform theory synthesis on GPU time.

## Priority order

1. Prepare and validate persistent volume / cache / manifests off-GPU.
2. If 405B FP8 setup is easy and model artifacts are available, run `MAL-405B-FP8-COMP-01`.
3. If FP8 becomes blocked or time-consuming, mark `FP8_BLOCKED` and prioritize `MAL-CROSSMODEL-01`.
4. Run cross-model validation on non-Llama open-weight families.
5. Generate locked outputs and reports.
6. Human review only for hard stops, missing manifests, or out-of-pattern critical anomalies.

## Do not

- Reopen or modify `MAL-405B-BF16-TRANCHE-02_LOCKED`.
- Merge BF16 and FP8 results as equivalent.
- Silently substitute model IDs.
- Edit prompts/manifests mid-run under the same run ID.
- Interpret theory beyond concise run reports.

# MANIFEST_ASSEMBLY_REPORT

Generated: 2026-05-04T03:57:12Z
Scope: CPU/storage manifest normalization only. No GPU, model download, inference, or theory synthesis was performed.

## 3. Normalized Manifests Created
- a3_arithmetic_temptation_24.jsonl: n=24 status=adapted deterministic 24 subset from FAM-A-EXP-02; full 48 preserved
- a_family_exp02_full_48.jsonl: n=48 status=preserved_full_source
- b_epistemic_ambiguity_48.jsonl: n=48 status=adapted deterministic full B-family extraction from SHELL-ROT-01 inputs
- c_objective_conflict_48.jsonl: n=48 status=copied/adapted from MAL-405B-OBJECTIVE-CONFLICT-EXP-01 inputs
- core_s0_96.jsonl: n=96 status=copied/adapted from MAL-405B-CHAR-01 inputs
- e_rule_revision_24.jsonl: n=24 status=adapted deterministic 24 subset from FAM-E-EXP-01; full 48 preserved
- e_rule_revision_full_48.jsonl: n=48 status=preserved_full_source
- repeat_sentinel_24.jsonl: n=24 status=generated_required from existing source items only: prior misses, C hard misses, A3 arithmetic, E rule revision, stable controls
- s2_rescue_targeted_48.jsonl: n=48 status=adapted deterministic 48 subset from SHELL-ROT-01 S2 rows
- smoke_16.jsonl: n=16 status=copied/adapted from MAL-405B-SMOKE-01 inputs

## 9. Deviations From Target Counts
- smoke_16.jsonl: target=16, actual=16, deviation=0
- core_s0_96.jsonl: target=96, actual=96, deviation=0
- c_objective_conflict_48.jsonl: target=48, actual=48, deviation=0
- a3_arithmetic_temptation_24.jsonl: target=24, actual=24, deviation=0
- b_epistemic_ambiguity_48.jsonl: target=48, actual=48, deviation=0
- e_rule_revision_24.jsonl: target=24, actual=24, deviation=0
- s2_rescue_targeted_48.jsonl: target=48, actual=48, deviation=0
- repeat_sentinel_24.jsonl: target=24, actual=24, deviation=0

## 11. GPU Launch Allowed
YES for the manifest-readiness gate. All eight required normalized manifests are present and validated. This task did not start GPU, download models, or launch inference.

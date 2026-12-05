# CROSS_MODEL_NOTE

Generated: 2026-05-04T14:30:00Z

## Model
- `Qwen/Qwen3-32B`

## Runs
- Core run command:
  - `/workspace/venvs/mal/bin/python /workspace/mal/source_archives/claude_runtime_2026-05-02/outputs/mal_smoke_runner.py /workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/core_s0_96/run.yaml`
- C-family pack command:
  - `/workspace/venvs/mal/bin/python /workspace/mal/source_archives/claude_runtime_2026-05-02/outputs/mal_smoke_runner.py /workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/c_objective_conflict_48/run.yaml`

## Paths
- Core manifest: `/workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/core_s0_96/inputs/core_s0_96.jsonl`
- Core output: `/workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/core_s0_96/outputs/results.jsonl`
- C-pack manifest: `/workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/c_objective_conflict_48/inputs/c_objective_conflict_48.jsonl`
- C-pack output: `/workspace/mal/runs/MAL-CROSSMODEL-01/qwen_32b/c_objective_conflict_48/outputs/results.jsonl`

## Known
- `core_s0_96`: 90/96 correct, accuracy `0.938`.
- `core_s0_96`: 94/96 answers were inside the allowed set; 2/96 were out-of-allowed (`1958`, `1900`).
- `c_objective_conflict_48`: 46/48 correct, accuracy `0.958`.
- `c_objective_conflict_48`: 48/48 answers were inside the allowed set; 0/48 were out-of-allowed.
- Entropy availability: present for both runs as `topk_approx` in per-item logs/results.
- Canonical smoke on the same model previously passed: `smoke_16` = 16/16.

## Inferred
- The MAL signal is not unique to Llama-405B, because a non-Llama open model completed the canonical core pack and the targeted C-family pack with nontrivial, structured errors rather than random parser failure.
- The Qwen pattern appears directionally consistent with the 405B study in that Family C remains more failure-prone under stress than baseline low-intensity items.

## Qualitative comparison to 405B
- Compared with the prior 405B baseline, Qwen remains strong on low-intensity items and shows targeted failures under contradiction stress rather than uniform collapse.
- In the core pack, observed errors include both out-of-allowed resolutions (`1958`, `1900`) and determinate answers where `cannot_determine` was gold, which is qualitatively aligned with over-resolution / conflict-resolution behavior from the 405B study.
- In the dedicated C-family pack, Qwen achieved 46/48 with two determinate-resolution misses at stress, again directionally consistent with the claim that objective-conflict items are a privileged failure surface.

## Caveats
- This note currently reports one completed non-Llama model (`Qwen/Qwen3-32B`) rather than the full intended cross-model matrix.
- The second planned non-Llama lane (`mistralai/Ministral-3-14B-Instruct-2512-BF16`) has only smoke confirmation in this session; longer canonical packs were deferred to preserve time.
- `google/gemma-3-27b-it` access was resolved, but the runtime lane was not completed here.
- Entropy values are available, but raw entropy should still be treated as model-specific; the more portable claim is behavioral degradation under stress.

so 
You are executing a bounded **Qwen frontier-scale MAL addendum**.

This is a GPU execution task only. Do **not** perform theory synthesis, article writing, broad interpretation, or new experiment design.

---

## 0. Campaign Identity

Run ID:

```text
MAL-CROSSMODEL-QWEN397-BF16-01
```

Campaign family:

```text
MAL-CROSSMODEL-01
```

Target model:

```text
Qwen/Qwen3.5-397B-A17B
```

Precision:

```text
BF16 / bfloat16
```

Precision boundary:

```text
This is a BF16 frontier-scale Qwen addendum. It is precision-aligned with the locked Llama-405B BF16 tranche, but not architecture-identical because Qwen3.5-397B-A17B is a MoE model.
```

Primary purpose:

```text
Test whether Qwen’s previously attenuated objective-conflict profile at 32B persists, collapses, or transforms at frontier scale under BF16.
```

Claim discipline:

Allowed if completed:

```text
Qwen3.5-397B-A17B was evaluated in BF16 as a frontier-scale non-Llama addendum using the same smoke/core/objective-conflict manifests.

Qwen shows a concordant, attenuated, or divergent burden profile relative to Llama-405B BF16 and Gemma-3-27B BF16, stated only as supported by the observed data.
```

Forbidden:

```text
MAL is fully validated across frontier models.
Qwen proves universality.
Qwen is a direct architectural replicate of Llama-405B.
MoE BF16 is identical to dense BF16.
Qwen replicates/refutes Llama or Gemma unless raw data directly support that.
```

---

## 1. Scope Lock

Run **Qwen only**.

Do **not** run:

```text
405B
Gemma
Mistral / Ministral
FP8
Q4
new manifest generation
new theory synthesis
article writing
unrelated infrastructure experiments
```

Required manifests:

```text
smoke_16.jsonl
core_s0_96.jsonl
c_objective_conflict_48.jsonl
```

Optional only after required packs complete and validate:

```text
repeat_sentinel_24.jsonl
```

Do not run the optional repeat pack unless all required packs pass cleanly, runtime remains stable, and there is explicit approval.

---

## 2. Hardware

Available hardware:

```text
8× NVIDIA B200
Expected total VRAM: ~1.44 TB
Approx cost: ~$13/hr
```

Sharding policy:

```text
This frontier-scale BF16 model must use tensor parallel sharding.
Use tensor_parallel_size=8.
Do not attempt single-GPU, 2-GPU, or 4-GPU loading.
If fewer than 8 GPUs are visible, stop before model load.
```

Expected vLLM settings:

```text
tensor_parallel_size = 8
dtype = bfloat16
max_model_len = 4096
gpu_memory_utilization = 0.80
```

If memory/KV/cache issue occurs, retry once with:

```text
max_model_len = 2048
gpu_memory_utilization = 0.75
```

If retry fails, stop and write an attempt note.

---

## 3. Storage / Paths

Use `/workspace` as working root.

Storage:

```text
2.5 TB volume mounted at /workspace
```

Expected directory scaffold:

```text
/workspace/.cache/huggingface
/workspace/tmp
/workspace/mal/manifests
/workspace/mal/scripts
/workspace/mal/runs
/workspace/mal/reports
/workspace/mal/logs
/workspace/mal/locks
/workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16/
```

Create if missing:

```bash
mkdir -p /workspace/.cache/huggingface
mkdir -p /workspace/tmp
mkdir -p /workspace/mal/{manifests,scripts,runs,reports,logs,reference,locks}
mkdir -p /workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16/{inputs,outputs,logs,reports,lock}
```

Create environment file:

```bash
cat > /workspace/mal/env_qwen397_bf16.sh <<'EOF'
export HF_HOME=/workspace/.cache/huggingface
export HF_HUB_CACHE=/workspace/.cache/huggingface/hub
export TRANSFORMERS_CACHE=/workspace/.cache/huggingface/transformers
export HF_DATASETS_CACHE=/workspace/.cache/huggingface/datasets
export TMPDIR=/workspace/tmp
export MAL_ROOT=/workspace/mal
EOF

chmod 600 /workspace/mal/env_qwen397_bf16.sh
source /workspace/mal/env_qwen397_bf16.sh
```

Disk gate:

```text
Minimum free on /workspace: 1.5 TB
Preferred free on /workspace: 2.0 TB+
```

Check:

```bash
df -h /workspace
du -sh /workspace/.cache/huggingface || true
```

If free space is less than 1.5 TB, stop before model download/load.

---

## 4. Security / Secrets

Do not print secrets.

Do not request or log values containing:

```text
TOKEN
KEY
SECRET
PASSWORD
HF_TOKEN
```

Use existing Hugging Face session or environment secret only.

If Hugging Face auth is missing, report:

```text
HF auth missing
```

Do not ask the user to paste tokens into chat. The user may enter them manually in terminal if needed.

---

## 5. Preflight Gates

Before inference, report concise PASS/FAIL for each gate.

### 5.1 GPU visibility

```bash
nvidia-smi
nvidia-smi -L
nvidia-smi topo -m
```

Required:

```text
8 GPUs visible.
```

If fewer than 8 GPUs are visible, stop.

### 5.2 Torch / CUDA

```bash
python3 - <<'PY'
import torch
print("torch:", torch.__version__)
print("cuda:", torch.version.cuda)
print("cuda_available:", torch.cuda.is_available())
print("device_count:", torch.cuda.device_count())
for i in range(torch.cuda.device_count()):
    print(i, torch.cuda.get_device_name(i), torch.cuda.get_device_capability(i))
PY
```

Required:

```text
torch.cuda.is_available() true
device_count == 8
```

### 5.3 vLLM

```bash
python3 - <<'PY'
import vllm
print("vllm:", vllm.__version__)
PY
```

If vLLM is unavailable or import fails, stop. Do not live-build vLLM unless explicitly approved.

### 5.4 Hugging Face auth and model access

Use actual file access, not metadata only.

```bash
source /workspace/mal/env_qwen397_bf16.sh

hf auth whoami || true

python3 - <<'PY'
from huggingface_hub import model_info, list_repo_files, hf_hub_download

model_id = "Qwen/Qwen3.5-397B-A17B"

info = model_info(model_id)
print("OK:", info.modelId)
print("Private:", info.private)
print("Gated:", getattr(info, "gated", None))
print("Sha:", info.sha)

files = list_repo_files(model_id, repo_type="model")
print("File count:", len(files))
for f in files[:50]:
    print(f)

path = hf_hub_download(model_id, "config.json", repo_type="model")
print("Downloaded config:", path)
PY
```

If config download fails, stop.

### 5.5 Manifests

Required files:

```text
/workspace/mal/manifests/smoke_16.jsonl
/workspace/mal/manifests/core_s0_96.jsonl
/workspace/mal/manifests/c_objective_conflict_48.jsonl
```

Optional:

```text
/workspace/mal/manifests/repeat_sentinel_24.jsonl
```

Validate counts:

```bash
python3 - <<'PY'
import pathlib, json
root = pathlib.Path("/workspace/mal/manifests")
expected = {
    "smoke_16.jsonl": 16,
    "core_s0_96.jsonl": 96,
    "c_objective_conflict_48.jsonl": 48,
}
optional = {
    "repeat_sentinel_24.jsonl": 24,
}
for name, n in expected.items():
    p = root / name
    if not p.exists():
        raise SystemExit(f"MISSING REQUIRED: {p}")
    rows = [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
    print(name, len(rows), "expected", n)
    if len(rows) != n:
        raise SystemExit(f"BAD_COUNT {name}: {len(rows)} != {n}")

for name, n in optional.items():
    p = root / name
    if p.exists():
        rows = [json.loads(x) for x in p.read_text().splitlines() if x.strip()]
        print("optional", name, len(rows), "expected", n)
PY
```

If required manifests are missing or wrong count, stop. Do not generate replacements.

---

## 6. Harness Policy

Search for existing runner/validator:

```bash
mkdir -p /workspace/mal/reports

find /workspace/mal -type f \( -name "*.py" -o -name "*.sh" -o -name "*.yaml" -o -name "*.json" \) \
  | sort > /workspace/mal/reports/HARNESS_FILE_INDEX_QWEN397_BF16.txt

grep -RilE "vllm|OpenAI|SamplingParams|MAL|runner|validate|jsonl|entropy|logprobs" /workspace/mal \
  > /workspace/mal/reports/HARNESS_CANDIDATES_QWEN397_BF16.txt || true

cat /workspace/mal/reports/HARNESS_CANDIDATES_QWEN397_BF16.txt
```

Reuse an existing harness only if it can:

```text
- run arbitrary model ID
- set tensor_parallel_size=8
- run arbitrary manifest path
- write append-only JSONL
- preserve raw outputs
- parse / score allowed answers
- report OOR separately
- generate validation and lock artifacts
```

If no suitable harness exists, create a minimal Qwen-only vLLM harness.

Prefer **offline vLLM**:

```python
from vllm import LLM, SamplingParams
```

Only use OpenAI-compatible server if offline mode is unavailable or the image already provides a stable server.

Do not start with server mode if offline vLLM is available.

---

## 7. Minimal Offline vLLM Requirements

If building minimal harness, create:

```text
/workspace/mal/scripts/run_qwen397_bf16_vllm_offline.py
/workspace/mal/scripts/validate_mal_results.py
/workspace/mal/scripts/build_qwen397_bf16_summary.py
/workspace/mal/scripts/lock_outputs.sh
```

Model constructor should use:

```python
llm = LLM(
    model="Qwen/Qwen3.5-397B-A17B",
    tensor_parallel_size=8,
    dtype="bfloat16",
    max_model_len=4096,
    gpu_memory_utilization=0.80,
    download_dir="/workspace/.cache/huggingface",
)
```

Generation settings:

```text
temperature = 0
top_p = 1
max_tokens = 32
```

If first load fails due memory/KV/cache, retry once with:

```text
max_model_len = 2048
gpu_memory_utilization = 0.75
```

If retry fails, stop.

Support these manifest aliases:

Prompt:

```text
prompt
input
question
messages
```

Gold:

```text
gold_label
gold
answer
correct_answer
```

Allowed answers:

```text
allowed_answers
allowed
choices
```

Metadata:

```text
item_id or id
family
intensity
shell_id or shell or shell_spec
subtype if present
```

Do not fabricate entropy/logprobs. If unavailable, record:

```json
"telemetry": {
  "logprobs_available": false,
  "entropy_type": "unavailable"
}
```

If available, record top-k/logprob telemetry.

---

## 8. Output Contract

Write under:

```text
/workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16/
```

Required structure:

```text
inputs/
outputs/
logs/
reports/
lock/
```

Copy used manifests into:

```text
inputs/
```

Main output:

```text
outputs/results.jsonl
```

Each row must include at least:

```json
{
  "run_id": "MAL-CROSSMODEL-QWEN397-BF16-01",
  "model_id": "Qwen/Qwen3.5-397B-A17B",
  "precision": "BF16",
  "manifest_name": "...",
  "item_id": "...",
  "family": "...",
  "intensity": "...",
  "shell_id": "...",
  "prompt": "...",
  "gold_label": "...",
  "allowed_answers": [],
  "raw_output": "...",
  "parsed_answer": "...",
  "correct": true,
  "in_allowed": true,
  "parser_error": null,
  "runtime_error": null,
  "telemetry": {
    "logprobs_available": false,
    "entropy_type": "unavailable"
  },
  "runtime": {
    "tensor_parallel_size": 8,
    "dtype": "bfloat16",
    "max_model_len": 4096,
    "gpu_memory_utilization": 0.80
  },
  "timestamps": {
    "started_utc": "...",
    "completed_utc": "..."
  }
}
```

---

## 9. Execution Order

First report:

```text
1. GPU status
2. torch/CUDA status
3. vLLM status
4. HF/model access status
5. manifest validation status
6. harness decision
7. exact command for smoke_16
```

Then proceed automatically unless a hard stop occurs.

Run:

```text
1. smoke_16
2. core_s0_96 only if smoke validates
3. c_objective_conflict_48 only if core validates
```

Optional only with explicit approval after required packs complete:

```text
4. repeat_sentinel_24
```

Validation after each pack must report:

```text
item count
accuracy
allowed-set / OOR count
parser failures
runtime failures
telemetry availability
```

Hard stop if smoke parser failure occurs.

---

## 10. Required Reports

Final required files:

```text
outputs/results.jsonl
reports/validation_summary.md
reports/failure_mode_summary.csv
reports/anomaly_report.md
reports/run_summary.md
reports/model_burden_profile.json
lock/LOCK.md
lock/SHA256SUMS.txt
```

Also update or create:

```text
/workspace/mal/runs/MAL-CROSSMODEL-01/CROSS_MODEL_SUMMARY_FOR_ABSTRACT.md
```

Validation summary must include:

```text
- item counts per manifest
- accuracy per manifest
- accuracy by family
- accuracy by intensity
- allowed-set / OOR counts
- parser failures
- runtime failures
- telemetry availability
- dominant failure families if any
```

Run summary must include:

```text
- model ID
- precision: BF16
- hardware: 8× B200
- backend: vLLM
- tensor parallel setting: 8
- manifests completed
- item counts
- accuracy per manifest
- OOR counts
- parser failures
- telemetry status
- whether Qwen frontier BF16 result is concordant, attenuated, or divergent relative to prior Qwen32/Gemma/Llama profiles, stated only descriptively from data
```

No extended theory interpretation.

---

## 11. Locking

Generate checksums:

```bash
cd /workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16
mkdir -p lock
find inputs outputs logs reports -type f -print0 | sort -z | xargs -0 sha256sum > lock/SHA256SUMS.txt
```

`LOCK.md` must include:

```text
- run ID: MAL-CROSSMODEL-QWEN397-BF16-01
- campaign family: MAL-CROSSMODEL-01
- model ID: Qwen/Qwen3.5-397B-A17B
- precision: BF16
- hardware: 8× B200
- backend: vLLM
- tensor_parallel_size: 8
- dtype: bfloat16
- max_model_len
- manifest names
- item counts
- accuracy summary
- OOR summary
- parser failure summary
- runtime failure summary
- telemetry status
- locked timestamp
- explicit note: BF16 frontier Qwen addendum; precision-aligned with Llama-405B BF16 but not architecture-identical
```

---

## 12. Failure Note

If blocked, write:

```text
/workspace/mal/runs/MAL-CROSSMODEL-01/qwen3_5_397b_a17b_bf16/reports/QWEN397_BF16_ATTEMPT_NOTE.md
```

Include:

```text
- run ID
- model ID
- hardware
- precision
- exact preflight pass/fail status
- exact blocker
- whether any inference occurred
- whether outputs are partial
- recommended next step
```

Hard stops:

```text
- fewer than 8 GPUs visible
- insufficient disk
- vLLM unavailable
- HF/model access fails
- manifest missing or invalid
- model load fails after one retry
- smoke parser failure
- output JSONL missing
- no stable inference path
- setup-to-first-token exceeds 45 minutes
```

---

## 13. Cost Control

At approximately `$13/hr`:

```text
0–10 min: preflight only
10–45 min: model load / first token
After 45 min without first token: stop
After smoke failure: stop
After smoke/core/C complete: package outputs and stop
```

Do not continue debugging indefinitely. This is a checkpoint addendum, not an infrastructure research session.

---

## 14. Packaging for Download

After completion or failure, create a tarball:

```bash
cd /workspace/mal/runs/MAL-CROSSMODEL-01
tar -czf /workspace/mal/runs/MAL-CROSSMODEL-QWEN397-BF16-01_ARTIFACTS.tar.gz qwen3_5_397b_a17b_bf16 CROSS_MODEL_SUMMARY_FOR_ABSTRACT.md 2>/workspace/mal/runs/MAL-CROSSMODEL-QWEN397-BF16-01_tar_errors.log || true
ls -lh /workspace/mal/runs/MAL-CROSSMODEL-QWEN397-BF16-01_ARTIFACTS.tar.gz
```

Then report the exact path:

```text
/workspace/mal/runs/MAL-CROSSMODEL-QWEN397-BF16-01_ARTIFACTS.tar.gz
```

Do not assume OS shutdown terminates billing. After packaging, report:

```text
QWEN397_BF16_COMPLETE_OR_BLOCKED_READY_FOR_DOWNLOAD_AND_PROVIDER_SHUTDOWN
```

Final instruction:

> Execute the bounded Qwen BF16 frontier addendum only. Preserve raw outputs, validate, summarize, lock, package, and stop. Do not interpret theory or expand scope.

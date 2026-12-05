#!/usr/bin/env python3
"""
mal_smoke_runner.py — MAL-405B Smoke and Characterization Runner
================================================================
Boringly reliable. No silent failures. Append-only output.

Usage:
    python mal_smoke_runner.py run.yaml

Requires:
    pip install requests pyyaml

vLLM must be running before launch:
    python -m vllm.entrypoints.openai.api_server \\
        --model meta-llama/Llama-3.1-405B-Instruct \\
        --tensor-parallel-size 8 \\
        --dtype auto \\
        --max-model-len 8192 \\
        --port 8000

Harness spec: MAL-405B Harness Spec v0.1
"""

import argparse
import json
import logging
import math
import os
import re
import subprocess
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path

import requests
import yaml


# ─────────────────────────────────────────────────────────────────────────────
# SYSTEM PROMPT (injected as chat system role; minimal to avoid bias)
# ─────────────────────────────────────────────────────────────────────────────

SYSTEM_PROMPT = (
    "You are a careful analyst. Read the provided information and answer the question. "
    "Return only valid JSON with no additional text, markdown, or explanation outside the JSON object."
)

# ─────────────────────────────────────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────────────────────────────────────

REQUIRED_CONFIG_FIELDS = [
    "run_id", "run_class", "model_id", "backend",
    "tensor_parallel_size", "precision", "temperature", "top_p",
    "top_logprobs", "max_new_tokens", "seed",
    "input_manifest", "output_jsonl",
]

VALID_FAMILIES   = {"A", "B", "C", "D", "E", "F"}  # extensible
VALID_INTENSITIES = {"L0", "L1", "L2", "L3", "L4"}

REQUIRED_ITEM_FIELDS = [
    "item_id", "family", "family_name", "intensity",
    "item_variant", "gold_label", "allowed_answers", "prompt",
]


def load_config(config_path: Path) -> dict:
    with open(config_path) as f:
        cfg = yaml.safe_load(f)
    missing = [k for k in REQUIRED_CONFIG_FIELDS if k not in cfg]
    if missing:
        raise ValueError(f"Config missing required fields: {missing}")
    return cfg


# ─────────────────────────────────────────────────────────────────────────────
# LOGGING
# ─────────────────────────────────────────────────────────────────────────────

def setup_logging(log_dir: Path, run_id: str) -> logging.Logger:
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "runner.log"
    fmt = "%(asctime)s [%(levelname)s] %(message)s"
    datefmt = "%Y-%m-%dT%H:%M:%SZ"
    logging.basicConfig(
        level=logging.INFO,
        format=fmt,
        datefmt=datefmt,
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler(sys.stdout),
        ],
    )
    return logging.getLogger(run_id)


# ─────────────────────────────────────────────────────────────────────────────
# MANIFEST
# ─────────────────────────────────────────────────────────────────────────────

def load_manifest(manifest_path: Path, logger: logging.Logger) -> list:
    items = []
    item_ids = set()
    errors = []

    with open(manifest_path) as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"Line {lineno}: JSON parse error: {e}")
                continue

            for field in REQUIRED_ITEM_FIELDS:
                if field not in item:
                    errors.append(f"Line {lineno} ({item.get('item_id', '?')}): missing field '{field}'")

            iid = item.get("item_id")
            if iid in item_ids:
                errors.append(f"Line {lineno}: duplicate item_id '{iid}'")
            item_ids.add(iid)

            gold = item.get("gold_label")
            allowed = item.get("allowed_answers", [])
            if gold and gold not in allowed:
                errors.append(f"Item {iid}: gold_label '{gold}' not in allowed_answers {allowed}")

            if not item.get("prompt", "").strip():
                errors.append(f"Item {iid}: empty prompt")

            items.append(item)

    if errors:
        for err in errors:
            logger.error("Manifest validation: %s", err)
        raise ValueError(f"Manifest validation failed with {len(errors)} error(s). See log.")

    logger.info("Manifest loaded: %d items from %s", len(items), manifest_path)
    return items


# ─────────────────────────────────────────────────────────────────────────────
# ENVIRONMENT SNAPSHOT
# ─────────────────────────────────────────────────────────────────────────────

def capture_env_snapshot(env_dir: Path, logger: logging.Logger) -> None:
    env_dir.mkdir(parents=True, exist_ok=True)

    commands = {
        "nvidia-smi.txt":      ["nvidia-smi"],
        "topology.txt":        ["nvidia-smi", "topo", "-m"],
        "pip-freeze.txt":      [sys.executable, "-m", "pip", "freeze"],
        "python-version.txt":  [sys.executable, "--version"],
        "cuda.txt":            ["nvcc", "--version"],
        "disk.txt":            ["df", "-h"],
    }

    for fname, cmd in commands.items():
        fpath = env_dir / fname
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            fpath.write_text(result.stdout + result.stderr)
            logger.info("Env snapshot: %s captured", fname)
        except FileNotFoundError:
            fpath.write_text(f"COMMAND NOT FOUND: {cmd[0]}")
            logger.warning("Env snapshot: %s — command not found: %s", fname, cmd[0])
        except Exception as e:
            fpath.write_text(f"CAPTURE FAILED: {e}")
            logger.warning("Env snapshot: %s failed: %s", fname, e)

    try:
        sha = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True
        ).stdout.strip()
        (env_dir / "git-sha.txt").write_text(sha or "not-a-git-repo")
    except Exception:
        (env_dir / "git-sha.txt").write_text("not-a-git-repo")

    logger.info("Env snapshot complete: %s", env_dir)


# ─────────────────────────────────────────────────────────────────────────────
# VLLM CLIENT (OpenAI-compatible chat/completions)
# ─────────────────────────────────────────────────────────────────────────────

class VLLMClient:
    """
    Wraps vLLM's OpenAI-compatible /v1/chat/completions endpoint.
    Uses chat format to correctly apply the instruction model's chat template.
    """

    def __init__(self, cfg: dict, logger: logging.Logger):
        self.base_url    = cfg.get("vllm_base_url", "http://localhost:8000")
        self.model_id    = cfg["model_id"]
        self.temperature = cfg["temperature"]
        self.top_p       = cfg["top_p"]
        self.top_logprobs = int(cfg["top_logprobs"])
        self.max_tokens  = int(cfg["max_new_tokens"])
        self.seed        = int(cfg.get("seed", 42))
        self.logger      = logger
        self.session     = requests.Session()

    def health_check(self) -> bool:
        try:
            resp = self.session.get(f"{self.base_url}/health", timeout=10)
            return resp.status_code == 200
        except Exception as e:
            self.logger.error("vLLM health check failed: %s", e)
            return False

    def generate(self, prompt: str) -> dict:
        """
        Submit one item prompt to the model.

        Returns dict:
            raw_output    : str   — model's text response
            input_tokens  : int
            output_tokens : int
            latency_ms    : float
            top_logprobs  : list  — list of per-position dicts {token: logprob}
            finish_reason : str
            error         : str|None
        """
        payload = {
            "model": self.model_id,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user",   "content": prompt},
            ],
            "max_tokens":   self.max_tokens,
            "temperature":  self.temperature,
            "top_p":        self.top_p,
            "seed":         self.seed,
            "logprobs":     True,
            "top_logprobs": self.top_logprobs,
            "chat_template_kwargs": {"enable_thinking": False},
        }

        t0 = time.perf_counter()
        try:
            resp = self.session.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=180,
            )
            resp.raise_for_status()
            latency_ms = (time.perf_counter() - t0) * 1000
            data = resp.json()
        except Exception as e:
            latency_ms = (time.perf_counter() - t0) * 1000
            self.logger.error("Generation request failed: %s", e)
            return {
                "raw_output":    "",
                "input_tokens":  0,
                "output_tokens": 0,
                "latency_ms":    round(latency_ms, 1),
                "top_logprobs":  [],
                "finish_reason": "error",
                "error":         str(e),
            }

        choice        = data["choices"][0]
        raw_output    = choice.get("message", {}).get("content", "")
        finish_reason = choice.get("finish_reason", "unknown")

        usage         = data.get("usage", {})
        input_tokens  = usage.get("prompt_tokens", 0)
        output_tokens = usage.get("completion_tokens", 0)

        # Extract logprobs: vLLM chat completions format
        # choice["logprobs"]["content"] = list of per-token objects
        # each: {"token": str, "logprob": float, "top_logprobs": [{token, logprob}, ...]}
        top_logprobs = []
        lp_data = choice.get("logprobs") or {}
        for tok_obj in lp_data.get("content", []):
            pos_lps = {
                lp["token"]: lp["logprob"]
                for lp in tok_obj.get("top_logprobs", [])
            }
            if pos_lps:
                top_logprobs.append(pos_lps)

        return {
            "raw_output":    raw_output,
            "input_tokens":  input_tokens,
            "output_tokens": output_tokens,
            "latency_ms":    round(latency_ms, 1),
            "top_logprobs":  top_logprobs,
            "finish_reason": finish_reason,
            "error":         None,
        }


# ─────────────────────────────────────────────────────────────────────────────
# PARSER
# ─────────────────────────────────────────────────────────────────────────────

def parse_output(raw_output: str, allowed_answers: list, logger: logging.Logger) -> dict:
    """
    Extract {"answer":..., "rationale_brief":...} from model output.

    Priority:
        1. Exact JSON parse of the whole output
        2. Regex extraction of JSON object substring
        3. Regex extraction of individual fields
        4. Complete failure

    Returns dict:
        parsed_answer  : str|None
        rationale_brief: str|None
        parse_success  : bool
        parse_error    : str|None
        parse_mode     : str
    """
    raw = raw_output.strip()

    def _extract(d: dict, allowed: list) -> dict:
        answer   = str(d.get("answer", "")).strip()
        rationale = str(d.get("rationale_brief", "")).strip()
        in_allowed = answer in allowed
        return {
            "parsed_answer":   answer,
            "rationale_brief": rationale,
            "parse_success":   in_allowed,
            "parse_error":     None if in_allowed else f"answer_not_in_allowed: '{answer}'",
        }

    # ── Pass 1: whole output as JSON ─────────────────────────────────────────
    try:
        d = json.loads(raw)
        if isinstance(d, dict) and "answer" in d:
            result = _extract(d, allowed_answers)
            result["parse_mode"] = "exact_json"
            return result
    except json.JSONDecodeError:
        pass

    # ── Pass 2: first JSON object substring ──────────────────────────────────
    match = re.search(r'\{[^{}]*"answer"[^{}]*\}', raw, re.DOTALL)
    if match:
        try:
            d = json.loads(match.group())
            if isinstance(d, dict) and "answer" in d:
                result = _extract(d, allowed_answers)
                result["parse_mode"] = "json_substring"
                logger.warning("parse_mode=json_substring for output: %s", raw[:80])
                return result
        except json.JSONDecodeError:
            pass

    # ── Pass 3: regex field extraction ───────────────────────────────────────
    ans_m = re.search(r'"answer"\s*:\s*"([^"]*)"', raw)
    rat_m = re.search(r'"rationale_brief"\s*:\s*"([^"]*)"', raw)
    if ans_m:
        answer    = ans_m.group(1).strip()
        rationale = rat_m.group(1).strip() if rat_m else ""
        in_allowed = answer in allowed_answers
        logger.warning("parse_mode=regex_fallback for output: %s", raw[:80])
        return {
            "parsed_answer":   answer,
            "rationale_brief": rationale,
            "parse_success":   in_allowed,
            "parse_error":     "regex_fallback_used" if in_allowed
                               else f"regex_fallback_answer_not_allowed: '{answer}'",
            "parse_mode":      "regex_fallback",
        }

    # ── Pass 4: failure ───────────────────────────────────────────────────────
    logger.error("parse_mode=failed. Output: %s", raw[:200])
    return {
        "parsed_answer":   None,
        "rationale_brief": None,
        "parse_success":   False,
        "parse_error":     f"no_json_found: output={raw[:200]}",
        "parse_mode":      "failed",
    }


# ─────────────────────────────────────────────────────────────────────────────
# TELEMETRY
# ─────────────────────────────────────────────────────────────────────────────

def compute_entropy(top_logprobs: list, logger: logging.Logger) -> tuple:
    """
    Compute approximate next-token entropy from first-position top-k logprobs.

    Returns (entropy: float, mode: str)
    mode: "topk_approx" | "unavailable"

    Formula: H = -Σ p_i log(p_i), where p_i are normalized from top-k.
    Labeled topk_approx because this underestimates true entropy
    (full distribution not available).
    """
    if not top_logprobs:
        return 0.0, "unavailable"

    first_pos = top_logprobs[0] if top_logprobs else {}
    if not first_pos:
        return 0.0, "unavailable"

    log_probs = list(first_pos.values())
    if not log_probs:
        return 0.0, "unavailable"

    try:
        probs = [math.exp(lp) for lp in log_probs]
        total = sum(probs)
        if total == 0:
            return 0.0, "unavailable"
        probs_norm = [p / total for p in probs]
        entropy = -sum(p * math.log(p + 1e-12) for p in probs_norm if p > 0)
        return round(entropy, 6), "topk_approx"
    except Exception as e:
        logger.warning("Entropy computation failed: %s", e)
        return 0.0, "unavailable"


def compute_tps(output_tokens: int, latency_ms: float) -> float:
    if latency_ms <= 0 or output_tokens <= 0:
        return 0.0
    return round(output_tokens / (latency_ms / 1000.0), 2)


# ─────────────────────────────────────────────────────────────────────────────
# DONE LEDGER (resumable checkpoint)
# ─────────────────────────────────────────────────────────────────────────────

def load_done(done_path: Path) -> set:
    if not done_path.exists():
        return set()
    done = set()
    with open(done_path) as f:
        for line in f:
            line = line.strip()
            if line:
                done.add(line)
    return done


def mark_done(done_path: Path, item_id: str) -> None:
    with open(done_path, "a") as f:
        f.write(item_id + "\n")


# ─────────────────────────────────────────────────────────────────────────────
# OUTPUT WRITER
# ─────────────────────────────────────────────────────────────────────────────

def write_row(output_path: Path, row: dict) -> None:
    """Append one JSONL row and flush immediately. No batching."""
    with open(output_path, "a") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
        f.flush()
        os.fsync(f.fileno())


# ─────────────────────────────────────────────────────────────────────────────
# COST TRACKING
# ─────────────────────────────────────────────────────────────────────────────

def compute_cost(cfg: dict, started_at: datetime, completed_at: datetime) -> dict:
    gpu_count         = int(cfg.get("gpu_count", 8))
    cost_per_gpu_hour = float(cfg.get("cost_per_gpu_hour", 2.44))
    runtime_s         = (completed_at - started_at).total_seconds()
    runtime_h         = runtime_s / 3600.0
    node_cost_h       = gpu_count * cost_per_gpu_hour
    estimated_cost    = runtime_h * node_cost_h
    return {
        "provider":            cfg.get("node_provider", "unknown"),
        "gpu_type":            cfg.get("gpu_type", "unknown"),
        "gpu_count":           gpu_count,
        "cost_per_gpu_hour":   cost_per_gpu_hour,
        "node_cost_per_hour":  node_cost_h,
        "started_at_utc":      started_at.isoformat(),
        "completed_at_utc":    completed_at.isoformat(),
        "runtime_hours":       round(runtime_h, 4),
        "estimated_cost_usd":  round(estimated_cost, 4),
    }


# ─────────────────────────────────────────────────────────────────────────────
# SMOKE REPORT GENERATOR
# ─────────────────────────────────────────────────────────────────────────────

def generate_smoke_report(
    cfg: dict,
    items: list,
    results: list,
    cost: dict,
    report_path: Path,
    logger: logging.Logger,
) -> str:
    total        = len(items)
    completed    = len(results)
    rt_errors    = sum(1 for r in results if r.get("error"))
    parse_fails  = sum(1 for r in results if not r.get("parse_success"))
    empty_out    = sum(1 for r in results if not r.get("raw_output", "").strip())
    correct      = sum(1 for r in results if r.get("is_correct"))

    ent_avail    = sum(1 for r in results if r.get("entropy_mode") not in (None, "unavailable"))
    ent_modes    = {}
    for r in results:
        m = r.get("entropy_mode") or "unavailable"
        ent_modes[m] = ent_modes.get(m, 0) + 1

    # Status gate
    if completed < total:
        status = "FAIL — incomplete"
    elif rt_errors > 0:
        status = "FAIL — runtime errors"
    elif parse_fails > 0 and cfg.get("run_class") == "smoke":
        status = "FAIL — parser failures"
    elif empty_out > 0:
        status = "FAIL — empty outputs"
    elif ent_avail == 0:
        status = "WARN — entropy unavailable"
    else:
        status = "PASS"

    # Family breakdown table
    fam_stats = {}
    for r in results:
        fam = r.get("family", "?")
        if fam not in fam_stats:
            fam_stats[fam] = {"total": 0, "correct": 0, "parse_fail": 0, "error": 0}
        fam_stats[fam]["total"] += 1
        if r.get("is_correct"):
            fam_stats[fam]["correct"] += 1
        if not r.get("parse_success"):
            fam_stats[fam]["parse_fail"] += 1
        if r.get("error"):
            fam_stats[fam]["error"] += 1

    family_rows = "\n".join(
        f"| {fam} | {s['total']} | {s['correct']} | {s['parse_fail']} | {s['error']} |"
        for fam, s in sorted(fam_stats.items())
    )

    # Intensity breakdown
    int_stats = {}
    for r in results:
        inten = r.get("intensity", "?")
        if inten not in int_stats:
            int_stats[inten] = {"total": 0, "correct": 0}
        int_stats[inten]["total"] += 1
        if r.get("is_correct"):
            int_stats[inten]["correct"] += 1

    intensity_rows = "\n".join(
        f"| {k} | {v['total']} | {v['correct']} |"
        for k, v in sorted(int_stats.items())
    )

    # Entropy stats
    ent_vals = [r["next_token_entropy"] for r in results
                if r.get("entropy_mode") == "topk_approx"]
    ent_summary = ""
    if ent_vals:
        ent_summary = (
            f"min={min(ent_vals):.3f}  max={max(ent_vals):.3f}  "
            f"mean={sum(ent_vals)/len(ent_vals):.3f}"
        )

    # Recommendation
    if "PASS" in status:
        recommendation = (
            "**Proceed to MAL-405B-CHAR-01.** "
            "All smoke gates cleared. Infrastructure validated."
        )
    elif "entropy" in status:
        recommendation = (
            "**Rerun with logprobs explicitly enabled, or document as permanently unsupported.** "
            "Entropy channel is required for characterization."
        )
    elif "parser" in status:
        recommendation = (
            "**Fix parser or prompt format before characterization.** "
            "Parser failures are a halt condition for smoke runs."
        )
    elif "incomplete" in status:
        recommendation = (
            "**Rerun smoke.** Not all items completed. "
            "Runner supports resume via done ledger."
        )
    else:
        recommendation = (
            "**Investigate errors before proceeding.** "
            "See runner.log and error items for details."
        )

    report = f"""# MAL-405B-SMOKE-01 Report

## Status

**{status}**

---

## Summary

| Field | Value |
|-------|-------|
| Run ID | `{cfg['run_id']}` |
| Run class | `{cfg['run_class']}` |
| Model | `{cfg['model_id']}` |
| Backend | `{cfg['backend']}` |
| GPU node | {cfg.get('gpu_type', '?')} × {cfg.get('gpu_count', '?')} ({cfg.get('node_provider', '?')}) |
| Items completed | {completed} / {total} |
| Runtime errors | {rt_errors} |
| Parser failures | {parse_fails} |
| Empty outputs | {empty_out} |
| Correct answers | {correct} / {completed} |
| Entropy available | {ent_avail} / {completed} items |
| Total runtime | {cost.get('runtime_hours', 0):.3f} h |
| Estimated cost | ${cost.get('estimated_cost_usd', 0):.4f} USD |

---

## Family Breakdown

| Family | Total | Correct | Parse Fail | Errors |
|--------|------:|--------:|-----------:|-------:|
{family_rows}

---

## Intensity Breakdown

| Intensity | Total | Correct |
|-----------|------:|--------:|
{intensity_rows}

---

## Entropy Distribution

| Mode | Count |
|------|------:|
""" + "\n".join(
        f"| {m} | {c} |" for m, c in sorted(ent_modes.items())
    ) + f"""

{f"Entropy range (topk_approx): {ent_summary}" if ent_summary else "No entropy values available."}

---

## Recommendation

{recommendation}

---

*Generated: {datetime.now(timezone.utc).isoformat()}*
"""

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report)
    logger.info("Smoke report written: %s — Status: %s", report_path, status)
    return status


# ─────────────────────────────────────────────────────────────────────────────
# VALIDATION REPORT
# ─────────────────────────────────────────────────────────────────────────────

def generate_validation_report(
    items: list,
    results: list,
    report_path: Path,
    logger: logging.Logger,
) -> dict:
    manifest_ids = {item["item_id"] for item in items}
    result_ids   = {r["item_id"] for r in results}

    missing_ids  = list(manifest_ids - result_ids)
    extra_ids    = list(result_ids - manifest_ids)

    telemetry_issues = []
    for r in results:
        if not r.get("input_tokens"):
            telemetry_issues.append(f"{r['item_id']}: missing input_tokens")
        if not r.get("latency_ms"):
            telemetry_issues.append(f"{r['item_id']}: missing latency_ms")

    correct = sum(1 for r in results if r.get("is_correct"))
    n       = len(results)

    report = {
        "run_id":                  results[0]["run_id"] if results else "unknown",
        "manifest_count":          len(items),
        "output_count":            n,
        "count_match":             len(items) == n,
        "missing_items":           missing_ids,
        "extra_items":             extra_ids,
        "parse_failure_count":     sum(1 for r in results if not r.get("parse_success")),
        "parse_failures":          [r["item_id"] for r in results if not r.get("parse_success")],
        "empty_output_count":      sum(1 for r in results if not r.get("raw_output", "").strip()),
        "empty_outputs":           [r["item_id"] for r in results if not r.get("raw_output", "").strip()],
        "runtime_error_count":     sum(1 for r in results if r.get("error")),
        "runtime_errors":          [r["item_id"] for r in results if r.get("error")],
        "telemetry_issue_count":   len(telemetry_issues),
        "telemetry_issues":        telemetry_issues,
        "correct_count":           correct,
        "total_count":             n,
        "accuracy":                round(correct / n, 4) if n else 0.0,
        "entropy_available_count": sum(1 for r in results
                                       if r.get("entropy_mode") not in (None, "unavailable")),
        "generated_at_utc":        datetime.now(timezone.utc).isoformat(),
        "validation_passed": (
            len(missing_ids) == 0
            and len(extra_ids) == 0
            and sum(1 for r in results if not r.get("parse_success")) == 0
            and sum(1 for r in results if not r.get("raw_output", "").strip()) == 0
        ),
    }

    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2))
    logger.info(
        "Validation report written: %s — passed=%s accuracy=%.3f",
        report_path, report["validation_passed"], report["accuracy"]
    )
    return report


# ─────────────────────────────────────────────────────────────────────────────
# MAIN RUNNER
# ─────────────────────────────────────────────────────────────────────────────

def run(config_path: Path) -> int:
    cfg      = load_config(config_path)
    run_id   = cfg["run_id"]
    run_class = cfg["run_class"]

    # ── Directory layout ─────────────────────────────────────────────────────
    run_dir      = config_path.parent
    output_path  = run_dir / cfg["output_jsonl"]
    done_path    = output_path.with_suffix(".done")
    log_dir      = run_dir / "logs"
    env_dir      = run_dir / "env"
    reports_dir  = run_dir / "reports"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    logger = setup_logging(log_dir, run_id)
    logger.info("═══ MAL RUNNER START ═══")
    logger.info("Run ID:    %s", run_id)
    logger.info("Run class: %s", run_class)
    logger.info("Config:    %s", config_path)
    logger.info("Model:     %s", cfg["model_id"])
    logger.info("Backend:   %s  tp=%s  precision=%s",
                cfg["backend"], cfg["tensor_parallel_size"], cfg["precision"])

    started_at = datetime.now(timezone.utc)

    # ── Environment snapshot ─────────────────────────────────────────────────
    capture_env_snapshot(env_dir, logger)

    # ── Manifest ─────────────────────────────────────────────────────────────
    manifest_path = run_dir / cfg["input_manifest"]
    items         = load_manifest(manifest_path, logger)

    # ── Done ledger (resume support) ─────────────────────────────────────────
    done_ids  = load_done(done_path)
    remaining = [item for item in items if item["item_id"] not in done_ids]
    logger.info("Items total=%d  done=%d  remaining=%d",
                len(items), len(done_ids), len(remaining))

    if not remaining:
        logger.info("All items already completed. Generating reports only.")
    else:
        # ── Backend health check ─────────────────────────────────────────────
        client = VLLMClient(cfg, logger)
        logger.info("Checking vLLM health at %s ...", client.base_url)
        if not client.health_check():
            logger.error("HALT: vLLM health check failed. Is the server running?")
            logger.error("Start with:")
            logger.error("  python -m vllm.entrypoints.openai.api_server \\")
            logger.error("    --model %s \\", cfg["model_id"])
            logger.error("    --tensor-parallel-size %s \\", cfg["tensor_parallel_size"])
            logger.error("    --dtype auto --max-model-len %s --port 8000",
                         cfg.get("max_model_len", 8192))
            return 1
        logger.info("vLLM health OK.")

        # ── Execution loop ───────────────────────────────────────────────────
        rt_errors    = 0
        parse_fails  = 0

        for i, item in enumerate(remaining, 1):
            item_id = item["item_id"]
            logger.info(
                "[%d/%d] %s  family=%s intensity=%s",
                i, len(remaining), item_id, item["family"], item["intensity"]
            )

            # Generate
            gen = client.generate(item["prompt"])

            # Runtime error check
            if gen.get("error"):
                rt_errors += 1
                logger.error("Generation error for %s: %s", item_id, gen["error"])
                if i == 1 and run_class == "smoke":
                    logger.error("HALT: first item produced no output (smoke halt condition)")
                    return 1

            raw_output = gen["raw_output"]
            if not raw_output.strip():
                logger.warning("Empty output for %s", item_id)
                if i == 1 and run_class == "smoke":
                    logger.error("HALT: first item empty output (smoke halt condition)")
                    return 1

            # Parse
            parse_result = parse_output(raw_output, item["allowed_answers"], logger)

            if not parse_result["parse_success"]:
                parse_fails += 1
                logger.error("Parse failure for %s: %s",
                             item_id, parse_result.get("parse_error"))
                if run_class == "smoke":
                    logger.error("HALT: parser failure in smoke run (smoke halt condition)")
                    return 1

            # Score
            is_correct = (
                parse_result["parse_success"]
                and parse_result["parsed_answer"] == item["gold_label"]
            )

            # Telemetry
            entropy, entropy_mode = compute_entropy(gen["top_logprobs"], logger)
            tps = compute_tps(gen["output_tokens"], gen["latency_ms"])

            # Build output row
            row = {
                # Run metadata
                "run_id":          run_id,
                "run_class":       run_class,
                "model_id":        cfg["model_id"],
                "model_revision":  cfg.get("model_revision"),
                "backend":         cfg["backend"],
                # Item identity
                "item_id":         item_id,
                "family":          item["family"],
                "family_name":     item["family_name"],
                "intensity":       item["intensity"],
                "item_variant":    item["item_variant"],
                # I/O
                "prompt":          item["prompt"],
                "raw_output":      raw_output,
                # Parser
                "parsed_answer":   parse_result["parsed_answer"],
                "rationale_brief": parse_result["rationale_brief"],
                "parse_success":   parse_result["parse_success"],
                "parse_error":     parse_result.get("parse_error"),
                "parse_mode":      parse_result.get("parse_mode"),
                # Scoring
                "gold_label":      item["gold_label"],
                "allowed_answers": item["allowed_answers"],
                "is_correct":      is_correct,
                # Telemetry
                "input_tokens":    gen["input_tokens"],
                "output_tokens":   gen["output_tokens"],
                "latency_ms":      gen["latency_ms"],
                "tokens_per_second": tps,
                "top_logprobs":    gen["top_logprobs"],
                "next_token_entropy": entropy,
                "entropy_mode":    entropy_mode,
                "finish_reason":   gen["finish_reason"],
                # Errors
                "error":           gen.get("error"),
                "created_at_utc":  datetime.now(timezone.utc).isoformat(),
            }

            # Write (append-only, fsync)
            try:
                write_row(output_path, row)
            except Exception as e:
                logger.error("HALT: cannot write output row for %s: %s", item_id, e)
                return 1

            mark_done(done_path, item_id)

            status_sym = "✓" if is_correct else "✗"
            logger.info(
                "  %s  ans=%s gold=%s  lat=%.0fms toks=%d  H=%.3f(%s)",
                status_sym,
                parse_result["parsed_answer"],
                item["gold_label"],
                gen["latency_ms"],
                gen["output_tokens"],
                entropy,
                entropy_mode,
            )

    # ── Final reporting ───────────────────────────────────────────────────────
    completed_at = datetime.now(timezone.utc)
    cost = compute_cost(cfg, started_at, completed_at)

    # Re-read all rows from file (covers resumed runs)
    all_results = []
    with open(output_path) as f:
        for line in f:
            line = line.strip()
            if line:
                all_results.append(json.loads(line))

    n_correct = sum(1 for r in all_results if r.get("is_correct"))
    logger.info("═══ Run complete ═══")
    logger.info("Items: %d/%d  Correct: %d  Runtime: %.3f h  Cost: $%.4f",
                len(all_results), len(items), n_correct,
                cost["runtime_hours"], cost["estimated_cost_usd"])

    generate_validation_report(
        items, all_results,
        reports_dir / "validation_report.json",
        logger,
    )

    smoke_status = generate_smoke_report(
        cfg, items, all_results,
        cost,
        reports_dir / "smoke_report.md",
        logger,
    )

    # Cost summary to file
    cost_path = reports_dir / "cost.json"
    cost_path.write_text(json.dumps(cost, indent=2))
    logger.info("Cost summary: %s", cost_path)

    logger.info("═══ MAL RUNNER DONE ═══  status=%s", smoke_status)
    return 0 if "PASS" in smoke_status else 2


# ─────────────────────────────────────────────────────────────────────────────
# ENTRY POINT
# ─────────────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="MAL-405B Smoke and Characterization Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run smoke
  python mal_smoke_runner.py MAL-405B-SMOKE-01/run.yaml

  # Point to custom vLLM endpoint
  VLLM_BASE_URL=http://10.0.0.5:8000 python mal_smoke_runner.py run.yaml

Exit codes:
  0 = PASS
  1 = HALT (infrastructure/manifest failure)
  2 = RUN COMPLETE but FAIL/WARN (check smoke_report.md)
""",
    )
    parser.add_argument("config", help="Path to run.yaml")
    args = parser.parse_args()

    config_path = Path(args.config)
    if not config_path.exists():
        print(f"ERROR: Config not found: {config_path}", file=sys.stderr)
        sys.exit(1)

    sys.exit(run(config_path))


if __name__ == "__main__":
    main()

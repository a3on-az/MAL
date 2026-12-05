import collections
import json
import pathlib

root = pathlib.Path("/workspace/mal/repos/MAL_CODEX_CONTEXT_MINIMAL/manifests")
for p in sorted(root.glob("*.jsonl")):
    n = 0
    fam = collections.Counter()
    inten = collections.Counter()
    missing = collections.Counter()
    for line in p.read_text().splitlines():
        if not line.strip():
            continue
        n += 1
        row = json.loads(line)
        for k in ["item_id", "family", "intensity", "gold_label", "allowed_answers"]:
            if k not in row:
                missing[k] += 1
        if "prompt" not in row and "input" not in row:
            missing["prompt_or_input"] += 1
        fam[row.get("family", "MISSING")] += 1
        inten[str(row.get("intensity", "MISSING"))] += 1
    print(p.name, "n=", n, "family=", dict(fam), "intensity=", dict(inten), "missing=", dict(missing))

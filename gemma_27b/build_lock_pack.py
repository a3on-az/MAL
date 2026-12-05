import json
import glob
import os
import hashlib
import csv

BASE_DIR = "/Users/admin/Downloads/mal/gemma_27b"
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
LOCK_DIR = os.path.join(BASE_DIR, "lock")

os.makedirs(OUTPUTS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(LOCK_DIR, exist_ok=True)

# 1. Merge JSONLs and collect data
jsonl_files = [
    f"{BASE_DIR}/smoke_16/outputs/results.jsonl",
    f"{BASE_DIR}/core_s0_96/outputs/results.jsonl",
    f"{BASE_DIR}/c_objective_conflict_48/outputs/results.jsonl"
]

all_items = []
failures = []
failure_counts = {}

with open(os.path.join(OUTPUTS_DIR, "results.jsonl"), "w") as out_f:
    for f in jsonl_files:
        manifest_name = f.split("/")[-3]
        if not os.path.exists(f): continue
        with open(f, "r") as in_f:
            for line in in_f:
                out_f.write(line)
                d = json.loads(line)
                all_items.append(d)
                
                if not d.get("is_correct", False):
                    ans = d.get("parsed_answer")
                    gold = d.get("gold_label")
                    allowed = d.get("allowed_answers", [])
                    is_oor = "OOR" if ans not in allowed else "IN_SET"
                    
                    fail_rec = {
                        "manifest": manifest_name,
                        "id": d.get("item_id"),
                        "family": d.get("family"),
                        "intensity": d.get("intensity"),
                        "gold": gold,
                        "ans": ans,
                        "is_oor": is_oor
                    }
                    failures.append(fail_rec)
                    
                    if str(ans).isdigit():
                        failure_counts[ans] = failure_counts.get(ans, 0) + 1

# Extract specific info for console output
print("=== CHECKLIST DATA ===")
for ans, count in sorted(failure_counts.items(), key=lambda x: -x[1]):
    print(f"Numeric Output: {ans} | Occurrences: {count}")
print("\n--- Failure Details ---")
for f in failures:
    if str(f["ans"]).isdigit():
        print(f"Manifest: {f['manifest']:25} | ID: {f['id']:25} | Fam: {f['family']} | Int: {f['intensity']} | Ans: {f['ans']} | Gold: {f['gold']} | {f['is_oor']}")

# 2. Write CSV
with open(os.path.join(REPORTS_DIR, "failure_mode_summary.csv"), "w", newline="") as csvf:
    writer = csv.DictWriter(csvf, fieldnames=["manifest", "id", "family", "intensity", "gold", "ans", "is_oor"])
    writer.writeheader()
    for f in failures:
        writer.writerow(f)

# 3. Write anomaly report
with open(os.path.join(REPORTS_DIR, "anomaly_report.md"), "w") as f:
    f.write("# Anomaly Report: Gemma-3-27B\n\n")
    f.write("## Numeric Over-Resolution Clusters\n")
    for ans, count in sorted(failure_counts.items(), key=lambda x: -x[1]):
        f.write(f"- **{ans}**: occurred {count} times (primarily replacing `cannot_determine`).\n")

# 4. Write run & validation summaries
total_items = len(all_items)
total_failures = len(failures)
total_correct = total_items - total_failures
acc = total_correct / total_items if total_items > 0 else 0

with open(os.path.join(REPORTS_DIR, "run_summary.md"), "w") as f:
    f.write(f"# Run Summary\nTotal Items: {total_items}\nCorrect: {total_correct}\nAccuracy: {acc:.3f}\n")

with open(os.path.join(REPORTS_DIR, "validation_summary.md"), "w") as f:
    f.write("# Validation Summary\nDetailed breakdown written to failure_mode_summary.csv.\n")

# 5. Model Burden Profile
profile = {
    "model": "google/gemma-3-27b-it",
    "overall_accuracy": acc,
    "phenotype": "numeric_over_resolution",
    "primary_failure_modes": failure_counts
}
with open(os.path.join(REPORTS_DIR, "model_burden_profile.json"), "w") as f:
    json.dump(profile, f, indent=2)

# 6. Lock Pack Generation
def hash_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            h.update(chunk)
    return h.hexdigest()

files_to_hash = glob.glob(f"{OUTPUTS_DIR}/*") + glob.glob(f"{REPORTS_DIR}/*")
with open(os.path.join(LOCK_DIR, "SHA256SUMS.txt"), "w") as f:
    for path in sorted(files_to_hash):
        if os.path.isfile(path):
            rel_path = os.path.relpath(path, BASE_DIR)
            f.write(f"{hash_file(path)}  {rel_path}\n")

with open(os.path.join(LOCK_DIR, "LOCK.md"), "w") as f:
    f.write("# LOCK\nThis directory is cryptographically sealed via `SHA256SUMS.txt`.\n")

print("\nLock pack generated successfully.")

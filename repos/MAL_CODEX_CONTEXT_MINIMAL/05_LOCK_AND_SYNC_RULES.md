# Lock and Sync Rules

After each model or dtype condition completes:

1. Create:
   `runs/<campaign_id>/<model_or_condition_alias>/`

2. Required subfolders:
   `inputs/`, `outputs/`, `logs/`, `reports/`, `env/`, `lock/`

3. Copy all manifests used into `inputs/`.

4. Write:
   - `outputs/results.jsonl`
   - `reports/run_summary.md`
   - `reports/model_burden_profile.json`
   - `reports/anomaly_report.md`
   - `reports/failure_mode_summary.csv`
   - `lock/SHA256SUMS.txt`
   - `lock/LOCK.md`

5. Do not edit raw outputs after lock.

6. If a stage fails, preserve partial outputs and write `FAILURE_REPORT.md`.

7. After all models complete, write:
   - `reports/CROSSMODEL_CAMPAIGN_SUMMARY.md`
   - `reports/CROSSMODEL_CONCORDANCE_TABLE.csv`
   - `reports/HUMAN_REVIEW_QUEUE.md`

# Scheduled ETL source contract and operational checks

## Sources
- `data/assets.csv`: `asset_id` (nonblank unique identifier), `asset_name`, `department`
- `data/usage.json`: array of objects with `asset_id`, `usage_date` and nonnegative numeric `hours`
- Every referenced asset must appear in the provided CSV for the same run.

## Target and idempotency
`assets` is keyed by `asset_id`; `asset_usage` is keyed by `(asset_id, usage_date)`. Repeated source rows update existing keys, avoiding duplicate consumption in downstream reporting. `loaded_at` records the latest load time for usage entries.

## Reliability
`run_etl.ps1` is an entry point for Task Scheduler; scheduling has to be configured separately. `etl.py` writes an execution log and prints counts on successful completion. `pytest -q` exercises repeated loads and reconciles source counts. GitHub Actions runs tests and a sample load on pushes and pull requests.

## Limitations
This is batch ETL using local SQLite, not Airflow orchestration, CDC, cloud warehouse deployment, or a distributed scheduler. Do not interpret this demonstration as a deployed production service.

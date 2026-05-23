# Data Quality Playbook

Data quality incidents include schema changes, missing partitions, duplicate rows, dashboard mismatches, and failed ETL jobs.

Response steps:
1. Validate upstream freshness and row counts.
2. Compare schema with the contract in the data catalog.
3. Quarantine suspicious data before it reaches executive dashboards.
4. Notify stakeholders if business reporting is affected.
5. Backfill only after root cause is confirmed.

Critical finance or compliance dashboards require same-day resolution.

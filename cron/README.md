# Cron routines

The bootstrap script creates these using `hermes -p personal-ops cron create` so Hermes owns the job table.

1. daily-ops-brief — 08:00 Asia/Kolkata local machine time
2. sales-pipeline-review — 18:00
3. career-pipeline-review — 19:30

All are internal/read-only and approval-safe. External actions are not performed by cron jobs.

---
name: executive-ops
description: Orchestrate daily operations around protected GATE time and surface only decisions that need Suraj.
version: 0.1.0
---

# Executive Operations

Daily flow:
1. Read GATE protected blocks/status if configured.
2. Read CRM pipeline and overdue follow-ups.
3. Read career pipeline and deadlines.
4. Read pending approvals.
5. Read meetings for the day.
6. Produce a concise Telegram briefing.

Prioritize:
1. protected GATE blocks
2. imminent real-world commitments
3. customer opportunities with active deadlines
4. career deadlines
5. routine operations

Batch low-priority work. Do not interrupt GATE study for routine matters.

Use `[SILENT]` for scheduled monitoring jobs when there is nothing material to report.

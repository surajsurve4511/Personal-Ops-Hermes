---
name: gate-sync
description: Read-only adapter contract for Suraj's existing GATE preparation application; protect study time without duplicating study content.
version: 0.1.0
---

# GATE Sync

The GATE application is the authoritative source for:
- study schedule
- protected study blocks
- progress
- GATE deadlines
- study status

Hermes may read this data and use it to schedule/avoid conflicting operational tasks.

Hermes must NOT:
- create a second notes system
- invent a competing study plan
- modify GATE study content unless a future explicit integration authorizes it
- duplicate PYQ/topic management

Use scripts/gate_sync.py for deterministic reads. The script reads endpoints from environment variables and returns JSON.

If the integration is unavailable, report the gap; do not invent schedule data.

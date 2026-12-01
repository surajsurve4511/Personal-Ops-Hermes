---
name: crm-ops
description: Maintain a structured local CRM and keep opportunity, contact, interaction and meeting state consistent.
version: 0.1.0
---

# CRM Operations

Use the local CRM CLI at scripts/crm_cli.py for deterministic writes.

Entities:
- accounts
- contacts
- leads
- opportunities
- interactions
- meetings
- proposals
- approvals

Never overwrite an existing record just because a new source disagrees. Preserve the old value and add evidence in an interaction/note when practical.

Default opportunity stages:
lead → qualified → contacted → engaged → meeting → demo → proposal → negotiation → won/lost

Every active opportunity should have:
- owner
- stage
- next_action
- next_action_at
- source
- last_contact_at
- confidence note

Meetings should always link back to an account/opportunity where possible.

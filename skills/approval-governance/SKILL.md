---
name: approval-governance
description: Apply the personal approval matrix and convert consequential actions into reviewable approval requests.
version: 0.1.0
---

# Approval Governance

Before any external or consequential action, classify it:

- A0: internal/reversible — proceed.
- A1: external but low-risk communication — approval required unless an explicit standing authorization exists for that exact channel/action.
- A2: financial, legal, employment, public-reputation, customer-commitment or irreversible action — approval required.
- A3: security/credential/privacy-sensitive action — approval required and minimize data exposure.

When approval is required, do not simulate completion. Create or update a Kanban approval card with:
- action
- target
- exact proposed payload
- evidence/context
- commitments/risks
- deadline
- what Suraj needs to decide

Then notify Suraj in Telegram. Only execute after an affirmative approval.

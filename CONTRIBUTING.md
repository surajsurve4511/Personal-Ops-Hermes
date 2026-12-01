# Contributing to Personal-Ops-Hermes

Thank you for contributing to **Personal-Ops-Hermes**! Our goal is to give solo founders, engineers, students, and researchers a free, self-hosted operational AI assistant with strict human-in-the-loop approval boundaries.

## Validation Before Submitting a PR
```bash
bash validate_bundle.sh
```
Ensure `YAML: OK`, `Required files: OK`, `CRM script: OK`, and `Bundle validation: OK` all pass.

## Priority Areas for Contributors
- Adding new CRM adapters (PostgreSQL, Notion, Airtable) to `scripts/crm_cli.py`.
- Expanding `skills/` with open-source calendar, invoicing, and GitHub issue triage skills.
- Adding automated `pytest` suites for `scripts/crm_cli.py` and `scripts/gate_sync.py`.

## Licensing & Commercial Inquiries
Personal-Ops-Hermes is licensed under **GNU AGPL-3.0-or-later**.
- Derivative distributions and hosted agent SaaS platforms must remain open-source under AGPL-3.0 with attribution to **Suraj Prakash Surve**.
- For **commercial/proprietary licensing** or custom enterprise agent deployments, contact **Suraj Prakash Surve** (`@surajsurve4511` / [surajsurve4511.github.io](https://surajsurve4511.github.io)).

# Personal-Ops-Hermes — Free Open-Source Autonomous Personal Operations & Approval-Gated AI Agent

[![License: AGPL v3](https://img.shields.io/badge/License-AGPLv3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Skills: 9 Modular](https://img.shields.io/badge/Skills-9%20Modular-green.svg)](skills/)
[![Control Plane: Telegram](https://img.shields.io/badge/Control%20Plane-Telegram-blue.svg)](workspace/templates/TELEGRAM_COMMANDS.md)
[![Safety: Human-in-the-Loop](https://img.shields.io/badge/Safety-Approval%20Gated-orange.svg)](skills/approval-governance/SKILL.md)

![Personal-Ops-Hermes Architecture](docs/architecture.png)

**Personal-Ops-Hermes** is a **free, open-source, self-hosted personal AI operations distribution** built for the **Hermes Agent** ecosystem. It automates **CRM lifecycle management, sales prospecting, meeting preparation, career applications, content publishing, executive daily/weekly ops, and study/learning sync**—controlled via **Telegram** and governed by a strict **"Broad Automation, Narrow Authority"** approval boundary.

---

## Problem Statement & Societal Impact

### The Problem
1. **Expensive Ops & SaaS Sprawl:** Solo founders, freelancers, engineers, and students pay hundreds of dollars per month across separate CRM, sales outreach, meeting assistant, Kanban, and social scheduling tools.
2. **Unsafe Autonomous Agents:** Most AI agent demos either lack real operational workflows or execute irreversible external actions (sending emails, posting publicly, submitting applications) without explicit human approval.

### The Open-Source Solution
**Personal-Ops-Hermes** consolidates your entire personal operations stack into a **single, local-first, adapter-driven distribution** with zero recurring SaaS fees:
- **9 Modular Operational Skills (`skills/`):** Drop-in `SKILL.md` playbooks covering sales, CRM, meetings, career, content, executive ops, approval governance, study sync, and cognitive orchestration.
- **Human-in-the-Loop Approval Boundary:** The agent prepares drafts, research, and CRM updates autonomously, but **every consequential external action requires explicit owner approval**.
- **Zero-Credential Distribution:** Ships with `.env.EXAMPLE` and `setup_wizard.sh`—no hardcoded secrets or vendor lock-in.

---

## Theoretical Foundations & Agent Architecture

1. **Broad Automation, Narrow Authority (Principal-Agent Safety):**
   Separates *preparation* (research, summarization, drafting, local state updates) from *execution* (external emails, social publishing, commercial commitments). High-blast-radius actions are routed through `approval-governance` and `APPROVAL_POLICY.md`.
2. **Skill-Based Modularity (`SKILL.md`):**
   Each operational domain is encapsulated as an independent, declarative skill (`skills/<domain>/SKILL.md`) with clear triggers, boundaries, and tool contracts.
3. **Adapter-Based External Integration:**
   Integrations such as `scripts/gate_sync.py` (read-only study/assessment sync) and `scripts/crm_cli.py` (local CRM) are decoupled behind environment-configured adapters so the core distribution installs cleanly without guessing private API schemas.
4. **Telegram-First Asynchronous Control Plane:**
   Designed for mobile-first executive oversight (`TELEGRAM_COMMANDS.md`), letting the owner review queues, approve drafts, and trigger cron summaries from anywhere.

---

## Governance & Workflow Diagram

```mermaid
flowchart TD
    T[Telegram Owner Control Plane] <--> H[Hermes Runtime + SOUL.md + config.yaml]
    H --> S1[crm-ops & sales-engine]
    H --> S2[meeting-copilot & executive-ops]
    H --> S3[career-ops & content-ops]
    H --> S4[gate-sync & thinking-organism]
    S1 & S2 & S3 --> G{approval-governance Gate}
    G -->|Autonomous Prep| L[Local CRM / Drafts / Briefs]
    G -->|External Action| A[Owner Explicit Approval via Telegram]
```

---

## Feature Map & Implemented Components

| Component | Purpose & Capabilities | File / Path |
| :--- | :--- | :--- |
| **9 Operational Skills** | `approval-governance`, `career-ops`, `content-ops`, `crm-ops`, `executive-ops`, `gate-sync`, `meeting-copilot`, `sales-engine`, `thinking-organism` | [`skills/`](skills/) |
| **Local CRM CLI** | Structured CRM lifecycle & pipeline management | [`scripts/crm_cli.py`](scripts/crm_cli.py) |
| **Read-Only Study Adapter** | Token-authenticated read-only sync (`GATE_APP_TOKEN`) | [`scripts/gate_sync.py`](scripts/gate_sync.py) |
| **One-Command Bootstrap & Wizard** | Installs profile and configures Telegram + optional adapters | [`bootstrap.sh`](bootstrap.sh), [`scripts/setup_wizard.sh`](scripts/setup_wizard.sh) |
| **Bundle Integrity Validator** | Verifies YAML, required files, 9 skills, cron assets, and CRM CLI | [`validate_bundle.sh`](validate_bundle.sh) |
| **Governance & Ops Templates** | `APPROVAL_POLICY.md`, `ICP.md`, `PROJECT_CATALOG.md`, `TELEGRAM_COMMANDS.md`, `USER_PROFILE.md` | [`workspace/templates/`](workspace/templates/) |
| **Cron & Persona Config** | Scheduled ops (`cron/`) and agent identity (`SOUL.md`, `config.yaml`, `distribution.yaml`) | [`config.yaml`](config.yaml), [`SOUL.md`](SOUL.md) |

---

## Quickstart & Validation

```bash
# 1. Clone the repository
git clone https://github.com/surajsurve4511/Personal-Ops-Hermes.git
cd Personal-Ops-Hermes

# 2. Validate bundle integrity
bash validate_bundle.sh
# Expected: YAML: OK | Required files: OK | Skills: 9 | Cron assets: 1 | CRM script: OK | Bundle validation: OK

# 3. Bootstrap and run interactive setup wizard
bash bootstrap.sh
bash ~/.hermes/profiles/personal-ops/scripts/setup_wizard.sh
```

---

## Pending Work & Roadmap (Call for Contributors)

- [ ] **Automated Python Test Suite (`tests/`):** Unit & integration tests for `crm_cli.py` and `gate_sync.py`.
- [ ] **Cloud CRM & Calendar Adapters:** Optional connectors for PostgreSQL, Notion, Google Calendar, and CalDAV.
- [ ] **Kanban Web Dashboard:** Lightweight local UI mirroring the 6 recommended boards (`sales`, `career`, `meetings`, `content`, `projects`, `approvals`).

See [CONTRIBUTING.md](CONTRIBUTING.md) to get started.

---

## Legal, Licensing & Attribution

- **Open-Source License:** Licensed under the **GNU Affero General Public License v3.0 or later (`AGPL-3.0-or-later`)** — see [LICENSE](LICENSE).
  - Free for personal, academic, and open-source use.
  - Any distributed derivative or hosted multi-tenant SaaS must remain open-source under AGPL-3.0 with attribution to **Suraj Prakash Surve**.
- **Research & Prior Art Citation:** See [CITATION.cff](CITATION.cff).
- **Commercial / Proprietary Licensing:** For closed-source commercial licensing or custom enterprise agent deployments without AGPL-3.0 obligations, contact **Suraj Prakash Surve** (`@surajsurve4511` / [surajsurve4511.github.io](https://surajsurve4511.github.io)).

---

**Topics & Tags:** `#ai-agents` `#personal-ops` `#hermes-agent` `#human-in-the-loop` `#approval-governance` `#telegram-bot` `#crm-automation` `#self-hosted` `#productivity` `#open-source`

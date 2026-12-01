#!/usr/bin/env bash
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROFILE="personal-ops"

if ! command -v hermes >/dev/null 2>&1; then
  echo "Hermes CLI was not found in PATH. Install Hermes first, then re-run this script." >&2
  exit 1
fi

# Install the distribution through Hermes so the profile is updateable and user-owned
# state remains outside the distribution domain.
hermes profile install "$HERE" --name "$PROFILE" --alias --yes

# Run the setup wizard inside the installed profile.
"$HOME/.hermes/profiles/$PROFILE/scripts/setup_wizard.sh"

# Seed recommended boards. Ignore 'already exists' failures so reruns are idempotent.
for board in \
  'sales|Sales Pipeline|🎯|Sales pipeline and commercial opportunities' \
  'career|Career Pipeline|💼|Jobs and career execution' \
  'meetings|Meetings|📅|Customer and professional meetings' \
  'content|Content & Portfolio|✍️|Portfolio and social media workflow' \
  'projects|Projects|🤖|Personal engineering projects' \
  'approvals|Approvals|🔐|Human approval queue'; do
  IFS='|' read -r slug name icon desc <<< "$board"
  hermes -p "$PROFILE" kanban boards create "$slug" --name "$name" --description "$desc" --icon "$icon" >/dev/null 2>&1 || true
done

# Add a small set of deterministic starter jobs once. Cron prompts are self-contained,
# approval-safe, and designed to be quiet when there is nothing material.
SEED_MARKER="$HOME/.hermes/profiles/$PROFILE/local/.starter_cron_seeded"
if [[ ! -f "$SEED_MARKER" ]]; then
  cron_add() {
    local schedule="$1" name="$2" prompt="$3"
    hermes -p "$PROFILE" cron create "$schedule" "$prompt" --name "$name" >/dev/null 2>&1 || true
  }
  cron_add "0 8 * * *" "daily-ops-brief" "Read the GATE schedule using the gate-sync skill if configured, then review CRM pipeline, meetings, career deadlines, and pending approvals. Protect all GATE study blocks. Send a concise Telegram briefing only when there is something material to surface; otherwise respond with [SILENT]. Do not send external messages or make consequential changes."
  cron_add "0 18 * * *" "sales-pipeline-review" "Review active sales opportunities, overdue follow-ups, recent interactions, and pending approvals using the CRM and sales-engine skills. Prepare internal next actions only. Do not send external outreach. Send a concise Telegram report only when action is required; otherwise [SILENT]."
  cron_add "30 19 * * *" "career-pipeline-review" "Review tracked career opportunities, upcoming application/interview deadlines, and approval-gated submissions using the career-ops skill. Do not submit applications or contact recruiters. Notify Suraj only when something requires attention; otherwise [SILENT]."
  touch "$SEED_MARKER"
fi

printf '\nPersonal Ops installed.\nRun: personal-ops chat\nStart the Telegram gateway only after confirming your bot token and owner authorization.\n'

#!/usr/bin/env bash
set -euo pipefail
PROFILE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
ENV_FILE="$PROFILE_DIR/.env"
DATA_DIR="$PROFILE_DIR/local"
mkdir -p "$DATA_DIR" "$PROFILE_DIR/workspace"

printf '\n=== PERSONAL OPS SETUP ===\n'
printf 'Profile: %s\n\n' "$PROFILE_DIR"

if [[ ! -f "$ENV_FILE" ]]; then
  cp "$PROFILE_DIR/.env.EXAMPLE" "$ENV_FILE"
fi
chmod 600 "$ENV_FILE"

ask() {
  local key="$1" prompt="$2" current="${3:-}"
  if [[ -n "$current" ]]; then
    printf '%s [%s]: ' "$prompt" "$current"
  else
    printf '%s: ' "$prompt"
  fi
  read -r value
  [[ -z "$value" ]] && value="$current"
  printf '%s=%s\n' "$key" "$value" >> /tmp/personal_ops_env_append
}

: > /tmp/personal_ops_env_append
TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN:-}"
TELEGRAM_ALLOWED_USERS="${TELEGRAM_ALLOWED_USERS:-}"
GATE_APP_BASE_URL="${GATE_APP_BASE_URL:-}"
GATE_APP_TOKEN="${GATE_APP_TOKEN:-}"
GATE_TODAY_ENDPOINT="${GATE_TODAY_ENDPOINT:-/api/gate/today}"
GATE_PROGRESS_ENDPOINT="${GATE_PROGRESS_ENDPOINT:-/api/gate/progress}"

printf 'Telegram bot token (required for the gateway).\n'
ask TELEGRAM_BOT_TOKEN 'Telegram bot token' "$TELEGRAM_BOT_TOKEN"
ask TELEGRAM_ALLOWED_USERS 'Your Telegram numeric user ID (owner only)' "$TELEGRAM_ALLOWED_USERS"
printf '\nGATE app integration is read-only by default.\n'
ask GATE_APP_BASE_URL 'GATE app base URL' "$GATE_APP_BASE_URL"
ask GATE_APP_TOKEN 'GATE app API token (optional)' "$GATE_APP_TOKEN"
ask GATE_TODAY_ENDPOINT 'GATE today endpoint' "$GATE_TODAY_ENDPOINT"
ask GATE_PROGRESS_ENDPOINT 'GATE progress endpoint' "$GATE_PROGRESS_ENDPOINT"

python3 - <<'PY'
from pathlib import Path
p=Path('/tmp/personal_ops_env_append')
lines=p.read_text().splitlines()
base=Path.home()/'.hermes'/'profiles'/'personal-ops' / '.env'
existing=[]
if base.exists():
    existing=base.read_text().splitlines()
vals={}
for line in lines:
    if '=' in line:
        k,v=line.split('=',1); vals[k]=v
out=[]
seen=set()
for line in existing:
    if '=' in line and not line.lstrip().startswith('#'):
        k=line.split('=',1)[0]
        if k in vals:
            out.append(f'{k}={vals[k]}'); seen.add(k); continue
    out.append(line)
for k,v in vals.items():
    if k not in seen:
        out.append(f'{k}={v}')
base.write_text('\n'.join(out).rstrip()+'\n')
base.chmod(0o600)
PY
rm -f /tmp/personal_ops_env_append

# seed user-owned templates
mkdir -p "$PROFILE_DIR/local/knowledge"
for f in PROJECT_CATALOG.md ICP.md USER_PROFILE.md APPROVAL_POLICY.md; do
  src="$PROFILE_DIR/workspace/templates/$f"
  dst="$PROFILE_DIR/local/knowledge/$f"
  [[ -f "$dst" ]] || cp "$src" "$dst"
done

# Deterministic local CRM initialization
python3 "$PROFILE_DIR/scripts/crm_cli.py" status >/dev/null

# Enable Kanban in Telegram when supported. Other toolsets can be enabled from Hermes if absent.
if command -v hermes >/dev/null 2>&1; then
  hermes -p personal-ops tools enable kanban --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable web --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable browser --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable memory --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable file --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable terminal --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable todo --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable delegation --platform telegram >/dev/null 2>&1 || true
  hermes -p personal-ops tools enable cronjob --platform telegram >/dev/null 2>&1 || true
fi

printf '\n=== SETUP COMPLETE ===\n'
printf 'Profile data: %s\n' "$PROFILE_DIR"
printf 'CRM: %s\n' "$PROFILE_DIR/local/crm.sqlite3"
printf 'Knowledge: %s/local/knowledge\n' "$PROFILE_DIR"
printf '\nNext checks:\n'
printf '  hermes -p personal-ops config check\n'
printf '  hermes -p personal-ops tools list\n'
printf '  hermes -p personal-ops chat -q "State your role, GATE boundary, and approval rules."\n'
printf '  hermes -p personal-ops kanban boards list\n'
printf '\nTelegram authorization should remain owner-only. Never set gateway allow-all.\n'

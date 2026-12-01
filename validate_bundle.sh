#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
command -v python3 >/dev/null
python3 - <<PY
import pathlib, yaml
root=pathlib.Path("$ROOT")
for f in [root/'distribution.yaml', root/'config.yaml']:
    yaml.safe_load(f.read_text())
print('YAML: OK')
required=['SOUL.md','README.md','bootstrap.sh','scripts/setup_wizard.sh','scripts/crm_cli.py','scripts/gate_sync.py']
for x in required:
    assert (root/x).exists(), x
print('Required files: OK')
print('Skills:', len(list((root/'skills').glob('*/SKILL.md'))))
print('Cron assets:', len(list((root/'cron').glob('*'))))
PY
python3 "$ROOT/scripts/crm_cli.py" status >/dev/null
printf '%s\n' 'CRM script: OK'
printf '%s\n' 'Bundle validation: OK'

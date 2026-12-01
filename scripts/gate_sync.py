#!/usr/bin/env python3
import json, os, sys, urllib.request, urllib.error
from urllib.parse import urljoin

BASE = os.environ.get('GATE_APP_BASE_URL','').strip()
TOKEN = os.environ.get('GATE_APP_TOKEN','').strip()
TODAY = os.environ.get('GATE_TODAY_ENDPOINT','/api/gate/today').strip()
PROGRESS = os.environ.get('GATE_PROGRESS_ENDPOINT','/api/gate/progress').strip()


def endpoint(ep):
    if not ep: return ''
    if ep.startswith('http://') or ep.startswith('https://'): return ep
    if not BASE: return ''
    return urljoin(BASE.rstrip('/')+'/', ep.lstrip('/'))


def get(ep):
    url = endpoint(ep)
    if not url: return {'configured': False}
    req = urllib.request.Request(url, headers={'Accept':'application/json'})
    if TOKEN: req.add_header('Authorization', f'Bearer {TOKEN}')
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            payload = r.read().decode('utf-8')
            return {'configured': True, 'url': url, 'data': json.loads(payload)}
    except urllib.error.HTTPError as e:
        return {'configured': True, 'url': url, 'error': f'HTTP {e.code}', 'detail': e.read().decode('utf-8','ignore')[:500]}
    except Exception as e:
        return {'configured': True, 'url': url, 'error': str(e)}


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'today'
    if mode == 'today': out = get(TODAY)
    elif mode == 'progress': out = get(PROGRESS)
    elif mode == 'all': out = {'today': get(TODAY), 'progress': get(PROGRESS)}
    else:
        print(json.dumps({'error':'use today|progress|all'})); return 2
    print(json.dumps(out, indent=2, ensure_ascii=False))
    return 0

if __name__ == '__main__': raise SystemExit(main())

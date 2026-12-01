#!/usr/bin/env python3
import argparse, json, os, sqlite3, sys
from datetime import datetime, timezone


def db_path():
    return os.environ.get("PERSONAL_OPS_CRM_DB", os.path.expanduser("~/.hermes/profiles/personal-ops/local/crm.sqlite3"))


def connect():
    path = db_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.executescript('''
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE, industry TEXT, location TEXT,
        website TEXT, fit_notes TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY, account_id INTEGER, name TEXT, role TEXT, email TEXT, linkedin TEXT,
        source_url TEXT, notes TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(id)
    );
    CREATE TABLE IF NOT EXISTS leads (
        id INTEGER PRIMARY KEY, account_id INTEGER, contact_id INTEGER, source TEXT, status TEXT NOT NULL DEFAULT 'new',
        evidence TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(id), FOREIGN KEY(contact_id) REFERENCES contacts(id)
    );
    CREATE TABLE IF NOT EXISTS opportunities (
        id INTEGER PRIMARY KEY, account_id INTEGER, contact_id INTEGER, name TEXT NOT NULL,
        stage TEXT NOT NULL DEFAULT 'lead', value REAL, currency TEXT DEFAULT 'INR', next_action TEXT,
        next_action_at TEXT, last_contact_at TEXT, source TEXT, notes TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(id), FOREIGN KEY(contact_id) REFERENCES contacts(id)
    );
    CREATE TABLE IF NOT EXISTS interactions (
        id INTEGER PRIMARY KEY, account_id INTEGER, contact_id INTEGER, opportunity_id INTEGER,
        occurred_at TEXT NOT NULL, channel TEXT, direction TEXT, summary TEXT, source_url TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(id), FOREIGN KEY(contact_id) REFERENCES contacts(id),
        FOREIGN KEY(opportunity_id) REFERENCES opportunities(id)
    );
    CREATE TABLE IF NOT EXISTS meetings (
        id INTEGER PRIMARY KEY, account_id INTEGER, contact_id INTEGER, opportunity_id INTEGER,
        starts_at TEXT NOT NULL, ends_at TEXT, status TEXT DEFAULT 'scheduled', title TEXT,
        agenda TEXT, demo_notes TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
        FOREIGN KEY(account_id) REFERENCES accounts(id), FOREIGN KEY(contact_id) REFERENCES contacts(id),
        FOREIGN KEY(opportunity_id) REFERENCES opportunities(id)
    );
    CREATE TABLE IF NOT EXISTS proposals (
        id INTEGER PRIMARY KEY, opportunity_id INTEGER NOT NULL, status TEXT DEFAULT 'draft',
        amount REAL, currency TEXT DEFAULT 'INR', scope TEXT, file_path TEXT, notes TEXT,
        created_at TEXT NOT NULL, updated_at TEXT NOT NULL,
        FOREIGN KEY(opportunity_id) REFERENCES opportunities(id)
    );
    CREATE TABLE IF NOT EXISTS approvals (
        id INTEGER PRIMARY KEY, action TEXT NOT NULL, target TEXT, payload TEXT, risk TEXT,
        status TEXT DEFAULT 'pending', requested_at TEXT NOT NULL, decided_at TEXT, decision_note TEXT
    );
    ''')
    return conn


def now():
    return datetime.now(timezone.utc).isoformat()


def cmd_status(conn, _args):
    tables = ['accounts','contacts','leads','opportunities','interactions','meetings','proposals','approvals']
    out = {}
    for t in tables:
        out[t] = conn.execute(f'SELECT COUNT(*) AS n FROM {t}').fetchone()['n']
    out['db'] = db_path()
    print(json.dumps(out, indent=2))


def cmd_list(conn, args):
    if args.entity == 'opportunities':
        rows = conn.execute('SELECT id,name,stage,value,currency,next_action,next_action_at,last_contact_at FROM opportunities ORDER BY COALESCE(next_action_at, created_at) LIMIT ?', (args.limit,)).fetchall()
    elif args.entity == 'meetings':
        rows = conn.execute('SELECT id,title,starts_at,ends_at,status FROM meetings ORDER BY starts_at LIMIT ?', (args.limit,)).fetchall()
    elif args.entity == 'approvals':
        rows = conn.execute("SELECT id,action,target,status,requested_at FROM approvals WHERE status='pending' ORDER BY requested_at LIMIT ?", (args.limit,)).fetchall()
    else:
        rows = conn.execute(f'SELECT * FROM {args.entity} ORDER BY id DESC LIMIT ?', (args.limit,)).fetchall()
    print(json.dumps([dict(r) for r in rows], indent=2, default=str))


def cmd_add_account(conn, args):
    t = now()
    cur = conn.execute('INSERT OR IGNORE INTO accounts(name,industry,location,website,fit_notes,created_at,updated_at) VALUES (?,?,?,?,?,?,?)', (args.name,args.industry,args.location,args.website,args.notes,t,t))
    conn.commit()
    print(json.dumps({'account_id': cur.lastrowid, 'status': 'ok'}))


def cmd_add_opportunity(conn, args):
    t = now()
    cur = conn.execute('INSERT INTO opportunities(account_id,contact_id,name,stage,value,currency,next_action,next_action_at,source,notes,created_at,updated_at) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)', (args.account_id,args.contact_id,args.name,args.stage,args.value,args.currency,args.next_action,args.next_action_at,args.source,args.notes,t,t))
    conn.commit()
    print(json.dumps({'opportunity_id': cur.lastrowid, 'status': 'ok'}))


def cmd_log_interaction(conn, args):
    t = now()
    cur = conn.execute('INSERT INTO interactions(account_id,contact_id,opportunity_id,occurred_at,channel,direction,summary,source_url,created_at) VALUES (?,?,?,?,?,?,?,?,?)', (args.account_id,args.contact_id,args.opportunity_id,args.occurred_at or t,args.channel,args.direction,args.summary,args.source_url,t))
    if args.opportunity_id:
        conn.execute('UPDATE opportunities SET last_contact_at=?,updated_at=? WHERE id=?', (args.occurred_at or t,t,args.opportunity_id))
    conn.commit()
    print(json.dumps({'interaction_id': cur.lastrowid, 'status': 'ok'}))


def cmd_approval(conn, args):
    t = now()
    cur = conn.execute('INSERT INTO approvals(action,target,payload,risk,status,requested_at) VALUES (?,?,?,?,?,?)', (args.action,args.target,args.payload,args.risk,'pending',t))
    conn.commit()
    print(json.dumps({'approval_id': cur.lastrowid, 'status':'pending'}))


def build_parser():
    p = argparse.ArgumentParser(description='Personal Ops deterministic CRM CLI')
    sp = p.add_subparsers(dest='cmd', required=True)
    s = sp.add_parser('status'); s.set_defaults(fn=cmd_status)
    s = sp.add_parser('list'); s.add_argument('entity', choices=['accounts','contacts','leads','opportunities','interactions','meetings','proposals','approvals']); s.add_argument('--limit',type=int,default=20); s.set_defaults(fn=cmd_list)
    s = sp.add_parser('add-account'); s.add_argument('--name',required=True); s.add_argument('--industry',default=''); s.add_argument('--location',default=''); s.add_argument('--website',default=''); s.add_argument('--notes',default=''); s.set_defaults(fn=cmd_add_account)
    s = sp.add_parser('add-opportunity'); s.add_argument('--name',required=True); s.add_argument('--account-id',type=int); s.add_argument('--contact-id',type=int); s.add_argument('--stage',default='lead'); s.add_argument('--value',type=float); s.add_argument('--currency',default='INR'); s.add_argument('--next-action',default=''); s.add_argument('--next-action-at',default=''); s.add_argument('--source',default=''); s.add_argument('--notes',default=''); s.set_defaults(fn=cmd_add_opportunity)
    s = sp.add_parser('log-interaction'); s.add_argument('--account-id',type=int); s.add_argument('--contact-id',type=int); s.add_argument('--opportunity-id',type=int); s.add_argument('--occurred-at',default=''); s.add_argument('--channel',required=True); s.add_argument('--direction',required=True); s.add_argument('--summary',required=True); s.add_argument('--source-url',default=''); s.set_defaults(fn=cmd_log_interaction)
    s = sp.add_parser('request-approval'); s.add_argument('--action',required=True); s.add_argument('--target',default=''); s.add_argument('--payload',required=True); s.add_argument('--risk',required=True); s.set_defaults(fn=cmd_approval)
    return p


def main():
    args = build_parser().parse_args()
    try:
        conn = connect(); args.fn(conn, args)
    except Exception as exc:
        print(json.dumps({'status':'error','error':str(exc)})); return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

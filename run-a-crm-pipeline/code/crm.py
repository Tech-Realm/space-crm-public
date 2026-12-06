#!/usr/bin/env python3
"""Minimal CRM core: contacts, deals pipeline, activities, email sync (mbox/IMAP export), CSV export. stdlib + sqlite.

usage: crm.py --db F add-contact NAME EMAIL [--company C]
       crm.py --db F add-deal TITLE EMAIL AMOUNT [--stage lead]
       crm.py --db F move DEAL_ID STAGE | pipeline | contacts | sync-mbox FILE | export-csv KIND | import-csv FILE | selftest
Stages: lead > qualified > proposal > negotiation > won | lost  (moves are logged as activities)
"""
import argparse, csv, email, io, json, mailbox, os, sqlite3, sys, time
from email.utils import getaddresses, parseaddr, parsedate_to_datetime

STAGES = ["lead", "qualified", "proposal", "negotiation", "won", "lost"]


def db(path):
    c = sqlite3.connect(path)
    c.executescript("""create table if not exists contacts(id integer primary key, name text, email text unique collate nocase, company text, created real);
    create table if not exists deals(id integer primary key, title text, contact_id int, amount real, stage text, updated real);
    create table if not exists activities(id integer primary key, contact_id int, deal_id int, kind text, subject text, ts real, msgid text unique);""")
    return c


def add_contact(c, name, mail, company=""):
    c.execute("insert or ignore into contacts(name,email,company,created) values(?,?,?,?)", (name, mail.strip().lower(), company, time.time()))
    c.commit()
    return c.execute("select id from contacts where email=?", (mail.strip().lower(),)).fetchone()[0]


def add_deal(c, title, mail, amount, stage="lead"):
    cid = c.execute("select id from contacts where email=?", (mail.lower(),)).fetchone()
    if not cid:
        raise SystemExit("unknown contact %s" % mail)
    cur = c.execute("insert into deals(title,contact_id,amount,stage,updated) values(?,?,?,?,?)", (title, cid[0], float(amount), stage, time.time()))
    c.commit()
    return cur.lastrowid


def move(c, deal_id, stage):
    if stage not in STAGES:
        raise SystemExit("stage must be one of %s" % STAGES)
    old = c.execute("select stage, contact_id from deals where id=?", (deal_id,)).fetchone()
    if old[0] in ("won", "lost"):
        raise SystemExit("deal %s is closed (%s)" % (deal_id, old[0]))
    c.execute("update deals set stage=?, updated=? where id=?", (stage, time.time(), deal_id))
    c.execute("insert into activities(contact_id,deal_id,kind,subject,ts) values(?,?,?,?,?)", (old[1], deal_id, "stage", "%s -> %s" % (old[0], stage), time.time()))
    c.commit()


def pipeline(c):
    out = {s: {"count": 0, "amount": 0.0} for s in STAGES}
    for s, n, a in c.execute("select stage, count(*), sum(amount) from deals group by stage"):
        out[s] = {"count": n, "amount": a}
    return out


def sync_mbox(c, path):
    """Log emails as activities for known contacts (from/to/cc match). Unknown senders are not auto-created."""
    n = 0
    for m in mailbox.mbox(path):
        addrs = [a.lower() for _, a in getaddresses(m.get_all("from", []) + m.get_all("to", []) + m.get_all("cc", []))]
        mid = m.get("message-id") or "%s|%s" % (m.get("date"), m.get("subject"))
        try:
            ts = parsedate_to_datetime(m.get("date")).timestamp()
        except Exception:
            ts = time.time()
        for a in addrs:
            r = c.execute("select id from contacts where email=?", (a,)).fetchone()
            if r:
                cur = c.execute("insert or ignore into activities(contact_id,kind,subject,ts,msgid) values(?,?,?,?,?)", (r[0], "email", m.get("subject", ""), ts, mid + "|" + a))
                n += cur.rowcount
    c.commit()
    return n


def export_csv(c, kind):
    q = {"contacts": "select id,name,email,company from contacts order by id",
         "deals": "select d.id,d.title,c.email,d.amount,d.stage from deals d join contacts c on c.id=d.contact_id order by d.id",
         "activities": "select a.id,c.email,a.kind,a.subject,datetime(a.ts,'unixepoch') from activities a join contacts c on c.id=a.contact_id order by a.ts"}[kind]
    cur = c.execute(q)
    b = io.StringIO()
    w = csv.writer(b)
    w.writerow([d[0] for d in cur.description])
    w.writerows(cur.fetchall())
    return b.getvalue()


def import_csv(c, path):
    n = 0
    for r in csv.DictReader(open(path)):
        add_contact(c, r["name"], r["email"], r.get("company", ""))
        if r.get("deal"):
            add_deal(c, r["deal"], r["email"], r.get("amount") or 0, r.get("stage") or "lead")
        n += 1
    return n


def selftest(path, fx):
    if os.path.exists(path):
        os.remove(path)
    c = db(path)
    assert import_csv(c, os.path.join(fx, "contacts.csv")) == 4
    d = add_deal(c, "Website retainer", "sam@example.com", 1200)
    move(c, d, "qualified"); move(c, d, "proposal"); move(c, d, "won")
    try:
        move(c, d, "lead"); raise AssertionError("closed deal moved")
    except SystemExit:
        pass
    p = pipeline(c)
    assert p["won"]["count"] == 1 and p["won"]["amount"] == 1200, p
    n = sync_mbox(c, os.path.join(fx, "inbox.mbox"))
    assert n == 2 and sync_mbox(c, os.path.join(fx, "inbox.mbox")) == 0, n  # second run idempotent
    deals = export_csv(c, "deals")
    assert "Website retainer" in deals and "won" in deals
    print(json.dumps({k: v["count"] for k, v in p.items()}))
    print("contacts=%d deals=%d email_activities=%d" % (export_csv(c, "contacts").count("\n") - 1, deals.count("\n") - 1, n))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="crm.db")
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--company", default="")
    ap.add_argument("--stage", default="lead")
    ap.add_argument("--fixtures", default="outcome/fixtures")
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.db, a.fixtures)
    c = db(a.db)
    if a.cmd == "add-contact":
        print(add_contact(c, a.args[0], a.args[1], a.company))
    elif a.cmd == "add-deal":
        print(add_deal(c, a.args[0], a.args[1], a.args[2], a.stage))
    elif a.cmd == "move":
        move(c, int(a.args[0]), a.args[1])
    elif a.cmd == "pipeline":
        print(json.dumps(pipeline(c), indent=1))
    elif a.cmd == "sync-mbox":
        print("logged", sync_mbox(c, a.args[0]))
    elif a.cmd == "export-csv":
        sys.stdout.write(export_csv(c, a.args[0]))
    elif a.cmd == "import-csv":
        print("imported", import_csv(c, a.args[0]))


if __name__ == "__main__":
    main()

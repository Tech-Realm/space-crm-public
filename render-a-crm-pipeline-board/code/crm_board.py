#!/usr/bin/env python3
"""CRM pipeline board UI template: renders a deals CSV (crm.py export-csv deals) into a self-contained, responsive kanban
HTML page (one column per stage, totals per column, cards sorted by amount). No JS framework; style tokens at the top so it
can be re-skinned to a design system (shadcn/Tailwind tokens map 1:1).
usage: crm_board.py deals.csv out.html"""
import csv, html, sys

STAGES = ["lead", "qualified", "proposal", "negotiation", "won", "lost"]
CSS = """:root{--bg:#fafafa;--card:#fff;--line:#e5e5e5;--muted:#666;--accent:#2563eb;--radius:10px}
body{margin:0;font:14px system-ui;background:var(--bg)}h1{font-size:18px;margin:16px}
.board{display:grid;grid-template-columns:repeat(6,minmax(180px,1fr));gap:12px;padding:0 16px 16px;overflow-x:auto}
@media(max-width:700px){.board{grid-template-columns:1fr}}
.col{background:#f1f1f1;border-radius:var(--radius);padding:8px}.col h2{font-size:13px;margin:4px 4px 8px;display:flex;justify-content:space-between}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:8px;margin-bottom:8px}
.card b{display:block}.card span{color:var(--muted)}"""


def render(rows):
    cols = ""
    for s in STAGES:
        ds = sorted((r for r in rows if r["stage"] == s), key=lambda r: -float(r["amount"]))
        tot = sum(float(r["amount"]) for r in ds)
        cards = "".join('<div class="card" data-id="%s"><b>%s</b><span>%s &middot; %.0f</span></div>' % (
            html.escape(r["id"]), html.escape(r["title"]), html.escape(r["email"]), float(r["amount"])) for r in ds)
        cols += '<section class="col" data-stage="%s"><h2><span>%s (%d)</span><span>%.0f</span></h2>%s</section>' % (s, s.title(), len(ds), tot, cards)
    return "<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'><title>Pipeline</title><style>%s</style><h1>Pipeline</h1><main class=board>%s</main>" % (CSS, cols)


if __name__ == "__main__":
    rows = list(csv.DictReader(open(sys.argv[1])))
    open(sys.argv[2], "w").write(render(rows))
    print("deals=%d stages=%d wrote %s" % (len(rows), len(STAGES), sys.argv[2]))

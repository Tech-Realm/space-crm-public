# render-a-crm-pipeline-board

Render a CRM deals export as a responsive kanban pipeline board (one column per stage, totals, cards by amount)

## Goal
Sales can see the pipeline at a glance on desktop and phone, from a plain CSV export.

## Steps
1. Export deals (`crm.py export-csv deals`).
2. `crm_board.py deals.csv board.html`; open with `agopen board.html`.
3. Re-skin via the CSS variables at the top (map to shadcn/Tailwind tokens or a NovaMotion-referenced style).

## Edge cases
- Hundreds of cards: add a per-column limit + 'more' link.
- Narrow screens: columns stack vertically (<700 px).

## Don'ts
- Don't hotlink fonts/images from third-party sites.

# Evidence: render-a-crm-pipeline-board

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check render-a-crm-pipeline-board`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: board-renders-all-stages
    run: "mkdir -p outcome/out && python3 code/crm_board.py outcome/fixtures/deals-export.csv outcome/out/board.html && grep -o 'data-stage=' outcome/out/board.html | wc -l | tr -d ' '"
    expect_stdout: "6"
  - name: cards-present
    run: "grep -c 'class=\"card\"' outcome/out/board.html"
    expect_stdout: "1"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:52 | static-html | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T10:11:01 | static-html | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:56:12 | static-html | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:56:12 | static-html | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:56:12 | static-html | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:07:58 | static-html | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:07:58 | static-html | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:07:58 | static-html | default | darwin-a8f040c2 | PASS | 0.06 |

## Inputs (fixtures)

- `outcome/fixtures/deals-export.csv`


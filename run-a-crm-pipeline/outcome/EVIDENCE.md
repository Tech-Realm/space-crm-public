# Evidence: run-a-crm-pipeline

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-a-crm-pipeline`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: pipeline-selftest
    run: "mkdir -p outcome/out && python3 code/crm.py --db outcome/out/crm.db --fixtures outcome/fixtures selftest"
    expect_regex: "RESULT OK"
  - name: create-list-export
    run: "rm -f outcome/out/c2.db && python3 code/crm.py --db outcome/out/c2.db add-contact 'Ada North' ada@example.com >/dev/null && python3 code/crm.py --db outcome/out/c2.db add-deal 'Pilot' ada@example.com 900 >/dev/null && python3 code/crm.py --db outcome/out/c2.db export-csv deals"
    expect_regex: "Pilot,ada@example.com,900.0,lead"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:53 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.53 |
| 2026-12-04T10:11:01 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:56:13 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.66 |
| 2026-12-04T17:56:14 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.46 |
| 2026-12-04T17:56:15 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.81 |
| 2026-12-04T18:07:59 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.51 |
| 2026-12-04T18:08:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.47 |
| 2026-12-04T18:08:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.72 |

## Inputs (fixtures)

- `outcome/fixtures/contacts.csv`
- `outcome/fixtures/inbox.mbox`


# Evidence: sync-email-into-crm

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check sync-email-into-crm`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: mbox-sync-idempotent
    run: "mkdir -p outcome/out && python3 code/crm.py --db outcome/out/e.db --fixtures outcome/fixtures selftest"
    expect_regex: "email_activities=2"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:54 | mbox | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T10:11:02 | mbox | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T17:56:14 | mbox | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T17:56:15 | mbox | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T17:56:15 | mbox | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:07:59 | mbox | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:08:00 | mbox | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:08:00 | mbox | default | darwin-a8f040c2 | PASS | 0.15 |

## Inputs (fixtures)

- `outcome/fixtures/contacts.csv`
- `outcome/fixtures/inbox.mbox`


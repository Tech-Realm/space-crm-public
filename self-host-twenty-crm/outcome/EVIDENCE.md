# Evidence: self-host-twenty-crm

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check self-host-twenty-crm`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: compose-glue-lints
    run: "python3 code/compose_lint.py code/docker-compose.yml --require-service server worker db redis"
    expect_regex: "RESULT OK"
  - name: linter-rejects-bad-compose
    run: "python3 code/compose_lint.py outcome/fixtures/bad-compose.yml"
    expect_exit: 1
    expect_regex: "not pinned"
  - name: boot-script-parses
    run: "bash -n code/boot_check.sh && echo ok"
    expect_stdout: "ok"
rubric:
  - "`bash code/boot_check.sh` printed BOOT OK on a machine with docker (attach the output as evidence)"
  - "Core flow done in the UI: create one record, see it in the list view, export it (CSV)"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:01 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:14 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T17:56:14 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:56:14 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:07:59 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:07:59 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T18:07:59 | self-host-docker | default | darwin-a8f040c2 | PASS | 0.18 |

## Inputs (fixtures)

- `outcome/fixtures/bad-compose.yml`


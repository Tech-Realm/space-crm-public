# self-host-espocrm

Self-host EspoCRM with MariaDB behind localhost (AGPL-3.0, flagged)

## Goal
A working EspoCRM where we can create a contact, see it in the list and export it.

## Steps
1. Write .env from the vault, `bash code/boot_check.sh`.
2. Log in as admin, create a Contact, list view -> Export (CSV).
3. Set up the cron container or host cron per EspoCRM docs for scheduled jobs.

## Edge cases
- SuiteCRM 7 is the heavier alternative (also AGPL-3.0).

## Don'ts
- Don't use :latest.
- Don't expose MariaDB.

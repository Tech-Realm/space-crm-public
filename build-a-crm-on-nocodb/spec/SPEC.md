# build-a-crm-on-nocodb

Build a lightweight CRM base on NocoDB (Postgres) with contacts/deals tables (source-available licence, flagged)

## Goal
A spreadsheet-style CRM (Contacts, Deals with a stage field and Kanban view) that non-developers can edit, with CSV export.

## Steps
1. `bash code/boot_check.sh`.
2. Create base CRM: import our crm.py CSV exports as tables Contacts and Deals; link Deals->Contacts.
3. Add a Kanban view grouped by stage; export CSV from the grid view.

## Edge cases
- Licence changed to Sustainable Use License on 2026-01-29: fine for internal use, not for reselling as a service; re-check before client work.

## Don'ts
- Don't offer it as a hosted product to clients without reading the licence.

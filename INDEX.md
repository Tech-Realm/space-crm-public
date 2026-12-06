<!-- lp:generated:start -->
# CRM (contacts, pipeline, activities, email sync) (public packs): pack index

Space `crm-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### build-a-crm-on-nocodb 1.0.0

Build a lightweight CRM base on NocoDB (Postgres) with contacts/deals tables (source-available licence, flagged)

Goal: A spreadsheet-style CRM (Contacts, Deals with a stage field and Kanban view) that non-developers can edit, with CSV export.

- path: `build-a-crm-on-nocodb/`
- keys: NC_DB_URL, NC_JWT_SECRET, NC_PG_PASSWORD
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7

### render-a-crm-pipeline-board 1.0.0

Render a CRM deals export as a responsive kanban pipeline board (one column per stage, totals, cards by amount)

Goal: Sales can see the pipeline at a glance on desktop and phone, from a plain CSV export.

- path: `render-a-crm-pipeline-board/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via static-html · reliability 8/8

### run-a-crm-pipeline 1.0.0

Run a CRM pipeline: import contacts, create deals, move them through stages, and export contacts/deals/activities to CSV

Goal: Contacts and deals live in one place, every stage move is logged, and everything exports to CSV.

- path: `run-a-crm-pipeline/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-sqlite · reliability 8/8

### self-host-espocrm 1.0.0

Self-host EspoCRM with MariaDB behind localhost (AGPL-3.0, flagged)

Goal: A working EspoCRM where we can create a contact, see it in the list and export it.

- path: `self-host-espocrm/`
- keys: ESPOCRM_DB_PASSWORD, ESPOCRM_DB_ROOT_PASSWORD, ESPOCRM_ADMIN_PASSWORD, ESPOCRM_SITE_URL
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7

### self-host-twenty-crm 1.0.0

Self-host Twenty CRM (server, worker, Postgres, Valkey) behind localhost, ready for a tunnel

Goal: A working Twenty CRM on our machine where we can create a company/person, see it in the list and export CSV.

- path: `self-host-twenty-crm/`
- keys: TWENTY_PG_URL, TWENTY_SERVER_URL, TWENTY_APP_SECRET, TWENTY_PG_PASSWORD
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7

### sync-email-into-crm 1.0.0

Log emails from a mailbox export as activities on the matching CRM contacts (idempotent, unknown senders ignored)

Goal: Each contact's timeline shows the emails exchanged with them, without duplicates and without creating junk contacts.

- path: `sync-email-into-crm/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via mbox · reliability 8/8
<!-- lp:generated:end -->

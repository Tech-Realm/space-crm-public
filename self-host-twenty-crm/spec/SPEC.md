# self-host-twenty-crm

Self-host Twenty CRM (server, worker, Postgres, Valkey) behind localhost, ready for a tunnel

## Goal
A working Twenty CRM on our machine where we can create a company/person, see it in the list and export CSV.

## Steps
1. Copy code/docker-compose.yml to the host; write .env with the env names (values from `lp key`).
2. `bash code/boot_check.sh` -> BOOT OK.
3. Open http://127.0.0.1:3000, create the workspace, add one person, export the People view to CSV.
4. Expose via Cloudflare Tunnel + Access (cloudflare space) if needed.

## Edge cases
- Twenty upgrades run DB migrations: back up Postgres first.
- AGPL: if we modify Twenty and serve it to others we must publish the changes.

## Don'ts
- Don't use :latest.
- Don't expose Postgres/Valkey ports.

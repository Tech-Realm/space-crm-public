# sync-email-into-crm

Log emails from a mailbox export as activities on the matching CRM contacts (idempotent, unknown senders ignored)

## Goal
Each contact's timeline shows the emails exchanged with them, without duplicates and without creating junk contacts.

## Steps
1. Export the mailbox to mbox (Thunderbird ImportExportTools, `getmail`, or Gmail Takeout) or fetch with imaplib.
2. `crm.py sync-mbox inbox.mbox` (re-run safe: Message-ID dedupe).
3. Review unknown senders by hand before adding them as contacts.

## Edge cases
- Forwarded threads: only From/To/Cc headers are matched.
- Missing Message-ID: date+subject used as the key.

## Don'ts
- Don't store email bodies in the CRM by default (subject + date only).
- Don't sync personal mailboxes without the owner's OK.

# run-a-crm-pipeline

Run a CRM pipeline: import contacts, create deals, move them through stages, and export contacts/deals/activities to CSV

## Goal
Contacts and deals live in one place, every stage move is logged, and everything exports to CSV.

## Steps
1. `crm.py import-csv contacts.csv` (name,email,company[,deal,amount,stage]).
2. `add-deal`, `move <id> <stage>` (lead > qualified > proposal > negotiation > won|lost).
3. `pipeline` for counts and amounts per stage; `export-csv contacts|deals|activities`.

## Edge cases
- Duplicate emails are merged (case-insensitive).
- Closed deals (won/lost) can't move; reopen = new deal.

## Don'ts
- Don't import customer data into a pack fixture; fixtures are synthetic.
- Don't email contacts from here (see email-marketing with the approval gate).

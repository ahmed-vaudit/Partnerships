---
name: crm-management
description: "Cleans up a CRM and keeps it clean. Use for duplicates, test records, missing owners, 'audit our CRM', 'clean up HubSpot', how new records should be sorted, or weekly CRM checks."
---

# CRM management

Written from a full HubSpot cleanup. The method works in other CRMs, but check their merge and restore rules first.

## Sort every record the same way

| Type | Test |
|---|---|
| **Target** | A company that isn't an account yet: no first meeting attended, or no deal opened |
| **Contact** | A person with no known company |
| **Account** | A company and a person, a first meeting was attended, and a deal is open or won |

If the owner uses other definitions, use theirs. Agree on them before touching a record.

## Pick the job

| Request | Read |
|---|---|
| "What's wrong with our CRM?" | Audit, below |
| "Clean it up", "merge duplicates" | `references/cleanup.md` |
| "Stop it getting messy", connected tools | `references/intake.md` |
| Weekly or monthly checks | `references/upkeep.md` |

## Audit (read-only)

1. Export companies, contacts and deals, or read them through the connector.
2. Run `scripts/scan_crm.py` from this skill's folder on the exports. It never touches the CRM.
3. Report counts for: same website, same name, no name, no contact, no owner, test records, and deals with no company, contact or close date.
4. Find where recent records came from. The source matters more than the mess.
5. Rank problems by the damage they do to reports and follow-up. Recommend an order.

## Rules

- Reading is free. Every write needs the owner's yes to that exact list.
- Merges usually can't be undone. Back up first and pilot first.
- Never reassign someone else's records without asking.
- Never guess a website, owner or amount. Leave it blank and list it.
- An empty field is unknown, not zero.

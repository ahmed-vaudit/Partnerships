# CRM management

A system for cleaning up a CRM and keeping it clean. We built it on HubSpot, used it on a full company portal, then turned it into something others can reuse.

## Why it exists

Agents are only as good as the records they read. Duplicate companies split a relationship's history. Test sign-ups and empty records inflate the pipeline. Accounts with no owner get no follow-up.

Cleaning once doesn't solve it, because connected tools put the mess back. So the system has four parts:

```mermaid
flowchart LR
    A[Audit: find what is wrong] --> B[Clean up: merge and delete safely]
    B --> C[Intake: sort new records correctly]
    C --> D[Upkeep: small regular checks]
    D -->|same problem twice| C
```

| Part | What it gives you |
|---|---|
| [Audit](../skills/crm-management/SKILL.md) | Counts of duplicates, gaps and test records, and where they come from |
| [Cleanup](../skills/crm-management/references/cleanup.md) | Rules, backup, pilot, risk tiers and checks |
| [Intake](../skills/crm-management/references/intake.md) | How every connected tool should add records |
| [Upkeep](../skills/crm-management/references/upkeep.md) | Daily, weekly and monthly checks with owners |
| [Scanner](../skills/crm-management/scripts/scan_crm.py) | A script that finds likely duplicates and gaps in exported files |

Ledger runs it, and nothing is written to the CRM without your yes.

## What we learned doing it

- **Definitions come first.** Until everyone agrees what an account is, no count means anything.
- **Merges can't be undone. Deletions usually can.** Back up everything, then pilot 5 to 10 pairs.
- **Wrong websites create false twins.** Clear them before matching.
- **Same name doesn't mean same company.** A person should decide those.
- **Synced IDs can break.** A merged record may keep only one ID from another system.
- **The CRM acts on its own.** Linking a deal moved companies to a later stage without being asked.
- **Most mess comes from tools, not people.** Fix intake, or plan to clean again.

## Use it

Build the **crm** bundle, or take the **crm-management** playbook alone. See [Set up your own](06-setup.md).

Then say one of these:

- "Audit our CRM. Read only, change nothing."
- "Here are my exports. Find likely duplicates and rank them by risk."
- "Write intake rules for these tools: [list]."
- "Run the weekly CRM check."

## Status

The cleanup method has been used on a real portal. The intake rules are written but not yet live. The scanner is new, written for this repo and tested on sample data only.

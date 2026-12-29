# Cleaning up safely

## 1. Decide the rules first

Get the owner's answer to each one. Defaults are what worked for us.

| Question | Default |
|---|---|
| Which record survives? | The newest. Everything else is folded into it |
| Who owns it? | The owner of the newest company or contact |
| Which deal stage wins? | Won always wins. Otherwise the most recently set stage |
| Two open deals for the same thing? | Keep one, close the other as a duplicate |
| Same name, different website? | A person decides |
| Parent and subsidiary? | Link them. Don't merge |
| Empty companies? | List for review, then keep as targets or delete |
| Test records? | Delete, once the product or sync owner confirms nothing uses them |

## 2. Back up

- Export every company, contact and deal with all fields and links.
- Record notes, emails, calls, meetings and tasks for each record you plan to merge.
- Start a log: surviving record, merged records, fields copied, time.

## 3. Fix what causes false matches

- Clear wrong websites. Link shorteners and shared hosts make strangers look like twins.
- Check whether records carry an ID from another system. A merged record may keep only one, which can break a sync or bring the duplicate back. Save every ID, and hold these back until the sync's owner agrees.

## 4. Pilot

Merge 5 to 10 pairs. Compare notes, activity, owner, dates, stage and links before and after. If anything is lost, stop and change the method.

## 5. Work in order of risk

| Tier | Records | Approval |
|---|---|---|
| A | Same website and same name | One yes for the batch |
| B | Same website, different name | Show each pair |
| C | Same name, different website, or two owners | A person decides each one |
| D | Test and empty records | Yes to the exact list |

Use batches of 25 to 50. After each one, the new count must equal the old count, minus merges and deletes, plus any records created since. If it doesn't, stop.

## 6. Check for side effects

- **Automatic stage changes.** Linking a deal can move a company forward on its own. Compare stages before and after.
- **Overwritten fields.** A merge can bring in a wrong website or owner.
- **New records.** Sync tools keep creating records while you work.

## 7. Report

Before and after counts, what was merged and deleted, errors found and fixed, what can't be undone, and what still needs a decision, with an owner for each item.

When in doubt between merging and deleting a test record, delete it. HubSpot can restore a deleted record for 90 days. It can't undo a merge.

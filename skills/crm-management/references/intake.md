# Intake rules

A cleanup lasts only as long as the intake rules. Most mess comes from connected tools, not people.

```mermaid
flowchart TD
    N[New record] --> T{Test or throwaway email?}
    T -->|yes| X[Create nothing]
    T -->|no| W{What do we have?}
    W -->|company only| S[Search by website]
    S -->|found| U[Update it]
    S -->|not found| G[Add as target, no deal]
    W -->|person only| P[Add contact, link to their company if we have it]
    W -->|both| B[Search by website, then link the person]
    B --> M{First meeting attended and deal open?}
    M -->|no| G2[Target]
    M -->|yes| A[Account]
```

## For each connected tool

List every source that creates records: enrichment, website visitors, sign-ups, forms, booking, imports, email sync, AI assistants. For each one, set:

- **Match first.** Search by website, then update instead of adding.
- **One creator.** Only one system creates companies. The others update.
- **Minimum fields.** Company name and website. A person needs a work email.
- **Block tests.** Skip throwaway email domains and internal accounts.
- **No automatic deals.** Alert the owner instead of creating a deal.
- **A named owner** for the tool.

## In the CRM

- A deal needs a company, contact, owner and close date.
- New accounts get an owner automatically.
- Two or three named people can import, merge and delete.
- One import template: company, website, contact, owner.

## For AI assistants

Search first. Update if it exists. Show the change before writing. Never create a company from a name alone.

## Done when

- Test records from every source are sorted correctly.
- Sending the same record twice creates nothing new.
- A full week passes with no duplicates, tests or automatic deals.

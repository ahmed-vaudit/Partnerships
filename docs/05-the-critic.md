# The critic

The critic exists because an author is a poor judge of its own work. It gets the request, audience, draft and sources. It does not get the author's reasoning, which would bias the review.

## What it checks

1. **Facts.** Every name, title, number, date, quote and promise is marked verified, wrong or unverified. A source must say what the draft claims, not merely exist.
2. **Logic.** Does it answer the request? Does the conclusion follow? Which assumption would break it?
3. **Personalization and voice.** The swap test: replace the recipient with a competitor. If the message still works, it isn't personal.

## What it returns

```mermaid
flowchart LR
    D[Draft] --> K{Critic}
    K -->|no serious findings| Ship[Ship: show the owner]
    K -->|author can correct it| Fix[Fix: back to the author]
    K -->|needs the owner or a restart| Stop[Stop: ask the owner]
    Fix --> K2{Second review}
    K2 -->|clean| Ship
    K2 -->|still has problems| Flag[Show the draft with its problems]
```

| Level | Meaning |
|---|---|
| P0 | Would cause real harm: a wrong fact, wrong name, invented quote or leaked detail |
| P1 | Weakens it badly: misses part of the request, or could go to anyone |
| P2 | Worth improving |

Every finding quotes the exact words and gives a fix.

## Design choices

- **Read-only.** Its tool list leaves out everything that can send, edit or delete.
- **Two rounds at most.** Endless loops cost money and flatten the writing.
- **Allowed to find nothing.** A critic that must always find something invents problems.
- **It can be overruled,** but only with evidence.
- **Not used for everything.** Quick answers and small edits skip it.

## How we tested it

Before release we gave it items with known errors, plus one clean control.

| Test | Result |
|---|---|
| Message with banned claims, a product list and a presumed yes | Stop. Caught every planted error |
| Summary with a wrong total, a wrong percentage and a conclusion that didn't follow | Fix. Caught all three |
| Clean follow-up note | Ship. No findings |
| Three real drafts | Two shipped, one sent back for a claim its source did not support |

This is a small test. It shows the critic works on clear errors, not that it catches everything. Track what it misses, and add each miss to the Critic log.

## Test your own

Start with the three [ready-made cases](../examples/critic-test.md). Then use your own work:

1. Take one good piece of work and plant three errors: one fact, one number, one leap in logic.
2. Run the critic without saying it is a test.
3. Run it again on the clean version. Findings above P2 are false alarms.

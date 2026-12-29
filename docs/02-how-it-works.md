# How it works

## One request, start to finish

```mermaid
sequenceDiagram
    participant U as You
    participant C as Chief of staff
    participant M as Memory doc
    participant S as Specialist
    participant R as Critic
    U->>C: Request
    C->>M: Read what this task needs
    C->>S: Brief
    S->>S: Research and draft
    S-->>C: Draft, sources, open questions
    C->>R: Request, audience, draft, sources
    R-->>C: Ship, fix or stop
    opt Fix
        C->>S: Findings
        S-->>C: New version
        C->>R: Second and last review
    end
    C-->>U: Answer and what needs a yes
    U->>C: Yes, no or correction
    C->>M: Save the correction as a rule
```

1. **Decide how to handle it.** Quick questions are answered directly. Specialist work is handed off. Independent pieces run at the same time.
2. **Write the brief.** Specialists start with no memory of the conversation, so the brief is everything they know. It has five parts: goal, context, what to do, what not to do, and what to return.
3. **Do the work.** The specialist uses its own tools and returns a draft with sources, actions that need approval, and open questions.
4. **Check it.** The critic reviews it. Strategy, plans, budgets, deal terms, target lists, leadership material, shared releases and anything hard to undo go to the full council. See [The critic and the council](05-the-critic.md).
5. **Answer.** You get one reply, with a numbered list of anything that needs your yes.

## What feeds into what

```mermaid
flowchart LR
    Scout -->|ranked targets| Envoy
    Sentinel -->|news and triggers| Scout
    Sentinel -->|topics| Quill
    Envoy -->|replies and meetings| Ledger
    Ledger -->|pipeline data| Abacus
    Ledger -->|account activity| Compass
    Abacus -->|numbers| Compass
    Abacus -->|numbers| Forge
    Clause -->|approved terms| Forge
    Compass -->|review content| Forge
    Voyager -->|event attendees| Scout
    Apex -->|priorities| Scout
    Apex -->|priorities| Envoy
    Envoy -.->|call notes| SA[Solutions architect: open seat]
    SA -.->|solution diagrams| Forge
```

Agents don't talk to each other directly. The chief of staff carries each result into the next brief, so one place holds the full picture.

Common chains:

| Job | Path |
|---|---|
| One new target | Scout → Envoy → critic → your yes → Ledger |
| Round of messages | Apex → Envoy → critic → your yes → Ledger |
| Event | Voyager → Scout → Envoy → critic → your yes → Ledger |
| Account review | Abacus and Compass → Forge → critic |
| Leadership update | Abacus and Sentinel → chief of staff → council |
| Strategy or plan | Apex → critic and chief of staff |
| Post or article | Sentinel → Quill → critic → you publish |

## What gets loaded, and when

| Layer | Loaded | Why |
|---|---|---|
| Session note | Every new chat | Tells the assistant to act as chief of staff and use the critic |
| Chief of staff skill | When there is real work | Holds routing, briefs and approval rules |
| Specialist instructions | Only for that specialist | Keeps each agent focused |
| Playbooks (skills) | When the task needs one | Detail without crowding every run |
| Memory doc | Only the sections needed | Current facts, voice and priorities |

## How it learns

1. You correct something.
2. The chief of staff records what got through, your version and the rule.
3. The critic reads that log before every review.

A one-off edit is not a rule. A rule is written when you state one, or when you make the same edit twice. No rule may tell the critic to skip fact checks.

## Scheduled work

The same team can run on a timer, such as a weekly market digest or CRM check. Scheduled runs prepare drafts only. See the [prompts](../examples/scheduled-prompts.md).

## What comes next

- **Solutions architect.** An [open seat](../open-roles/solutions-architect.md) for technical design. Dotted lines in the diagram above show where it would connect.
- **Personal clone.** An agent that drafts the way you would, built from the Critic log and not from the assistant's guesses about you. It needs real corrections first, so we suggest a few weeks of daily reviews before building it.
- **Fewer agents.** Merge or retire specialists that don't get used.

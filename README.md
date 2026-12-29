# Agent Team: one chief of staff, twelve specialists, one critic

A design for running AI agents like a small team instead of one overloaded assistant.

You talk to one agent, the chief of staff. It plans the work, hands pieces to specialists, has an independent critic check the result, and comes back with one answer. Big decisions go to a council of three: the sales lead, the critic and the chief of staff, who has the final say. Agents prepare the work, and you approve anything that leaves your accounts.

This repo explains the model and holds the code to run it. Take all of it, one bundle or a single playbook.

## What it can do

- Research and score companies, then draft messages to them
- Prepare you for calls and sweep your inbox for replies you owe
- Audit, clean up and maintain a CRM such as HubSpot
- Set sales direction: goals, pricing, channels, launches and new offers
- Test plans and decisions with a council of three
- Review pipeline, model deal terms and build checked reports
- Write posts, talks, decks and one-pagers in your voice
- Track market news and plan travel and events
- Check its work with a critic before you see it. Critic is in **full**, **starter** and **council**, and can be added to the others

It is instructed not to send, post, book or change records without your yes. Instructions can fail, so limit connector permissions too. It is only as good as the facts and writing samples you give it.

## Take what you need

| I want to... | Take |
|---|---|
| Have my existing Claude's work checked | **critic** |
| Try the team model | **starter** |
| Test plans and decisions | **council** |
| Find and contact companies | **outreach**, plus **critic** |
| Manage sales, deals and accounts | **revenue** |
| Clean up HubSpot or another CRM | **crm** |
| Write and present | **content** |
| Plan trips and events | **travel** |
| Run the whole thing | **full** |
| Borrow one method | any [playbook](docs/04-the-team.md#playbooks) except `chief`, `critic-review` and `council`, which need their agents |

**Quick start:** download the ZIP, attach it to a Claude chat, and say: "Read CLAUDE.md, then help me set up the critic bundle." It's the quickest one to try, because it needs no setup. Move to **starter** when you want the team. Full steps are in [Set up your own](docs/06-setup.md).

## What it looks like in use

A made-up example of the critic at work.

> **Draft:** "Hi Jordan, I hope this finds you well! We've saved clients over $50M. Affiliates earn 40%. I'll send times for a quick call."

> **Critic: STOP.** No source for $50M or 40%. Nothing here is about Jordan, so it could go to anyone. It assumes a yes.

> **After:** "Hi Jordan, I saw you opened a second warehouse in May. Moves like that often make stock counts harder to trust. Is that something you've run into?"

The rewrite needs a real, checked fact about the reader. If there isn't one, the critic says not to send it.

## The model

```mermaid
flowchart TD
    U([You]) -->|request| C[Chief of staff]
    M[(Memory doc)] --> C
    C -->|brief| S[Specialists]
    T[Connected tools and web] --> S
    M --> S
    S -->|draft and sources| C
    C -->|request, draft and sources| R{Critic}
    M --> R
    R -->|ship, fix or stop| C
    C -->|big decisions| K{{Council: sales lead, critic, chief}}
    K -->|approve, revise or hold| C
    C -->|answer and approvals needed| U
    U -->|corrections| M
```

## Why build it this way

| Problem with one assistant | What we built |
|---|---|
| Long instructions compete, so quality drops on everything | Each specialist has one job and a short brief |
| You become the manager of many chats and tools | One contact point that routes the work |
| The writer grades its own work | A separate critic that never sees the writer's reasoning |
| True but unwise ideas get through | A council that also asks whether it is worth doing |
| Facts drift between drafts | One memory doc that overrides everything else |
| Corrections get lost when the chat ends | Corrections are written down as rules |
| An agent with email access can do real damage | Drafts only, with a yes needed for each action. Instructions enforce this, so limit connector permissions too |

The full argument, including what went wrong in early versions and when you should not build this, is in [The case](docs/01-the-case.md).

## Read next

1. [The case](docs/01-the-case.md): why it exists and what it costs
2. [How it works](docs/02-how-it-works.md): what feeds into what, step by step
3. [Where information comes from](docs/03-sources.md): tools by agent, and which source wins
4. [The team](docs/04-the-team.md): every agent, its inputs and its outputs
5. [The critic and the council](docs/05-the-critic.md): how work is checked, who decides, and how we tested it
6. [Set up your own](docs/06-setup.md): what to take, how to install it, how to check it works
7. [CRM management](docs/07-crm-management.md): the HubSpot cleanup and upkeep system
8. [Examples](examples): test cases for the critic, and a few prompts for scheduled work
9. [Credits](CREDITS.md)

## What's in the folders

| Folder | Holds |
|---|---|
| `agents` | One file per agent |
| `skills` | One folder per playbook |
| `context`, `hooks` | The note loaded at the start of each chat |
| `open-roles` | Seats we plan to fill. A solutions architect is next |
| `templates` | A blank memory doc |
| `scripts` | Build, test and privacy checks |
| `bundles.json` | What goes in each bundle. Edit it to make your own |
| `CLAUDE.md` | Instructions for Claude when it helps someone with this repo |

## Status

| Part | State |
|---|---|
| Chief of staff and 11 specialists | In use. Some specialists get far more work than others |
| Critic | In use since late December 2026, with early tests only |
| CRM management | Cleanup method used on a real HubSpot account. Intake rules and scanner not yet tested in live use |
| Sales lead (Apex) | Newly installed, tested on one real task |
| Council | New. Its first job was reviewing and approving this repo |
| Sales playbook | General structure. You fill in the particulars |
| Solutions architect | [Open seat](open-roles/solutions-architect.md), not built |
| Learning from corrections | Rule in place, no critic misses logged yet |
| These bundles | All build, and all pass the plugin check with minor warnings. No colleague has installed one yet |
| Personal clone | Planned. See [How it works](docs/02-how-it-works.md#what-comes-next) |

The agent files here are generic templates rewritten for sharing. They follow the same design as the working version, without its private context. Playbook numbers, such as scoring points, are starting values to adjust.

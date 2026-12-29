# The case

## The problem

A single AI assistant is good at a single task. Business work rarely arrives that way. "Get us in front of these five companies" needs research, a judgment on fit, a check for past contact, a draft and a follow-up plan.

Ask one assistant for all of that and three things happen:

1. **It spreads thin.** Rules for research, writing and numbers sit in one long set of instructions and get followed unevenly.
2. **It trusts itself.** The same agent that invented a detail is asked whether the detail is right.
3. **You do the managing.** You re-explain context, catch errors and carry work between chats.

## The answer

Copy what works in human teams:

- **One contact point.** A chief of staff owns the outcome.
- **Clear jobs.** Each specialist has one area, its own tools and a fixed way to report back.
- **Independent review.** The person checking the work is not the person who did it.
- **Shared judgment on big calls.** A council asks two different questions: is it true, and is it worth doing?
- **Written memory.** Facts and preferences live in one document that you can read and edit.
- **Your sign-off.** Agents prepare. You decide.

## What went wrong first

These failures shaped the design more than the original plan did.

| What happened | Why | What changed |
|---|---|---|
| Agents worked without context, and nobody noticed | Their instructions pointed to a memory doc that could no longer be opened | Agents must say when a source won't open |
| Messages sounded like a template | The template pushed proof points and a call request | Voice rules now beat templates |
| Outdated facts stayed in the instructions | They were copied into several files, and only some were corrected | One approved list wins, and the critic checks against it |
| Materials missed parts of the request | Briefs were too thin | Briefs now carry the request, audience, sources and an example |
| A connected tool went unused | No one had given the agent access or told it to use the tool | Each agent lists its tools and reports missing ones |
| Fixes were built but didn't go live | Updates need a person to accept them | Check the installed version after every update |
| Some specialists did almost nothing | We built the whole org chart before proving demand | Start with three or four agents |

The pattern: most failures came from missing context, not from a weak model.

## What it costs

- **More usage.** Each specialist and each critic pass is a separate run. Two test reviews, each covering three short items, used about 107,000 and 123,000 tokens.
- **More time.** The same reviews took about 36 and 91 seconds. That is fine for an email to an executive and wasteful for a quick question.
- **Upkeep.** The memory doc needs an owner. A stale fact there spreads to every agent.

## When not to build this

- Your work is mostly quick questions.
- You have one repeated task. Write one good skill instead.
- Nobody will correct the agents. Without corrections, the system never improves.

## How to tell if it is working

We don't have enough data to claim results yet. These are the measures to track:

- Share of drafts used with no edits
- Errors you caught that the critic missed
- The same correction given twice
- Time from request to usable draft

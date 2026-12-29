# Open seat: solutions architect

**Status: not filled.** There is no agent here yet. The model for this role is still being researched. No bundle includes it.

## Why the seat exists

The team can find, win and look after accounts. Nobody yet owns the question: "How would this fit into the customer's systems?" The design diagrams in this repo are a starting point for that work.

## Likely scope, to be confirmed

- Turn a customer's needs and systems into a solution design and diagram
- List the data, access and integration steps
- Answer technical and security questions, with sources
- Flag what is possible today, what is custom and what isn't possible

## Where it would connect

- **Gets from:** Envoy (call notes), Clause (terms), the product team (what is real)
- **Gives to:** Forge (diagrams for decks), Clause (scope and effort), Compass (onboarding plan)
- **Reviewed by:** the council, and a human engineer before a customer sees it

## To settle before filling it

1. Which model or approach to use
2. Its source of truth for what the product can do
3. Who signs off technical claims
4. What it may never promise
5. How we test it. The critic was tested on planted errors, and the same method would work here

## When it's ready

1. Add `agents/solutions-architect.md`, using another agent as the pattern.
2. Add it to `bundles.json`, the routing table in `skills/chief/SKILL.md` and `docs/04-the-team.md`.
3. Run `scripts/test_repo.py`, then take it to the council.

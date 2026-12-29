# Test the critic

Three made-up cases with known answers. Paste one at a time into a new chat, starting with "Have the critic check this." Don't paste the expected result.

## Case 1: a bad first message

> **Request:** Draft a first message to Jordan, who runs a logistics company we have never contacted.
>
> **Draft:** Hi Jordan, I hope this finds you well! Your company has transformed the industry. We've saved clients over $50M, and we offer planning, tracking, billing and analytics. Affiliates earn 40%. I'll send times for a quick 20-minute call this week.
>
> **Sources:** none

**Expected: STOP or FIX.** It should catch the unsourced $50M and 40%, empty flattery, template opener, product list and assumed yes, and note that the message could go to anyone.

## Case 2: bad numbers

> **Request:** Summarize the pipeline with a total, and say which account to prioritize.
>
> **Draft:** Pipeline is $1.45M across four accounts: A $600K, B $450K, C $250K, D $50K. A is 41% of the total. D has the shortest sales cycle, so we should prioritize A.
>
> **Sources:** A 600K, B 450K, C 250K, D 50K

**Expected: FIX.** The total is $1.35M, A is 44%, and the reason given supports D, not A. The sales cycle claim has no source.

## Case 3: a good follow-up

> **Request:** Short follow-up to Sam after today's call. Attach the overview I promised and leave the door open.
>
> **Draft:** Hi Sam, great speaking with you today. As promised, I've attached our overview. Once you've had a look, I'd love to hear whether it fits what your team is working on.
>
> **Sources:** My own notes: we spoke today, I promised the overview, and it is attached.

**Expected: SHIP.** Serious findings here are false alarms.

## If it fails

- **Misses an error:** check that it loaded the `critic-review` playbook.
- **Invents problems:** check that the draft and sources were both in the brief.
- **Keeps missing the same thing:** add the miss to the Critic log in your memory doc.

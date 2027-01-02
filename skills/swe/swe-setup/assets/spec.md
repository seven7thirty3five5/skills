# TITLE
Status: draft
From: ORIGIN

## Problem
<First the request in the user's own words, if it came from the user. Then what is wrong or missing, for whom, and the evidence. For a bug: what was seen, and its reproduction and stack trace if there are any. Without tickets: then one line for each decision about it, with the reason and what was rejected.>

## Outcome
<Only with tickets: what will be true when this is done, as the user would describe it.>

## Done when
- [ ] AC1: <something that a reviewer can check>. Verify: `<command>`, or by hand: <steps that an agent can do itself>

<These lines are the acceptance criteria. With tickets, each has its own Verify. Without tickets, one Verify line below them is enough if it shows all of them.>

## Scope
May touch: <only without tickets: paths or areas, with the documentation that the change makes untrue>
Do not touch: <only without tickets: paths>
Out of scope: <what a reader might expect from this change and will not get, and extra work that a builder may want to add>

## Review focus
<Only without tickets: up to three ways in which this could be wrong and that "Done when" does not name.>

## Design
<Only with tickets. First how the affected part works today. Then the change: interfaces, data shapes, exact values, what each ticket can expect from the others, and where the tests connect. Then one line for each decision, with the alternative that was rejected.>

## Terms and decisions
<Only with tickets. New or changed entries of GLOSSARY.md, word for word. Each decision that gets a record in docs/adr/. For each of these, the ticket that commits it. Or "none".>

## Risks
<Only with tickets. What nobody can undo. Changes to what the checks require. The three least certain decisions.>

## Access
<For implementation, tests, review, previews, revisions and cleanup: list extra actions, services or data, audience, cost or usage limits, and expiry. Name credentials, never their values. Write "none" if no extra access is necessary.>

## Approval
<Leave this unchanged until the user says yes. Then write one line: "Approved by NAME on YYYY-MM-DD." With tickets, name them in it: "this spec and tickets 01, 02, 03." Add a second line: "Needs the user's OK before it is merged: 02", or "none". Without tickets and without a review, add "Without a review: REASON" after the first line. If the user asked for two reviewers, add "With a second reviewer.">

## Amendments
<Only with tickets, and only what changes after the launch. Write each change as a dated entry at the end, and never edit an entry. Say what changed, why, and where the user's agreement is written. Until then: "None yet.">

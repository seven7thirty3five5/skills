---
name: to-spec
description: "Produces a spec and its tickets from decisions already made, kept on GitHub or in local files, approved by the user and handed to the build. Use for /to-spec."
compatibility: "Requires git, a terminal multiplexer whose tabs agents can open, and a project set up by /prepare-repo. With specs and tickets on GitHub, also the gh CLI signed in to GitHub."
disable-model-invocation: true
---

# To spec

Write down what was decided as one spec with its tickets, and on the user's word open the build. A run produces the spec, its tickets, an approval line, and a new tab in which the build is working.

The text that came with the invocation is the number of a spec to continue, or nothing. With nothing, write from the decisions in this conversation. If it is a number that isn't a spec, say so and stop.

Read `.scratch/workflow.md` in the project's main folder first. It says whether specs and tickets are kept on GitHub or in local files, and "Where they are kept" below says how for each.

**Prerequisites.** Check these first, and stop and say which is missing:

- Decisions to write from: in this conversation, or in the spec named. With neither, tell the user to run `/explore` first.
- A prepared project: `.scratch/workflow.md` exists. Without it, tell the user to run `/prepare-repo`.

**Done.** The spec carries an approval line, and the build is working in its own tab, or the user has the command that starts it. The build reads the spec and its tickets and nothing from this conversation, so everything it needs is in them.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met: decisions, a prepared project
- [ ] 1. Write: the spec and its tickets are written and pass the check
- [ ] 2. Approve: the user said "launch"
- [ ] 3. Launch: the approval line is written, and the build is working or the user has its command

## Rules

1. **The spec holds decisions, not code.** Keep the headings of "Formats" below as they are, because the build finds things by them.
2. **The user's "launch" starts the build, and nothing else does.** Edits they ask for are made in the spec and tickets and shown again.
3. **Start from what is there.** Read the spec and its tickets at the start of each step. A spec that already has tickets is continued from what is missing, and one that already has an approval line goes straight to step 3.

## Step 1: Write

**The spec** holds the problem, the outcome, the acceptance criteria with how each is checked, the design decisions with their reasons, what is out of scope, the risks, and what the build needs from the user. A stack trace goes in as evidence for a bug. A call tree goes in only where the flow of control changes.

**Tickets** belong to the spec, and each records which tickets must be merged before it. Each is one vertical slice that leaves the product working, sized at an hour or two of skilled work, with its own checks. Where one ticket relies on another's interface, write the same contract into both. Two tickets that touch the same code are ordered, so that they are never built side by side.

**Tickets that need the user's OK.** Propose which tickets must wait for the user's OK before they are merged: anything that can't be undone, such as a migration, deleted data or a published interface, and anything that changes a file defining the checks.

Then check your work against "Formats": every heading is present, every acceptance criterion has its Verify, every criterion is covered by a ticket, and every ticket says what blocks it and has its Verify command. Fix what fails and check again.

Done when: the spec and its tickets are written where they are kept, and that check passes.

## Step 2: Approve

Show one page: the outcome, the criteria, the tickets in order with what each delivers and which need the user's OK, what the build will need from the user, and where to read the spec. Then wait for the user.

Done when: the user said "launch".

## Step 3: Launch

1. Write the approval line into the spec, with the tickets the user confirmed need their OK.
2. Finish or stop anything still running in your tab.
3. Open the main agent on the `implement` command with the spec's number, in a new tab named `REPOSITORY-NUMBER`, with the project's main folder as its folder. `.scratch/workflow.md` gives the main agent's start command and how a command is typed to it. The command is the start command's last argument.
4. Once it is working, close your own tab. If it doesn't start, keep your tab and say why.

Opening a tab needs this session to run in a tab of a terminal multiplexer and to know how to open one there, from the multiplexer's own skill or its command's help. If it can't, do item 1 only, and give the user the command to run in a new session of the main agent in the project's main folder: `/implement NUMBER`.

Done when: the spec has its approval line, and either the new tab shows the main agent working or the user has that command.

## Where they are kept

**On GitHub.** The spec is an issue with the label `spec`. Each ticket is a sub-issue of it, and what blocks it is a blocked-by link:

    gh issue create --parent SPEC --blocked-by TICKETS_IT_COMES_AFTER

Everything is written as the user. A ticket starts with the line `Part of #SPEC.` The spec's number is the issue's number.

**In local files.** The spec is a folder under `.scratch/` in the project's main folder:

    .scratch/NUMBER-NAME/spec.md
    .scratch/NUMBER-NAME/tickets/NN-SLICE.md

`NUMBER` is one more than the highest number a folder there starts with, or 1. `NAME` is a short slug of the outcome. `NN` counts the tickets in build order from 01, and `SLICE` is a short slug of what the ticket delivers, which also names its branch. Each file starts with its title as a `#` heading. A ticket's next three lines are:

    Part of spec NUMBER.
    Status: Free to start
    Blocked by: 01, 02

`Blocked by:` says `none` for a ticket nothing blocks, and a ticket that something blocks starts with `Status: Waiting`.

## Formats

### Spec

The title names the outcome in plain words.

```markdown
## Problem
What is wrong or missing, for whom, and the evidence. For a bug, the reproduction and its stack trace.

## Outcome
What will be true when this is done, in the user's terms.

## Acceptance criteria
- [ ] AC1: <behaviour someone can observe>. Verify: `<command>`, or by hand: <steps>

## Out of scope
What a reader might expect this to do that it won't.

## Design
How the affected part works today. The change: interfaces, data shapes, exact values, the contracts between tickets, where tests attach. Each decision in a line, with the alternative that was turned down.

## Risks
What can't be undone. Check-defining files that must change. The three least certain decisions.

## Access
Credentials and services by name, scope and host, or "none". Never values.

## Approval
Empty until the user says "launch". Then two lines:
Approved by <the user> on <YYYY-MM-DD>: this spec and tickets <a>, <b>, <c>.
Needs the user's OK before it is merged: <b>, or "none".

## Amendments
Dated entries, added at the end and never edited: what changed, why, and where the user's agreement is recorded.
```

### Ticket

Write the title as the Conventional Commit its work will be merged as, for example `feat(auth): rotate refresh tokens`.

```markdown
## Goal
One or two sentences: the slice of behaviour this delivers.

## Covers
AC2, AC3

## Done when
- [ ] <something a reviewer can check>

Verify: `<one command that shows the whole ticket working>`

## Interfaces
Consumes: <what it relies on from earlier tickets or existing code>
Produces: <what later tickets rely on: signature, schema, exact value>

## Scope
May touch: <paths or areas>
Do not touch: <paths>
Out of scope: <the tempting extras>

## Review focus
Up to five ways this could be wrong that "Done when" doesn't spell out, each with the test that would catch it.

## Access
The names it needs from the spec's list, or "none".
```

A fix ticket opened during a build uses the same format, and says in its Goal which failure it fixes.

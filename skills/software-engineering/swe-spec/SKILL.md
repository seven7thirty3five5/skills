---
name: swe-spec
description: "Produces a spec and its tickets, or one single issue for one change, from decisions already made, approved by the user and handed to the build. Use for /swe-spec."
compatibility: "Requires git, a terminal multiplexer whose tabs agents can open, and a project set up by /swe-setup, with whatever its issue tracker needs."
disable-model-invocation: true
---

# To spec

Write down what was decided as one spec with its tickets, or as a single issue when it all comes to one change, and on the user's word open the build. A run produces the spec and its tickets, or the issue, approved and in the state `ready-for-agent`, and a new tab in which the build is working.

The text that came with the invocation is the number of a spec or a single issue to continue, or nothing. With nothing, write from the decisions in this conversation. If it is a number that is neither, say so and stop.

Read `docs/agents/issue-tracker.md` in the project first, the tracker notes: it says how specs, tickets and single issues are published, read and changed in this project, and what each state means.

**Prerequisites.** Check these first, and stop and say which is missing:

- Decisions to write from: in this conversation, or in the spec or issue named. With neither, tell the user to run `/swe-explore` first.
- A prepared project: `.scratch/workflow.md` exists in its main folder, and so does `docs/agents/issue-tracker.md`. Without them, tell the user to run `/swe-setup`.

**Done.** The spec or the single issue carries an approval line and is `ready-for-agent`, and the build is working in its own tab, or the user has the command that starts it. The build reads what you wrote and nothing from this conversation, so everything it needs is in there.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met: decisions, a prepared project
- [ ] 1. Write: the spec and its tickets, or the single issue, are published and pass the check
- [ ] 2. Approve: the user said "launch"
- [ ] 3. Launch: the approval line is written and the state is `ready-for-agent`, and the build is working and this tab closed, or the user has its command

## Rules

1. **The spec holds decisions, not code.** Keep the headings of "Formats" below as they are, because the build finds things by them.
2. **The user's "launch" starts the build, and nothing else does.** Edits they ask for are made in the spec and tickets and shown again.
3. **Start from what is there.** Read the spec and its tickets at the start of each step. A spec that already has tickets is continued from what is missing, and one that is already `ready-for-agent` goes straight to step 3. One that has build notes, or is in `needs-a-human`, belongs to its build: say so, and stop.
4. **One change is a single issue, not a spec.** A spec costs a branch of its own, a final check and a retro. A bug fix, or a change that one builder makes and one reviewer reads whole, doesn't need them.

## Step 1: Write

Publish what you write here as the tracker notes say, in the state `draft`. Where they have the user see a text before it is published, keep it in files under `.scratch/drafts/` instead, check it there, show those in step 2, and publish on the user's yes. A "launch" is that yes too. If the decisions started from an issue that is already in `draft`, write over that one instead of publishing beside it, and keep the user's own words in its problem: it keeps its number, as the single issue or as the spec. An issue that carries no state is somebody's: leave it as it is, and name it in the problem.

**A single issue or a spec.** First estimate the whole change in changed lines without the tests. Write a single issue when the decisions come to one change: one builder can make it and one reviewer can read it whole, which is up to about 500 of those lines, and no other piece of work waits on it. It holds the problem, what done means with the command that shows it, the scope, and what the build needs from the user. Write nothing else in this step, check it against "Formats", and go to step 2. Anything bigger is a spec with tickets:

**The spec** holds the problem, the outcome, the acceptance criteria with how each is checked, the design decisions with their reasons, what is out of scope, the risks, and what the build needs from the user. A stack trace goes in as evidence for a bug. A call tree goes in only where the flow of control changes. Give each criterion a Verify that shows the behaviour from outside where one command can: run the built thing and say what it prints. A Verify that only names the tests leaves the final check running again what the builders wrote.

**Tickets** belong to the spec, and each records which tickets must be merged before it. Each is one vertical slice that leaves the product working, with its own checks, and no bigger than a single issue. Make as few as that allows: a ticket costs a review, a merge and a check, four or five minutes in trials however small it was, and one agent built a thousand lines with their tests in under six. Split further only where the pieces can be built side by side. Two tickets that touch the same code, tests or documentation are ordered, so that they are never built side by side, so if together they stay inside that size, they are one ticket. A ticket asserts nothing about what a later ticket builds, or that ticket has to undo its tests. A spec that comes to one ticket is a single issue. Where one ticket relies on another's interface, write the same contract into both.

**Real checks first.** If `.scratch/workflow.md` calls the check command provisional, the first ticket, or the single issue, also brings the real checks and extends that command to run them.

**Tickets that need the user's OK.** Propose which tickets must wait for the user's OK before they are merged: anything that can't be undone, such as a migration, deleted data or a published interface, and anything that changes what the checks require: the check command, a lint or type rule, which tests run, a CI workflow. Adding a dependency, a script or an entry point to a file that also holds check settings doesn't count. Each such ticket stops the build until the user answers, so propose only the ones that need it.

Then check your work against "Formats": every heading is present, every acceptance criterion has its Verify, every criterion is covered by a ticket, and every ticket says what blocks it and has its Verify command. Check the sizes as well: a ticket and one that blocks it, which together fit one ticket's size, are one ticket, and a spec left with one ticket is a single issue. Fix what fails and check again.

Done when: the spec and its tickets, or the single issue, are published in the state `draft`, or wait as files for the user's yes, and that check passes.

## Step 2: Approve

Show one page: the outcome, the criteria, the tickets in order with what each delivers, its estimated size and which need the user's OK, what the build will need from the user, and where to read the spec. For a single issue, show the issue itself. What isn't published yet is shown in full, word for word, with a line saying that anyone can read it once it is. Then wait for the user.

Done when: the user said "launch", and what waited as files is published and the files removed.

## Step 3: Launch

1. Write the approval line into the spec, with the tickets the user confirmed need their OK, or into the single issue. In the same step, set the spec, or the single issue, to `ready-for-agent`.
2. Finish or stop anything still running in your tab.
3. Open the main agent on the `swe-implement` command with the spec's or the issue's number, in a new tab named `REPOSITORY-NUMBER` in lower case, with the project's main folder as its folder. `.scratch/workflow.md` gives the main agent's start command and how a command is typed to it. The command is the start command's last argument.
4. Once it is working, close your own tab, as the last thing you do: the user goes on in the build's tab, so no report follows the launch. If it doesn't start, keep your tab and say why.

Opening a tab needs this session to run in a tab of a terminal multiplexer and to know how to open one there, from the multiplexer's own skill or its command's help. Which multiplexer it is, is not for guessing: this session has a skill for each one it can use, and each says how a program finds out that it runs inside it. Check each of them before you say there is none. If it can't, do item 1 only, and give the user the command to run in a new session of the main agent in the project's main folder: `/swe-implement NUMBER`.

Done when: the spec or the single issue has its approval line, it is `ready-for-agent`, and either the new tab shows the main agent working and closing your own tab is all that is left, or the user has that command.

## Formats

### Spec

The title names the outcome in plain words.

```markdown
## Problem
What is wrong or missing, for whom, and the evidence. For a bug, the reproduction and its stack trace.

## Outcome
What will be true when this is done, in the user's terms.

## Acceptance criteria
- [ ] AC1: <behaviour someone can observe>. Verify: `<command>`, or by hand: <steps an agent can carry out itself>

## Out of scope
What a reader might expect this to do that it won't.

## Design
How the affected part works today. The change: interfaces, data shapes, exact values, the contracts between tickets, where tests attach. Each decision in a line, with the alternative that was turned down.

## Risks
What can't be undone. Changes to what the checks require. The three least certain decisions.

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
May touch: <paths or areas, with the documentation the change makes untrue>
Do not touch: <paths>
Out of scope: <the tempting extras>

## Review focus
Up to five ways this could be wrong that "Done when" doesn't spell out, each with the test that would catch it.

## Access
The names it needs from the spec's list, or "none".
```

A fix ticket opened during a build uses the same format, and says in its Goal which failure it fixes.

### Single issue

Write the title as the Conventional Commit its work will be merged as, for example `fix(export): keep the header row`.

```markdown
## Problem
What is wrong or missing, and the evidence. For a bug, the reproduction and its stack trace.

## Done when
- [ ] <something a reviewer can check>

Verify: `<one command that shows it working>`

## Scope
May touch: <paths or areas, with the documentation the change makes untrue>
Do not touch: <paths>
Out of scope: <the tempting extras>

## Review focus
Up to three ways this could be wrong that "Done when" doesn't spell out.

## Access
Credentials and services by name, scope and host, or "none". Never values.

## Approval
Empty until the user says "launch". Then one line:
Approved by <the user> on <YYYY-MM-DD>.
```

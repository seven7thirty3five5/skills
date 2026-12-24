---
name: swe-spec
description: "Produces a spec and its tickets, or one single issue for one change, from decisions already made, approved by the user and handed to the build. Use for /swe-spec."
compatibility: "Requires git, a terminal multiplexer whose tabs agents can open, and a project set up by /swe-setup."
disable-model-invocation: true
---

# To spec

Write down what was decided as one spec with its tickets, or as a single issue when it all comes to one change, and on the user's word open the build. A run produces the spec and its tickets, or the issue, approved and in the state `ready-for-agent`, and a new tab in which the build is working.

The text that came with the invocation is the number of a spec or a single issue to write or to continue, or nothing. An exploration comes here in its own session with the number of its draft, whose list, `## Decisions`, holds what was decided. With nothing, write from the decisions in this conversation, and if there are none, ask which of the drafts that `record.py list` shows is meant. If it is a number that is neither, say so and stop.

Read `.workflow/tracker.md` in the project's main folder first, the tracker notes: it says how specs, tickets and single issues are written, read and changed, and what each state means.

**Prerequisites.** Check these first:

- A prepared project: `.workflow/settings.md` and `.workflow/tracker.md` exist in its main folder. Without them, ask the user to run `/swe-setup` in another tab and to say when it is done. Hand nothing over: the decisions are in this conversation alone.
- Decisions to write from: in this conversation, or in the spec or issue named. If there are none, or that draft's list still has an open one that changes what gets built, hand `/swe-explore` over with the number, or with what the user said, as the tracker notes say under "The next command". If all that is open is a few small questions about one small change, ask them here instead, each with your recommendation. The cause of a bug is no open decision: its builder finds it.

**Done.** The spec or the single issue carries an approval line and is `ready-for-agent`, and the build is working in its own tab, or the user has the command that starts it. The build reads what you wrote and nothing from this conversation, so everything it needs is in there.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met: decisions, a prepared project
- [ ] 1. Write: the spec and its tickets, or the single issue, are written and pass the check
- [ ] 2. Approve: the user said "launch"
- [ ] 3. Launch: the approval line is written and the state is `ready-for-agent`, and the build is working and this tab closed, or the user has its command

## Rules

1. **The spec holds decisions, not code.** Keep the headings of the templates as they are, because the build finds things by them.
2. **The user's "launch" starts the build, and nothing else does.** Edits they ask for are made in the spec and tickets and shown again.
3. **Start from what is there.** Read the spec and its tickets at the start of each step. A spec that already has tickets is continued from what is missing, and one that is already `ready-for-agent` goes straight to step 3. One that has build notes, or is in `needs-a-human`, belongs to its build: say so, and stop.
4. **One change is a single issue, not a spec.** A spec costs a branch of its own, a final check and a retro. A bug fix, or a change that one builder makes and one reviewer reads whole, doesn't need them.

## Step 1: Write

Make each file with `record.py`, as the tracker notes say, and fill in what its template asks for. It starts in the state `draft`. If the decisions started from something that is already in `draft` there, as those of an exploration do, write over it instead of beside it, any tickets it has included, and keep the user's own words in its problem: it keeps its number, as the single issue or as the spec. Its list, `## Decisions`, stays at the end until you have checked your work. If they started from an issue on the git host, name it as the tracker notes say, and leave it as it is.

The helpers' reports and reproductions are in its `evidence/`: name each where the text relies on it. If it has no `sessions.md` yet, copy that from its template, and give it the rows that the tracker notes say.

**A single issue or a spec.** First estimate the whole change in changed lines without the tests. Write a single issue when the decisions come to one change: one builder can make it and one reviewer can read it whole, which is up to about 500 of those lines, and no other piece of work waits on it. It holds the problem, with what was decided about it and why, what done means with the command that shows it, the scope, and what the build needs from the user. Write nothing else in this step, check it as the end of this step says, and go to step 2. Anything bigger is a spec with tickets:

**The spec** holds the problem, the outcome, the acceptance criteria with how each is checked, the design decisions with their reasons, what is out of scope, the risks, and what the build needs from the user. A stack trace goes in as evidence for a bug. A call tree goes in only where the flow of control changes. Give each criterion a Verify that shows the behaviour from outside where one command can: run the built thing and say what it prints. A Verify that only names the tests leaves the final check running again what the builders wrote.

**Tickets** belong to the spec, and each records which tickets must be merged before it. Each is one vertical slice that leaves the product working, with its own checks, and no bigger than a single issue. Make as few as that allows: a ticket costs a review, a merge and a check, four or five minutes in trials however small it was, and one agent built a thousand lines with their tests in under six. Split further only where the pieces can be built side by side. Two tickets that touch the same code, tests or documentation are ordered, so that they are never built side by side, so if together they stay inside that size, they are one ticket. A ticket asserts nothing about what a later ticket builds, or that ticket has to undo its tests. A spec that comes to one ticket is a single issue. Where one ticket relies on another's interface, write the same contract into both.

**Real checks first.** If `.workflow/settings.md` calls the check command provisional, the first ticket, or the single issue, also brings the real checks and extends that command to run them.

**Terms and decisions.** The spec stays private, so what everybody who works on the code has to know goes into two files that are committed. The spec holds their text word for word and names the ticket that commits it, whose scope names the file, so that the user sees it now and again in the pull request. A single issue has it in its "Done when". Most work needs neither: say "none".

- `GLOSSARY.md` holds the words this project uses for its own things: a term, what it means here in a line or two, and which other words not to use for it. Nothing in it is about how something is built, and a word that means what it means everywhere stays out. The first term makes the file.
- `docs/adr/` holds one short file for a decision that is all three of these: hard to undo, surprising to someone who wasn't there, and taken over a real alternative. It says what was decided, why, what was turned down and what follows from it, in under a page. The form of a file or of data that users will keep is one of these when another form was turned down. Its name is `YYYY-MM-DD-SLUG.md`, unless the project names them another way already. A decision that no longer holds gets a new file, and the old one a line that names it.

**Tickets that need the user's OK.** Propose which tickets must wait for the user's OK before they are merged: anything that can't be undone, such as a migration, deleted data or a published interface, and anything that changes what the checks require: the check command, a lint or type rule, which tests run, a CI workflow. Adding a dependency, a script or an entry point to a file that also holds check settings doesn't count. Each such ticket stops the build until the user answers, so propose only the ones that need it.

Then check your work. Run `record.py check` on it. No text of a template is left, apart from the Approval's. Every acceptance criterion has its Verify, every criterion is covered by a ticket, and every ticket says what blocks it and has its Verify command. Check the sizes as well: a ticket and one that blocks it, which together fit one ticket's size, are one ticket, and a spec left with one ticket is a single issue. Fix what fails and check again. Last, go through the draft's list point by point: once the text and its tickets say all of it, take the list out and save.

Done when: the spec and its tickets, or the single issue, are written in the state `draft`, and that check passes.

## Step 2: Approve

Show one page: the outcome, the criteria, the text of every term and decision that will be committed, the tickets in order with what each delivers, its estimated size and which need the user's OK, what the build will need from the user, and where to read the spec. For a single issue, show the issue itself. Then wait for the user.

Done when: the user said "launch".

## Step 3: Launch

1. Write the approval line into the spec, with the tickets the user confirmed need their OK, or into the single issue. In the same step, set the spec, or the single issue, to `ready-for-agent`.
2. Finish or stop anything you started that is still running.
3. Open the main agent on `/swe-implement NUMBER`, with the spec's or the issue's number, in a new tab named `REPOSITORY-NUMBER` in lower case, with the project's main folder as its folder. The tracker notes say how, under "Open the main agent". Their "launch" was the yes for this too, so ask nothing more.
4. Once you have seen that the skill runs there, as they say, close your own pane, and no other in that tab, as the last thing you do: the user goes on in the build's tab, so no report follows the launch. If it doesn't start, keep your tab and say why.

Opening a tab needs this session to run in a tab of a terminal multiplexer. Load the `multiplex` skill for it: it says how to tell which one, and how to open a tab there. Without that skill, use the multiplexer's own. Never say there is none from a guess. If there is none, do item 1 only, and give the user the command to type into a new session of the main agent in the project's main folder: `/swe-implement NUMBER`, in the form that `.workflow/settings.md` gives.

Done when: the spec or the single issue has its approval line, it is `ready-for-agent`, and either the new tab shows the main agent working and closing your own tab is all that is left, or the user has that command.

## Titles

The title of a spec names the outcome in plain words. The title of a ticket or a single issue is the Conventional Commit its work will be merged as, such as `feat(auth): rotate refresh tokens`. A slug is two to four words of it.

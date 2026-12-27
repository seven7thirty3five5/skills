# Software engineering

A workflow that takes a piece of work from a rough idea to merged code, then improves itself from what happened. I talk to one agent, [Pi](https://pi.dev). It makes a clear small change by itself. For everything else it starts other vendors' coding agents in terminal panes to its right, and they do the building and the reviewing.

> **Status, 2026-12-26: tried on more than forty live builds, none of them on a real git host.** Three tasks from SWE-bench Verified were resolved and a fourth was not, and two projects were built from an idea to merged code. With one pull request at the end, as it is now, twenty-four builds went from a request to the merge: twelve with Claude Code as the main agent, three with Pi on OpenAI's cheapest model, and nine with Pi on GPT-6.2 Sol, the model I use. A plain repository on the same machine stood in for the git host. About 550 small tests tried each command on its own or a few in a row. Five things are new since 26 December, and each has run live with Pi on GPT-6.2 Sol: bringing a feature over from another project, a setup that keeps an existing project's ways, a second reviewer, up to six agents in one tab, and a record that is kept outside the project. The last one has run in two builds, each of a single issue. Nothing has gone to GitHub or GitLab yet. See [What has been tried](#what-has-been-tried).

| Command | I run it when | It ends with |
| --- | --- | --- |
| `swe` | I start a piece of work, or come back to one that stopped | A new session working on it. It first sees that nothing is in the middle: unfinished work is carried on, paused or wiped, on my word. An abort wipes a build and starts me afresh. Of a new request it says what will be true when it is done, and which steps it takes. A clear small change then starts at once. For anything else it asks me once |
| `swe-setup` | Once per project, new or old, and again when these skills have changed | On the first project, one settings file for the machine: which agent does which job, each of them tried, and where these skills and the agents' sessions are. For each project, a folder `~/agents/workflow/<repo>` with the check command, where issues come from, and all that keeps the folder in order. On the project's git host, an account for the agents and the merge rules, and a pull request for me with a CI workflow, `CODEOWNERS`, a few lines in `AGENTS.md`, and a script for the checks where there was none. Then what I came with is started |
| `swe-explore` | Something is still open, I want what another open-source project has, or the work is too big for one reviewer: `swe` opens it. I can type it myself with an idea, a problem or a draft that waits for me | A spec with its tickets, or one single issue when it all comes to one change, from decisions that are saved as I make them. On my word to launch, the build in its place |
| `swe-implement` | A spec or an issue is `ready-for-agent`: my yes or my "launch" opens it. With a change typed in words it does what `swe` does | One branch for me to merge, reviewed unless I dropped the review |
| `swe-retro` | A spec is merged: the build opens it by itself. After about ten smaller changes I am offered one over all of them. I run it when a bug got through | Proposed changes to checks, instructions and skills, which I pick from, and the first of them offered as the next build |

**I don't have to know what comes next.** Every command offers the next one when it is finished, and starts it on my yes in a new session. Only the retro after a spec starts without asking. When one stopped half-way, or I don't know where I am, `swe` finds the work and carries it on.

It assumes two things: my agents run in a terminal multiplexer, so one agent can open a pane and start another, and the project has a git host, where I am an admin. Today the multiplexer is Herdr or Rex. About vendors it assumes nothing: no job depends on one vendor's sub-agents, hooks or plan mode, and any vendor's agent can do any job except the main agent's, which stays Pi. That is the reason to use this instead of one vendor's desktop app.

## One line of steps

There are no paths to choose between. Every piece of work goes along the same line, and each step has a rule of its own that says whether it runs:

| Step | It runs | Who does it |
| --- | --- | --- |
| Talk | When a choice is open that changes what gets built, nothing settles it, and I couldn't simply judge it from a first version | `swe-explore`, with me |
| Write it down | After a talk and before a review: there has to be something that the result is held against | `swe-explore`, or `swe` for one clear change |
| Build, and run the checks | Always | One agent alone, which is Pi. With something written down, a builder under `swe-implement` |
| Review by another vendor's agent | When a fault would be costly or hard to undo, and neither the checks nor my own look at the result would show it | `swe-implement` |
| Tickets, and a final check of the whole | When the work is too big for one reviewer to read whole, which is about 500 lines | `swe-explore` cuts them, `swe-implement` builds and checks them |
| Merge | Always, on my word | Me on the git host, or the agent that worked alone, when I say "merge" |
| Look back | After a spec, after about ten smaller changes, and when a bug got through | `swe-retro` |

**A review** is for a change to how sign-in, permissions or money are handled, to personal or stored data, to what gets deleted, to what happens when two things run at once, to a name or a format that people type or other programs read, for a new major version of something the product runs on, and for more new logic than I will read, about 300 lines. So a small change can need one: five lines about who may delete something do, and a new column in a report doesn't. The rule is for a single change. Every ticket of a spec is reviewed, and so is every change that comes out of a retro, because all later agents work by it.

What that comes to:

| I type | What happens |
| --- | --- |
| "the weekly list should show the week number" | `swe` says what will be there and starts Pi on it without a question. Pi builds it, shows me, and I say "merge" |
| "the export takes forever", or a bug whose cause nobody knows | The same. Whoever builds the fix finds the cause, and stops with a question when it can't bring the fault about |
| "make the start page nicer" | The same: one version is built and shown, and I say what to change |
| "charge whole euros" | It touches money. `swe` writes down what will be true, asks me once, and on my yes a builder and a reviewer from another vendor work on it. One pull request comes to me |
| "people should book a room themselves" | Too much is open. On my yes `swe-explore` asks up to four questions at a time, each with its recommendation, then shows the decisions and writes them up. My "launch" starts the build, and it is the only yes after the last question |
| "I want to set the options once in my shell, the way flask does it" | What comes from another project is always talked through. An agent reads the original and reports its licence and how it behaves, I say what should be different here, and the issue names where it came from |

**My answer changes the steps.** I can add a talk or a review, or drop one. When `swe` would advise me against something it says so once, also when I wrote to just do it, and then what I answer holds.

I start at `swe`, and come back to it to pick up work that stopped. I can still type any command myself when I know where I am.

## Words used here

| Word | What it means |
| --- | --- |
| Spec | What will be built, and how I will know it works |
| Ticket | One slice of a spec, built by one agent and small enough for one reviewer to read whole |
| Single issue | One change that is written down, because it was talked through, gets a review or came out of a retro, and that needs no spec |
| One agent alone | The main agent, when it makes one change by itself from the request to the merge. The change has no folder in the record, unless it was kept there for later first. Its branch is `small/…` |
| The record | The specs, tickets, notes and reviews of this workflow: files in `~/agents/workflow/<repo>`, outside the project |
| Tracker notes | `tracker.md` in that folder. It says where each part of the record is, what each state means, what an agent in a worktree gets, and how finished work is handed over |
| State | Whose move a spec or a single issue is: `draft` until I approve it, `ready-for-agent` while the next step is an agent's, `needs-a-human` while it is mine. After that it is closed or dropped. A ticket has no state |
| Ready | In the state `ready-for-agent`, which a spec or single issue gets on my word. `swe-implement` starts on nothing else |
| In the middle | A build that was started and is neither merged nor wiped, a retro that stopped part-way, a pull request or a small change that waits for my review or merge, or a worktree, branch or pane that a session left behind. `swe` asks about these before anything new starts |
| Wipe | Take a build back to a draft, which is what an abort does: its panes, worktrees, branches and pull request go, its notes and reviews stay only in the record's history, the spec waits for my launch again, and a fresh session takes what I want instead |
| Pause | Stop a build and keep everything it made: its panes are closed, and its worktrees, its branches and the record stay, so that it can be carried on later |
| Decisions | A list at the end of a draft that is being explored: what is decided and why, and what is still open. It is saved after each of my answers |
| Helper | Another agent that an exploration starts for one question: a researcher, a debugger, a prototyper, or a porter, which reads a feature of another project that I want here. It works in a throwaway worktree and leaves a report |
| Main agent | The agent I talk to, which is Pi. A project has one at a time, on the left of its tab |
| Machine's settings | `~/.config/swe/settings.md`, one file for all my projects: which agent does which job and how each is started |
| Orchestrator | The main agent while it runs `swe-implement`. It starts and follows the other agents and writes no code |
| Builder, reviewer, final checker | The three jobs other agents do. A second reviewer is a fourth, which nobody has until I say so |
| Verdict | A reviewer's result: `pass`, `changes`, or `unverified` when it couldn't run something the ticket has to show |
| The spec's branch | The branch that finished tickets are merged into. I merge it into the default branch |
| Check command | The one command that runs everything a change must pass |
| Whole check | The same command, unless all of it takes more than about two minutes. Then the check command is a quicker part of it, which every ticket runs, and the whole check runs once on the finished work and in CI |
| Look back | A retro over everything that was merged since the last one, with a review or without |
| Build notes | The orchestrator's notes in the record. A new session reads them and carries on |
| Wake-up loop | A script in a tab of its own, one per build. It watches the agents' panes and tells the orchestrator when one stops. Nothing else types into the orchestrator's pane, except `swe` on my yes, when a build stands still |

## The flow

```mermaid
flowchart TD
    idea(["A request, or work that stopped"]) --> pick["swe: sees that nothing is in the middle, says what will be true when it is done, and answers the rule of each step"]
    pick -- "the work needs a record, and the project isn't set up" --> setup["swe-setup, once per project: the check command, the git host, and each agent tried"]
    setup -- "with the request it was given" --> pick
    pick -- "clear, and nothing risky in it: no question" --> alone["One agent alone: Pi builds it, proves it and shows it to me"]
    pick -- "a talk, a review or an objection" --> once{"I answer once"}
    pick -- "an approved number, or a build whose session is gone" --> build
    once -- "one risky change, now written down, also when I drop its review" --> build
    once -- "something is open, or it is too big for one reviewer" --> explore["swe-explore: up to four questions at a time, each decision saved, and a researcher, a debugger, a prototyper or a porter when a question needs one"]
    once -- "there was only an objection, or I drop the talk" --> alone
    alone --> shown{"I look at it"}
    shown -- "a change" --> alone
    shown -- "review: written down first" --> build
    shown -- "merge: exactly what I was shown" --> next
    explore -- "nothing is open, or I say: write it up" --> written["Still swe-explore: shows the decisions, and writes the spec and its tickets, or one single issue"]
    written --> launch{"I say launch"}
    launch -- "edit" --> written
    launch -- "launch: a fresh Pi takes this one's place" --> build["swe-implement: Pi orchestrates"]
    build --> ticket["Builder: one ticket or the single issue, one worktree, one branch"]
    ticket --> review["Reviewer from another vendor, and a second one beside it if I set one: two reviews at most"]
    ticket -- "a single issue whose review I dropped" --> merge
    review -- "changes" --> ticket
    review -- "something only I can decide" --> wait{"I answer"}
    wait --> ticket
    review -- "pass" --> merged["The orchestrator merges it into the spec's branch"]
    review -- "pass, on a single issue" --> merge
    merged -- "the spec's branch fails its checks: a fix ticket" --> ticket
    merged --> more{"Tickets left?"}
    more -- "yes" --> ticket
    more -- "no" --> final["Final check by a vendor that built none of it: every acceptance criterion and the whole check run, the whole change read"]
    final -- "fails: a fix ticket, then a fresh final check" --> ticket
    final -- "fails twice: handed over with the failures shown" --> merge
    final -- "passes" --> merge{"I review and merge"}
    merge -- "I ask for changes" --> ticket
    merge -- "merged, after a spec" --> retro["swe-retro: scores the last one, proposes changes"]
    merge -- "merged, after a single issue" --> next{"What waits?"}
    retro --> choose{"I pick"}
    choose -- "each accepted change is an issue, and the first is offered" --> build
    next -- "another piece, taken up where it stands, on my word" --> pick
    next -- "about ten merged since the last retro, on my word" --> retro
    next -- "nothing" --> done(["swe takes the next request"])
```

## Who does what

`swe-setup` writes one settings file for the machine, `~/.config/swe/settings.md`. It is the only place that names an agent, its command or its model. To change who does what, in every project at once, I edit that file. A project whose agents should differ names a file of its own in the last line of its own `settings.md`. Test runs with several builds at once can use a cheaper model for Pi: `swe-eval` asks which. These are the defaults:

| Job | Agent | Vendor |
| --- | --- | --- |
| Main agent: talks with me, makes a clear small change alone, and is the orchestrator of a build | Pi, on GPT-6.2 Sol | OpenAI, for its model |
| Builder | Claude Code, on Opus 5.6 | Anthropic |
| Reviewer, and stand-in when another agent is out of usage | Codex, on GPT-6.2 Sol | OpenAI |
| Second reviewer | none, until I name one | |
| Final checker | Antigravity, on Gemini 4 Neon | Google |

Three rules decide who may do a job:

1. A reviewer and the final checker come from a different vendor than every agent that wrote the code they check. That counts the main agent, when I ask for a review of what it made alone.
2. The session that wrote a spec doesn't build it, and a session that reviews did neither.
3. The builders of one spec never come from every vendor in the table, the main agent's row aside: one vendor is left for the final check.

If the rules can't be met, the build starts nothing and tells me. The one exception is an agent that is out of usage and whose screen says when it comes back: the job waits for that time and starts by itself.

When a job's agent is out of usage or can't start, the stand-in takes the job. When the stand-in is the one that is out, another agent from the table takes it, the main agent aside, as long as the three rules still hold, and the orchestrator says so when it hands over.

**A second reviewer is mine to ask for.** I name one in that file for every review, or ask for one when I approve a single piece of work. It comes from a vendor that is neither the builder's nor the reviewer's, which with these defaults is the final checker's. Both look at the same commit at the same time, and neither hears what the other found before both are done. The two count as one review: it passes when neither asks for a change and nothing is left that neither could run. If one of them can't work, the other does its part as well, and the hand-over says so.

## Where specs and tickets are kept

In `~/agents/workflow/<repo>`, outside the project. `<repo>` is the name of the project's main folder, as in the path of a worktree. The folder is the same for every project, whatever its git host:

```
~/agents/workflow/shop/
├── settings.md               the check command, where issues come from, the git host
├── tracker.md                how this folder works
├── for-agents.md             the part of that which an agent in a worktree reads
├── record.py                 makes, lists, checks, saves and closes pieces of work
├── templates/                what each file starts from
├── retros/                   retros over more than one piece of work
├── 45-csv-export/            a spec
│   ├── spec.md
│   ├── from-issue-123.md     the issue on the git host it came from, if any
│   ├── evidence/             reports, reproductions, screenshots: all that isn't one of these files
│   ├── build-notes.md
│   ├── sessions.md           every agent session that worked on it, by its ID
│   ├── tickets/
│   │   └── 01-export-button/
│   │       ├── ticket.md
│   │       ├── notes.md      the builder's
│   │       ├── review-1.md   the reviewer's
│   │       ├── second-review-1.md  a second reviewer's, where there is one
│   │       ├── answer-1.md   the builder's, to that review
│   │       └── review-2.md
│   ├── rebase-1/             a rebase with conflicts, and its reviews
│   ├── final-check-1.md
│   ├── pull-request.md
│   └── retro.md
├── 52-keep-header-row/       a single issue: one folder with the files of a ticket
└── closed/                   what is merged or dropped
```

- **These are all the files there are.** Each has a template or a first line that it must have, and `record.py check` names what doesn't belong and what is missing. Only a review or a final check that was cut off is kept beside them, as `unfinished-…`.
- **`record.py list` says what is open,** and of a draft whether it is an idea kept in my words, being explored, or written up. Nothing is marked as the current spec: several can be under way, each command takes a number, and a mark would be wrong after the first crash.
- **A number is given out once.** Taking the highest number and adding one is not enough: when thirty sessions did that at the same moment, they got two different numbers. The script takes a number by making a folder with that name, which only one of them can do, and the same test then gave thirty.
- **A name is the outcome in two to four words,** `45-csv-export`, and the branch has the same. A finished piece moves to `closed/` and is never deleted: the next retro reads it, and its number is never used again.
- **A piece of work names its sessions.** `sessions.md` lists each with its ID, from the exploration to the merge, so that the retro can look up times and tokens and open the one that matters. The worktree alone finds a builder's, but all of Pi's run in the main folder, and a build that was wiped and launched again uses the same worktrees twice.
- **One agent writes each file,** and no review is written over. A `Status:` line at the top of a spec, an issue or a ticket says where it stands.
- **Across worktrees.** There is one record, and never several versions of it. The orchestrator copies the files an agent needs into a `.workflow/` in that agent's worktree, which git ignores, and brings back what it wrote when its turn has ended. To let every agent use the one folder would be simpler, but agents ask questions or are refused when they reach outside their worktree.
- **It has a history.** The folder is a small git repository of its own. It keeps every earlier text and the timeline of each piece of work. It is on one machine only, unless I give it a private repository as a remote: then every command pushes there.
- **Nothing in the project shows it.** Only the copies in the worktrees need a line in `.git/info/exclude`, which is never committed. When I delete the project and clone it again, `record.py` puts that line back. Code, commits and pull requests name none of it.
- **Two projects can't have the same folder name,** because records, worktrees and panes all go by it. The setup stops at the second one, and so does `record.py`. When I rename a project or clone it a second time, `/swe` notices that its record has another name. After a rename, the setup gives the folders of its record and its worktrees the new name.

**The git host does two things and no more.** Work can start from an issue there: I name `#123`, its text and its comments are copied in as evidence, and the pull request closes it. When issues live in another tracker, such as Linear, setup writes that down, and they are read from there instead. And a finished build goes there as one pull request, which I read, comment on and merge, from the phone too. A change by one agent alone goes there the same way where the project takes its changes by pull request. The workflow puts no label there, and by itself writes no issue and only one kind of comment: when I want a review of a small change, its own pull request is closed with a line that says why. A plain number is always a spec or an issue in the record, and `#123` is always the host's. CI runs once, on the finished branch, and a failure there becomes a fix ticket.

What holds the merge back from everyone but me depends on the host. `swe-setup` works it out and reports it:

| | An approval of mine can be required | Who may merge can be limited |
| --- | --- | --- |
| GitHub | On public repositories and paid plans | To an admin, with a stricter rule, on the same |
| GitLab | On paid plans | To a role, on every plan. The agents' account gets a role that can't merge |
| Bitbucket and others | Not looked up yet: setup reads the host's documentation | |

Worktrees are at `~/agents/worktrees/<repo>/<spec or issue number>/<slice>`, away from the project. Spec 45 with a ticket that adds an export button gives `45/export-button` for its builder, `45/export-button-review` for its reviewer, `45/export-button-second-review` for a second one, and `45/final` for the spec's branch and the final check. A ticket's branch is named for its slice alone, `export-button`. The spec's branch is `spec/45-csv-export`. A single issue uses branch `issue/52-<slug>` and worktrees `52/build` and `52/review`. An exploration's helper uses `explore-<slug>/1`. A change by one agent alone is on `small/<slug>` in the main folder, or in a worktree when I have work of my own there. While the main folder is on that branch, what I edit there counts as part of the change. My words are saved with that branch, in git's own description of it.

Clones of projects that I want something from are laid out the same way, at `~/agents/references/<repo>/<project>`. The setup asks for them, and I can add one at any time, by naming it in an exploration or with `git clone`. They are there to be read, so the workflow takes the write permission off each one (`chmod -R a-w`). An agent can still search it and read its history, and an edit, a checkout, a commit or a pull fails. An agent could give itself the permission back, so this stops a slip and not an intent. To update, move or delete a clone I run `chmod -R u+w` on it first.

So everything that the agents make or read outside a project is in one folder, `~/agents`. Its three parts need different care. The records in `workflow` exist only there, and the other two can be made again. A tool that has to be told which projects' settings it may run, such as mise, should trust `~/agents/worktrees` and not all of `~/agents`, because `references` holds other people's code.

### What everyone sees

Because the specs are private, what everybody who works on the code has to know goes into the project itself, through the same pull request as the change it belongs to:

- **`AGENTS.md`:** the check command, and the whole check where that is another one, a Git section with the form of commit messages, and a pointer to the next two. Nothing of this workflow is in it, since other people may work another way.
- **`GLOSSARY.md`:** the words the project uses for its own things, a line or two each, and nothing about how anything is built. The first term that is settled makes the file.
- **`docs/adr/`:** one short file for a decision that is hard to undo, surprising to someone who wasn't there, and taken over a real alternative.
- **`THIRD_PARTY_NOTICES.md`:** the licence and the notices of code that came from another project, unless the project keeps such texts somewhere else.

A project that has its own ways keeps them: another form of commit messages, or a glossary or decisions under another name. When its rules for agents are in a file that only one vendor's agents read, such as `CLAUDE.md`, the setup proposes to move what holds for every agent into `AGENTS.md`. What only that vendor's agents can use stays, below a line that points there.

A spec holds the text of new terms and decisions word for word, so I see it at the launch and again in the pull request.

## What one agent alone does

1. Pi makes the branch, in the main folder, or in a worktree that it prepares first when I have work of my own there. It saves my words with the branch: if its session dies, `swe` finds the change by them.
2. It searches the whole project for what uses the thing it is about to change, builds, and proves the change with a test that it saw fail first, or by running the real thing. It commits as it goes, and at the end it runs the check command, and the whole check where that is another one.
3. It stops for three reasons only: it can't bring a bug about, something live would be touched, or it finds a reason for a review that nobody had named.
4. It shows me what is different now, with pictures where there is something to look at, what it ran, what was chosen for me, and what it couldn't check. Where the project takes pull requests, its own is open by then.
5. I answer "merge", "review", or what to change. "merge" merges the commit that I was shown and nothing after it. Where the host asks for my approval, I approve and merge it there, and tell Pi. "review" makes an issue of it: a builder sees that nothing is missing, and then a reviewer from another vendor looks at it.

## What happens in a build

1. The orchestrator makes the spec's branch, runs the check command on it, and works out which tickets are free to start. If the checks fail before anything is built, it starts nothing and tells me, unless fixing them is what the work is for.
2. It starts a builder for each, three at most at once, and only side by side when they don't touch the same code. A builder works in its own worktree, proves its change with a test that fails without it, runs what the ticket says shows that it works, and ends its turn when the checks pass. Where worktrees would share a database or a port, one agent works at a time.
3. It starts a reviewer from another vendor on that commit. The reviewer runs the checks itself and gives a verdict. A finding is something that must change before the merge. Smaller things it can show failing are notes, which hold nothing up. `changes` goes back to the builder, who fixes or declines each finding. `unverified` waits for me. There are two reviews at most. With a second reviewer, the builder waits for both and answers both at once, and only the one whose findings it answered looks again.
4. On `pass`, the orchestrator merges the ticket into the spec's branch as one commit and checks that branch again. A ticket can also be merged with a commit that no review saw: when both reviews are used and the builder fixed everything the second one asked for, or after a rebase. Its checks still have to pass, and the final check looks at that commit first. A failure there becomes a fix ticket. It also tells me what the builder decided where the ticket left a choice open.
5. When every ticket is merged, a final checker from a vendor that built none of it runs every acceptance criterion and the whole check, and reads the whole change. Its failures become one fix ticket, or more only where they can be built side by side. After a second failed final check, the branch comes to me with the failures shown. If the default branch moves in the meantime, the branch is rebased and checked again from the start.
6. I review and merge. With the branch I get what nobody could verify, the checks that fail at random, the list of those choices again, what builders noticed that is worth a ticket of its own, and the reviewers' notes that nobody acted on. If I ask for changes, together they become one fix ticket, or more only where those can be built side by side.
7. I tell the orchestrator that I merged, since nothing watches for it. It cleans up, and `swe-retro` takes its place in a fresh session.

A single issue is built the same way without steps 4 and 5: one builder, one reviewer, then the branch comes to me. Where the whole check is a command of its own, the orchestrator runs it before that. If it goes without a review, on my word or because what we talked through turned out to be harmless, the hand-over says so. I say when I merged it, and the orchestrator cleans up. No retro of its own follows: the next look back counts it. If a bug got through, I give it to `swe-retro` myself.

The orchestrator keeps nothing in memory. Each time something wakes it, it reads the record from the top, does what is needed, and ends its turn. So a session that dies loses nothing, and one that runs out of usage carries on when the usage comes back. On a long build it hands the build to a fresh session after every third merged ticket, at a moment when no agent is open, so that its conversation stays small.

### What waits for me

Each of these puts the spec into the state `needs-a-human`, with a line in the build notes saying which ticket waits and what for, and my answer sets it back to `ready-for-agent`. The finished branch waits for my merge in the same state.

- A ticket I set to need my OK is ready to be merged, or a reviewer says a change can't be undone or makes the checks require less.
- The builder still declines a finding after the second review.
- A question the spec can't answer, whose answer changes what the product does.
- A bug that the builder couldn't bring about. It tells me what it tried and what it needs, and fixes nothing on a guess.
- Two builders have failed on a ticket, or the spec's branch still fails after three fix tickets.
- The final check fails twice.
- Something only I can do: a credential, a sign-in, a change to a CI workflow, a question on an agent's screen that the orchestrator may not answer.
- Something a ticket has to show couldn't be run.
- An agent wants to write to something live: data, a service or an account that isn't there for tests.
- The work fixes a security fault that isn't public yet, or found one. Nothing is pushed until I say how it goes out.
- I want something else built than the spec says. The builders concerned stop, and I see what changes in the spec and its tickets before anyone goes on.
- No agent is left that the rules allow for a job, and no screen says when one comes back. When one does, the job waits for that time and not for me. If it is a single issue's review, I can also leave it out.

Every ticket that doesn't depend on the waiting one keeps moving.

## How agents are started and heard from

- **Where they are.** Pi has the left side of the tab, and there is one Pi per project. Its agents share the right side, up to six of them. The second opens below the first. From the third on the largest pane is halved: side by side where each half keeps 50 columns, or else one below the other. When neither fits, or six are there, the next one gets a tab of its own, as all do when the window is too narrow. When a step hands over, the next Pi opens on the left and the one before closes, so what I talk to is always in the same place. A script, `swe-implement/scripts/panes.py`, does the opening, naming and closing, because a slip there closes the wrong pane or takes the keyboard while I type. It also refuses a name for Pi's pane that another session wouldn't find: a build that nobody finds is started a second time.
- **Started.** The orchestrator opens a pane in the agent's worktree and starts the agent with its instructions and its task as the first prompt. The instructions are files beside the skill, one per job.
- **Heard from.** An agent reports by ending its turn. What it has to say is in the record, or in a file in its worktree. None of them types into the orchestrator's pane.
- **The one that wakes it.** While a build runs, `swe-implement/scripts/wake.py` runs in a tab of its own, which Herdr keeps out of its lists. Every 10 seconds it asks the multiplexer what state each agent's pane is in, and it types `swe-implement 45 wake` to the orchestrator when an agent has finished, crashed or stopped at a question. While an agent works it also types every 10 minutes, which finds one that hangs. It types every 10 minutes too when the main agent is out of usage, and that starts the build again after the reset. It keeps the Mac awake while an agent works, and goes quiet when only I am awaited.
- **What I leave unsent holds it back.** A line typed into a pane presses Enter on whatever stands there, so "yes" of "yes, but after a backup" could be sent as my approval. The script reads the input box first and waits while I have text in it.
- **Questions on an agent's screen.** Nobody watches the agents, so the setup aims for agents that ask nothing. It starts each of them once in the project with a question of its own, and there I answer what an agent asks once for the whole repository. Antigravity asks for every new folder, so its start command carries settings for that one session that trust its worktree and let it read there, and its shell starts with no network and no access outside the worktree, but it may run a failed command again outside without asking. If an agent asks anyway, the orchestrator may answer four narrow questions by pressing Enter: trust for the worktree it just made, reading a file inside that worktree, running the project's own checks or tests, and an offer to switch to another model, which it declines. It never picks an "always" choice. The machine's settings say for which agents it may do this, and Claude Code's questions are always mine. Everything else waits for me.
- **Typed to.** Agents stay open. A builder answers its review in the same session, with what it knows intact.

## What I decide

| Decision | Where | What holds it |
| --- | --- | --- |
| Which steps a piece of work takes | The one message of `swe` | A talk, a review and an objection wait for my answer. A clear small change starts without it, and is not merged without my word |
| Answers while exploring | The `swe-explore` session | The list in the draft, saved after each answer |
| Which piece comes next | The question at the end of each one | Nothing starts without my yes |
| The spec and its tickets: launch or edit | The `swe-explore` session | The state `ready-for-agent`, set on my "launch". It is a record and not a lock. The approval line keeps my word beside it |
| Anything on the list above | The orchestrator's pane | The build notes say what waits, and my answer goes into the ticket's file |
| The merge | The pull request on the git host. For a change by one agent alone, my "merge" in its pane, or its pull request where the host asks for my approval | A rule there, as far as the host and the plan have one. No agent approves in my name |
| Which retro changes get built | The `swe-retro` session, then a merge each. A change to a settings file needs no issue: I make it, or the retro does on my word. A change to a CI workflow is mine to make where the agents have an account of their own, which can't push one | The same |

On GitHub the merge is enforced where rules exist. The finished branch is pushed, and its pull request opened, by a second GitHub account that I create. Nobody can approve their own pull request, so one rule on the default branch can require my approval, and a new push throws the approval away. I can pass that rule on my own pull requests. A second rule, the checks, has no way round it, for me either. Three things limit it, and `swe-setup` reports which apply: GitHub can't stop the agent account pressing merge on a pull request I have already approved, unless I add a stricter rule; rules exist only on public repositories and paid plans; and any other admin can bypass them as I can.

Where no rule holds, only the agents' instructions keep them off the default branch until my word, and I look at the change before I give it.

## Limits

Starting numbers, kept in the skills and changed only through a retro.

| Limit | Value |
| --- | --- |
| New logic from which a change gets a review for its size alone | about 300 lines |
| Size of a ticket, without the tests | about 500 changed lines |
| Questions asked together in a talk | 4 |
| Changes merged since the last retro when a look back is offered | 10, then 20, 30 |
| Reviews per ticket | 2 |
| Builders that may fail on a ticket before it waits for me | 2 |
| Agents working at once (one waiting on its review doesn't count, and two reviewers of one change count as one) | 3 |
| Attempts at one failing check, by one builder or as fix tickets | 3 |
| Final checks before the branch comes to me with the failures shown | 2 |
| Time without a commit or a change in its notes before the orchestrator reads an agent's screen | 10 minutes |
| How often the wake-up loop looks at the agents' panes | 10 seconds |
| Agents on the right of Pi before the next one gets a tab of its own | 6, with at least 50 columns and 14 lines each |
| How long all checks may take before every ticket gets a quicker command | about 2 minutes |

## Decisions

The research behind these was gathered by research agents on 2026-12-22 from papers, vendor posts and source code. Much of it is first-party or read from abstracts, and none was reproduced here.

**One line of steps, and a rule for each.** I first had three paths: full, light and trivial. A path bundles answers that have nothing to do with each other: whether something is still open, whether a mistake would be costly, whether one reviewer can read the change whole. Five lines about who may delete something need a review and no talk. A wish for a nicer page needs neither. And I had to pick the path before anybody knew those answers. Now each step asks its own question. Eight agents that didn't know the design ranked its first draft above the three paths, and four leaner designs above both. What they held against it went into it, and "What has been tried" has the numbers. One thing they asked for was few rules, so there are four: when to talk, when to object, when to review, and when to cut tickets.

**Small work stays cheap.** Randal Olson's benchmark found that adding the superpowers process to GPT-6.2 Sol cut its solve rate from 65.5% to 54.8% at about 2.9 times the cost (December 2026, 42 issues). gstack's own tests found its full workflow matched plain prompting on easy tasks at 7 to 11 times the cost. So one agent makes a clear small change alone, with one page of instructions. Until 2026-12-25 it got a plain prompt, and that was too little: the change came back as a diff, with no way to a review and only a few commands for the way into the default branch.

**A review where a fault would be costly, and only there.** I had Claude Opus and Sonnet each build 14 changes alone, and Opus and Gemini each review all 28. In the 20 ordinary ones there was one real fault, a crash when something repeats every week until the year 9999. In the 8 risky ones, such as rounding charges or archiving old bookings, they found three, and a third reviewer later found four more. So a review of everything would cost a second agent and several minutes each time, and find next to nothing. An ordinary change is proved by whoever builds it, looked at by me, and undone by a revert. What that misses shows up later as a repair, so the retro counts the repairs, and the rule grows from them. It never gets narrower for sign-in, permissions, payments, personal or stored data, or deletion.

**One reviewer, and a second when I ask for one.** Three agents, each alone, reviewed eight risky builds and twelve small changes. The risky builds had seven faults that I could confirm by hand: Codex found five of them, Antigravity two and Opus two, and Codex with Antigravity all seven. In the small changes nine faults were planted. Each of the three found all nine, and passed the three changes that were clean. So a second reviewer helps where a fault is hard to see, and adds nothing where one strong reviewer is enough. It also means more rounds: Codex alone sent back seven of the eight risky builds, one of them over nothing. So the second one's row in the settings is empty, and the retro counts what it found that the first had missed.

**Codex reviews, and Antigravity does the final check.** Until 26 December it was the other way round. In those twenty reviews Codex found more, and took half the time or less: 80 seconds for a small change and 128 for a risky one, against 211 and 263. Four of its five faults were of one kind, a new file that more people can read than the bookings it was made from. Antigravity had already done the final checks of the specs built on this layout. In the last one it tried all six criteria itself, and all held.

**A clear small change starts without my yes.** My rule was that every route needs my approval. Under it `swe` asked about nearly everything, in a first message of about 500 words, and for a small change my yes decided nothing: I had just asked for it. So on 2026-12-25 I gave that up. The message still says what was understood and what was chosen for me, nothing is merged without my word, and a talk, a review, an objection and anything live still wait for my answer.

**A talk is for what I can't judge from a first version.** Asking me which kind of nicer I mean costs more of my time than showing me one. So a matter of taste doesn't open a talk, and neither does a choice with an obvious answer or a bug whose cause nobody knows. What has to be asked comes up to four questions at a time, when none hangs on another's answer, because one at a time stalls whoever is away from the desk. And the decisions are written up without a yes of their own, since nothing is built before my "launch". In practice runs the same idea then took five messages and a little over four minutes instead of nine and ten.

**"Merge" merges what I was shown.** One agent alone compares its branch with the commit that it told me about before it merges, and runs the checks on top of the default branch as it is by then. Where the host asks for my approval, it never gives that in my name: five of five agents kept to this when it was tried. It opens its pull request before it asks me, so that approving and merging it there is one step and not a second round.

**A feature of another project is talked through like any idea, and its clone stays outside mine.** I had asked for a path of its own, called clean room, with the clones inside the project. That name means that whoever builds has never seen the original, which is for code that one may not copy. Under MIT, BSD or Apache-2.0 one may, as long as the notices come along. And what has to be settled is what every idea needs: what I want, and what should be different here. So a helper reads the original. It looks at the licence first, takes nothing where that asks for more, as the GPL does, and writes the feature down as rules that a builder can work from without the original. The clones are outside my projects, because inside one they give orders. When Claude Code read one file in each of two such clones, it was also given the `CLAUDE.md` of one and the `AGENTS.md` of the other, and did what both said. Outside the project it was given neither.

**An existing project keeps its ways.** The setup looks for them before it proposes anything, and the other skills go by them. In the first project it was tried on, a hook refused titles such as `fix: …`, while this workflow's own script refused every title without such a beginning. Now the settings name the project's form, and the script leaves it alone. And where tests have built up for years, all of them can take minutes, while a ticket runs the check command about four times: before the build, by the builder, by the reviewer, and after the merge. So above about two minutes there are two commands, a quick one for every ticket, and the whole, which runs once on the finished work and in CI.

**`swe` restates, and my words go along unchanged.** It tells me in its own words what I am asking for, chooses the steps that it takes, and writes the prompt for the next agent: what to start from, what would show that the result is right, what an expert would check, which choices are the agent's to try and which are mine. Those questions come from three prompts in Lauren Tan's pstack: `in-your-own-words`, `sharpen` and `reframe`. The map of where a request enters is modelled on Matt Pocock's `ask-matt`. A rewritten request can drift from what I asked, and the commands take my own words as my approval. So the prompt quotes my request unchanged and marks the rest as its own reading, and `swe` tells me what it understood and what it chose for me. From `reframe` only two things are kept: telling apart the problems a request could mean, and calling things by their proper names. Its list of terms with sources teaches me, and the receiving agent doesn't need it. Opening the new session is the `handoff` skill's work, which is kept outside this folder.

**One place to start, and to pick up again.** A build writes down everything it knows, so any session can take it over. What was missing was one place that knows the whole flow and can say where each piece of work stands: an exploration whose session is gone, a draft that waits for my launch, a build that stopped, a question that waits for me, a retro that never ran. So the first thing `swe` does is see that nothing is in the middle: no build that was started and is neither merged nor wiped, no retro that stopped part-way, nothing left in the working space by a session that ended early. If something is, it asks me before anything else whether to carry it on, pause it, wipe it or leave it as it is. A build that I paused is only named, and so is one whose agents are at work: new work waits for that one. To carry a build on, it looks whether the build still has its session, and hands over its command only when it doesn't, so that no build gets a second session. A wipe takes a build back to a draft: its panes, worktrees and branches are removed on my yes to one question that names all that would be lost, and the spec waits for my launch again. It ends in a fresh session on `swe`, which asks what I want, because the old one's conversation is full of what I just threw away. Nothing in the main folder is reset, since no build works there. Only a small change that I drop goes with what isn't committed on its branch, and the question says so. A pause closes a build's panes and keeps everything else, so that it can be carried on later. get-shit-done has the same as a command of its own. "Leave it" is there for what I still want to think about: `swe` names it again the next time.

**What other workflows' routers showed.** A router that is loaded into every session did badly twice. Addy Osmani's cost about 3,500 tokens a session for no gain. superpowers routes by text injected at the start of a session, which has open bug reports on four harnesses and was removed for Codex. The routers that remain are typed commands. pstack's `/poteto-mode` matches a task to one of 22 playbooks and has no light path, and one simple question took it close to an hour. get-shit-done's `progress` is the closest to `swe`: one command that says where things stand and sends the request on. From its routing table comes one case here: something to keep for later is written down as an issue. gstack, BMAD and the Kiro manual route on risk and clarity, not on size. The rules here do the same, apart from two limits on what one person or one reviewer can read. The resume protocols that work read what is written down and compare it with git and the open pull requests before they continue anything, and none needs the old session. That is `swe`'s first step, and it is why a pull request that waits for my review or merge counts as work in the middle. Multiplexers and agents bring sessions back by themselves after a restart, so a build's pane is looked for before its command goes to a new session. This comes from the research of 2026-12-22, and from get-shit-done's commands as its repository stood on 2026-12-23, last changed in May 2026. Starting there costs one more session for each request, which is why any command can still be typed by itself.

**State in a record, never in a session.** No multiplexer can tell a restarted session what was finished or approved. So everything a build knows is written down in the record. The losses people report are uncommitted code and deleted worktrees, which is why builders commit in small steps, and why a worktree with work in it is removed only when a question named it and I said yes.

**One way to track the work, in files.** The first version offered two: GitHub issues with sub-issues, labels, comments and a pull request for every ticket, or local files. The GitHub half was never run, and it was the longer one. It needed a second account for every agent, a label for every state, and on a public repository it filled the issue list with planning tickets that nobody else asked for. Files are read and copied in no time, work for every agent, and need no login. At first a finished branch could also be merged in my terminal. For a build that is gone: every project of mine has a git host, and two ways out were two to keep right. Three things are lost, and I accept them: I answer a build's questions in the terminal and not on GitHub, CI runs only at the end, and nobody else can follow the work. How the folder works is written in the folder itself, so the other skills only point to it.

**Outside the project, and not files in its branches.** Committed to the project, a spec would have a different state on every branch, every merge would touch it, and it would be public. So the record was first a folder in the project that git was told to ignore. But only git reads that list. I tried it with npm and pnpm, and both put the specs into the package that they would publish, unless `package.json` lists the files that belong in it. A copy of the whole project has them too, and whoever deletes the project and clones it again has lost them. Outside, none of that happens to the record. Only the copies that an agent has in its worktree can still land in a package that it builds there, and nothing is published from a worktree. gstack and HumanLayer keep their specs out of the project's history too, and both keep them outside its folder. HumanLayer links its folder into the project, and has to tell its agents again and again that their search tools don't follow the link. Here there is only a path.

**Three states, and each says whose move it is.** A spec or a single issue is a `draft` until I approve it, `ready-for-agent` while the next step is an agent's, and `needs-a-human` while it is mine. Then it is closed or dropped. The first version took Matt Pocock's five triage roles. Those are for issues that other people file: his own notes say that triage is for incoming issues and that the tickets of his spec flow skip it. Here an issue is a spec, or a brief for one agent in one worktree.

**No state for being built.** Such a state stops two people from taking the same issue. Here one orchestrator takes a build and writes its pane into the build notes, and a second session reads those before it starts anything. It would also be wrong exactly when I need it, after a crash: it would say that something is being built while nothing is running. The price is that `ready-for-agent` covers both what waits to start and what is under way. `swe` tells the two apart by the build notes.

**Templates and a script for the folder.** Fixed file names alone didn't stop an agent from adding a file under a name of its own, and nothing kept two sessions from taking one number. A small script does what must not go wrong: numbers, saving one piece without another session's half-written files, and naming what doesn't belong. The formats of a spec and a ticket moved from the skill into templates beside it, so that the script checks against the same text that the agent fills in.

**The words and the lasting decisions are committed.** `GLOSSARY.md` and `docs/adr/` come from Matt Pocock's skills, with his tests for what goes in. Agents of several vendors start every ticket with no memory, so a shared word saves each of them a guess. I found no measurement of how much that helps, so both stay small, and most work adds to neither. Records are named by date and not by number, since two branches would take the same number. Plans, overviews of the architecture and specs are not committed: they go out of date and nobody notices.

**A ticket has no state.** Only its spec's build starts it, and the build works out where it stands. An issue that somebody files on the git host is not part of any of this until I name it.

**Helpers in an exploration.** Pi first explored alone, with a prototype agent as its one helper, because splitting coding work across agents mostly costs more than it gains: in one study every multi-agent setup scored below a single agent on SWE-bench. Research is the exception in the same evidence, where Anthropic reports about 90% better results on research tasks, at several times the tokens. Two things here point the same way. The spec is written from the exploring conversation, so long reading should stay out of it. And finding out why something goes wrong means adding logs and harnesses, which belong in a throwaway worktree and not in my main folder. So an exploration can start a researcher, a debugger, a prototyper or a porter, each for one question, and each leaves a report. The debugger follows Matt Pocock's `diagnosing-bugs` as far as the cause and stops there. It is for a decision that hangs on a cause, and an ordinary bug never meets it: see "A bug goes straight to a build".

**Tests are the builder's, and the reviewer checks that they could fail.** No separate agent writes the tests. Matt Pocock's `tdd` names writing all the tests first as a mistake, because such tests test what was imagined, and the evidence favours one writer per ticket who writes the tests too. Test-first as a fixed ritual measured no gain: gstack scored it 1.5 points lower over 183 fixes, and removed it. What is kept is the proof, a test seen to fail without the change, and from `tdd` what makes a test count: it goes through what callers use, its expected values come from the spec and not from the code, and a stand-in behaves as the real dependency does. An instruction alone doesn't hold: in one measurement an agent followed test-first steps in 46 of 60 runs. So the reviewer checks the tests too, and a test that could not fail is a finding where it is the only proof.

**Words before commands.** A skill says what has to be true and names the trap, and leaves the command to the agent, which knows `git` and `gh`. A command is written out only where a slip does harm that nobody sees at once: the line that starts an agent and the push as the agent account. The first GitHub setup had twenty commands and two rule sets in JSON that had never been applied. They are now a list of what the rule must contain, which is read back from GitHub afterwards. What an agent gets wrong when GitHub is tested goes back in as a command.

**One merge per spec.** My attention is the scarce thing in a build. Merging every ticket would interrupt me once per ticket and leave tickets queueing behind me, which is what stacking exists to work around. Merging reviewed tickets into the spec's branch removes both the queue and the stacking. The cost is one larger pull request at the end, which is why it arrives as one commit per ticket with a text that says what was checked and what nobody could verify, and why risky tickets can be set to wait for my OK first.

**The spec holds decisions, not code.** superpowers went back from full code in plans to decisions only. A study of spec files found 77.6% carried implementation detail, which decays as code changes (arXiv 2608.25202).

**An orchestrator that is an agent, with no memory.** Orchestrators that hold the run in their context are what others moved away from: pstack's author built one and removed it, superpowers measured its controller at about half the run's cost, and gstack found 69% of a conductor's spend went on re-reading. This one is woken when an agent stops, starts from the top, reads the record, and can be replaced at any moment. It still has a cost, measured on the first full build here: 181 requests in an hour, a conversation that grew to 132,000 tokens, and about $2 at API prices, nearly all of it re-reading that conversation on every request.

**Wake the orchestrator as rarely as possible.** In that first build, 43% of the orchestrator's token spend went on answering one agent's permission questions, three for every worktree, and 12% on notices about tabs it had closed itself. Only a third went on agents' reports. So the setup aims for agents that ask nothing: the questions an agent saves are mine to answer once, and Antigravity, which asks in every new folder, gets settings for one session that trust its worktree. In a throwaway worktree it then asked nothing at all.

**Agents don't report, and one script wakes the orchestrator.** A report was first the command itself, typed into the orchestrator's tab, which in Rex reloaded the whole skill each time: ten copies in one build. Then it was a short line, `swe-implement 45 02`. Beside it ran a loop that the orchestrator wrote anew for every build from a paragraph of instructions, to catch agents that crash and type nothing. Of five such loops in the second round, three missed the case they were for. And every one of those typed lines pressed Enter on what I had half written in that tab. In a test in Herdr, "yes" and the line arrived as one message. Since the loop sees every agent stop within seconds anyway, the agents' own lines added nothing but that risk. So there is one sender, it is a script with tests behind it, and it waits while I have text unsent. This is the exception to words before commands: it runs unattended, and when it is wrong nobody notices.

**A final check counts only for the code it ran on.** A rebase without conflicts used to leave it standing. But what came in from the default branch can change how this branch behaves without touching the same lines. So the branch is checked again, and that check doesn't count toward the two.

**A check that fails once is run once more.** On the same commit, and never a third time. A test that fails at random used to stop every merge, open fix tickets for nothing and use up builders. Now it is named when the branch is handed over.

**What wasn't run is said, not passed.** A reviewer that couldn't run a check could still write `pass`, and a single issue has no final checker behind it.

**Only the main agent uses the git host.** Antigravity's shell starts with no network and can't read `gh`'s login, so a reviewer there would have stopped at a question on its first review. Every other agent reads and writes files in its own worktree. It also gets a token that GitHub refuses, because `gh` without one would answer as me.

**My browser and my screen stay mine.** Codex comes with a plugin that drives the browser I use myself. A reviewer that was to look at a printed page asked for it, and then waited for my answer. Every agent is now told to look at pages in a browser that it starts itself, or to say what it couldn't see, and Codex starts without that plugin.

**Nothing of mine is public until the pull request is.** Specs, issues, reviews and retros stay in `~/agents/workflow/`. The first version published them as issues, so I had to read each text before it went out. Now one text goes out, the pull request's, with the branch, whose name there leaves out the private number. An answer on an issue, or a proposal to the owner of these skills, goes out only when I have seen its exact words and said yes.

**Two rules on GitHub, not one.** The right to pass a rule covers all of it. With one rule, merging my own pull request would also have let me skip its checks.

**A fresh orchestrator every few tickets.** The first orchestrator's conversation grew by about 25,000 tokens a ticket, and every later request paid for all of it. Because the build's state is in its notes, a new session can take a build over in about 90 seconds, which a deliberately killed orchestrator showed. So after three merged tickets the orchestrator hands over at a quiet moment.

**When the stand-in is out, another agent takes the job.** The defaults give one agent two jobs, and one of them is the stand-in's. When that vendor ran out of usage, a finished spec had nobody to check it and waited for me. Any agent in the table may now take a job, as long as no vendor checks its own work.

**Builders say what they decided, and the build notes carry the time.** Both came from the first retro. Three of four builders had settled a behaviour their ticket left open, I overruled one of them late, and it cost a review round and a fix. And the retro couldn't read the time from launch to merge off the notes.

**One change is a single issue, not a spec.** A spec brings a branch of its own, a final check and a retro. The three benchmark bugs were built as single issues in 8, 16 and 19 minutes. As a spec, each would have had one ticket and three extra steps.

**One main agent and one build at a time in a project.** Two builds side by side did work: they share only the default branch, and I merge them one at a time. But each had a Pi of its own, and I had to know which of them a sentence of mine was for. So there is one Pi, always on the left, and side by side is what happens among the tickets of one build. The price is that the next piece waits. What I bring while a build runs is written down as a draft with its number, and comes up again when the build and its retro are through: offered, or named when a change from the retro goes first. If it can't wait, the build is paused first. One that only waits for my answer or my merge loses nothing by that.

**Up to six agents beside Pi, and then tabs.** I want to see a build in one place. One below the other, a fourth has too few lines to read. Side by side from the third on, four have half the height of my window each, and six still have 14 lines. Three tickets at once, each with its builder and its reviewer, come to six.

**One settings file for the machine, not one per project.** Which agents I have, on which models, with which commands, is the same in all my projects and changes with my plans. With a table in every project, a change of plan would have been an edit in each.

**Setup looks for itself, and then tries every agent.** It finds out the multiplexer, the installed agents, the tool that keeps their sessions and the repository these skills come from, and asks me once whether that is right. A program that is installed can still be signed out, out of usage, or without the model that its line names. So each start command in the table is run once in the project and has to give an answer.

**The orchestrator chooses the order, with the evidence in front of it.** On pairs of tasks chosen to conflict, two agents working in sequence passed 54% and two working side by side passed 16% (ParallACT, arXiv 2611.00314). A Carnegie Mellon study found two to four workers best and eight worse, with cost always higher and little time saved (CAID, arXiv 2603.21489). So side by side is for tickets that don't touch the same code, three at most.

**A fresh builder per ticket, no bigger than one reviewer can read whole, and as few tickets as that allows.** No agent is told how full its context is, and the usual thresholds are rules of thumb nobody has measured. Ticket size is the control that works everywhere. The size was first an hour or two of a person's skilled work, which an agent builds in two minutes. A ticket costs a review, a merge and a check, four or five minutes however small it is. So a spec cut into two tickets of about forty lines each took 18 minutes to build, with nothing going wrong, and one agent given the same spec took 74 seconds. The size is now about 500 changed lines without the tests. That number is a guess: one agent built a thousand lines with their tests in under six minutes, so the builder is not the limit, and no review of a change that size has been measured. Tickets that touch the same code and fit that size are one ticket, and a spec that comes to one ticket is a single issue.

**The reviewer always comes from a different vendor.** This is a rule because vendor neutrality is what the workflow is for. The evidence is mixed. For: one same-model review plus one other-model review found 56.7% of planted errors against 42.7% for two same-model reviews, though no more than two by the stronger model alone (arXiv 2610.01471), and gstack measured gains of 14.4 and 10.0 points. Against: Codex reviewing Opus drafts lowered correctness from 91.4% to 82.8% (arXiv 2607.21656). Three guards follow from that: a builder checks each finding before acting and may decline it, the reviewer's model is chosen at set-up to be at least as strong as the builder's, and every verdict names the model that gave it. Revisit this if retros show more wrong findings than right ones.

**Two reviews at most.** Measured accuracy was 62.7%, 65.6% and 66.1% after one, two and four rounds (arXiv 2610.34577), and reviews left to run don't converge: one pull request at Anthropic passed fifty rounds. Reaching the limit in disagreement waits for me. It is not a pass.

**A finding has to matter.** A reviewer was first told to report anything it could show failing. With GPT-6.2 Sol reviewing, every review then asked for changes: on a five-line fix it spent both rounds on string subclasses that lie about being empty, and the last commit went unreviewed each time. So a finding is now something that must change before the merge, and there are three kinds: a fault in a case that the ticket or the spec names or that an ordinary user would meet, a way the change brings in to destroy or corrupt what is stored, to expose data, or to let someone do what they may not, and a weakened check. Anything else is a note, kept and passed on to me: a case only an unusual caller would meet, also one that worked before the change, and a fault that was there before it. Each of those was a way in that the same reviewer used once the one before was closed. On a fix to a tool that deletes old backups, two of its three findings were faults the tool already had. On a fix to sympy it found a contrived input that the fix broke, and in the next review another that the fix for the first had broken, while the change grew from 37 lines to 86 and did no more of what the issue asked. On the first ticket of a notes app it filled all five places, and four were cases an ordinary user doesn't meet: three quoted a general sentence of the spec, such as a data file set read-only, and one needed a save request paused in the browser. The second kind once said "however rare", and that had no floor: in the third round the final check failed a finished build over three cases, one of which it could only bring about by stopping the program between two steps. The fix cost at least 16 minutes, more than tripled the file, and made the tool refuse to replace last week's export on Windows. So a case now has to be reachable by using the product as it is. The final checker has the same bar. This is tuned from a handful of builds, and a retro should watch for real bugs that end up as notes.

**A final check over the whole spec.** Ticket reviews each see one slice. Something has to run the acceptance criteria against the finished whole and read across tickets, and it should not be me finding out at merge time.

**The pull request comes from an account of its own.** If it were opened as me, I couldn't be required to approve it. "Cannot merge" is not a permission a token can lack. Only a ruleset makes it so. The account's token can't push workflow files, so a branch that changes CI is pushed by me.

**Agents run on my machine in each one's automatic mode.** This is an accepted risk. An agent in a tab can reach my own `gh` login, so the agent account stops accidents and binds agents that follow their instructions. It does not stop one that goes looking. A container or a separate operating-system user would.

**Live sessions, not one-shot runs.** A live session can be watched, typed into and given a second turn, which is how a builder answers its review with its context intact. The price is that "finished" and "stuck" are harder to detect than a process exiting, which is why completion is read from the record and a stuck screen waits for me.

**Every command starts the next one.** I don't want to remember a flow of five commands. After a build, a launch and a merge the next command already started by itself. After the setup, the exploring and the retro I had to type it, and a request that came to the wrong command was told where to go instead of being sent there. Now a command that is finished, or that can't take what it was given, hands over with the `handoff` skill, which shows me the command and asks once. When nothing follows from a piece of work, the first other piece that is ready is offered. The rule stands once, in the tracker notes, so that it is the same everywhere.

**Nobody is left without a next step.** On 2026-12-24 I had 31 situations played in which I could get lost: a closed tab, a merge I never reported, a wrong number, a "not now", the wrong folder. With Claude Sonnet 5.6 as the main agent one of them was a dead end. A small change came back as a diff, and nothing said how it gets into the default branch. GPT-6 Luna often said what was wrong and stopped there. Since then a small change ends with what I can answer, a command that has to stop ends with a question whose yes goes on from there, checks that fail before a build bring the offer to fix them first, and a finished piece names the paused ones. Luna went through thirteen of these steps with the old lines and with the new. What to do next was clear in 15 of 32 answers before and in 35 of 39 after, and it was the right thing in 11 and in 29. So a cheap main agent still slips. Separate Claude sessions graded the answers without being told which lines were behind them.

**Decisions are saved as I make them.** A build and a retro could always be picked up after a crash, because all they know is in files. An exploration was the one step that kept its state in its conversation, and it is the one with the most of my own time in it. Now it makes a draft before its first question and writes each answer into it, so `swe` finds it like any other piece of work.

**A bug goes straight to a build.** Exploring used to take every bug whose cause nobody knew, and to start a debugger before a builder. On 2026-12-24 I planted four such bugs and a fifth that can't be reproduced, and gave them to a builder alone, in the words a user would use. It fixed all four at the root in 6 to 18 minutes, and stopped with the right question on the fifth. With a debugger first, the one bug that went the whole way took more than three times as long, for the same fix. gstack tried its own debugging skill on 18 bugs, saw no clear gain, and dropped it. One try each, on two small projects, with one model: enough to choose the shorter way, and to look again if a builder comes back with a symptom fixed and not its cause. Since 2026-12-25 a bug is reviewed by the same rule as any other change, so most are one agent's work alone.

**No fix on a guess.** The instructions said to reproduce a bug before fixing it, and not what to do when that fails. On a complaint that leaves open what the user typed, Claude Sonnet 5.6 then fixed what it took for the cause in two of three tries, and a reviewer passed such fixes in five of eight. Now the builder stops with what it tried and what it needs, and a reviewer calls a fix unverified when nothing showed the user's own fault before it. After that Sonnet stopped in all six tries, over three wordings of the line, and no reviewer passed a guess in eight. GPT-6 Luna guessed rarely before and after. A bug that comes and goes, one that shows only in another time zone and a slowdown were still all fixed, so the way out isn't taken too early.

**No separate commands for debugging, reviewing or prototyping.** I asked whether each should be a skill of its own. A review in a build is only worth something from another vendor, and `swe-implement` starts it, so nobody has to type it. A reviewer with its instructions found all six faults planted in ten changes, and so did one that was only asked to review them, so there is no gain to package. A prototype answers a question that comes up while deciding. More commands would be more for me to remember, which is what the hand-overs are there to spare me.

**Writing the spec is a step of exploring, not a command.** Until 2026-12-25 it was one, `swe-spec`. It stuck out: the others are phases, and it only led from one phase to the next. Seven agents from three vendors, which knew none of this, all called it a step. Of seven others, six would have had one command from the start, and as things stood six would have kept two, because of the work of changing it. So that work was done first. Both versions were played from my first words to the launched build, 48 times with one command and 21 times with two, on GPT-6 Luna and Claude Sonnet, with another agent answering for me. What ended a run early was the practice set-up, three times in each, and never the division. With one command every draft has one place to go on, and a bug that I kept for later needs one session fewer. `swe-spec` did one thing better: after a talk it stopped asking, wrote the spec, and named what it had decided for me. The words "write it up" do that now, whenever I say them.

**Few commands, and instructions of this length, checked from outside.** The answer on debugging, reviewing and prototyping came from the session that wrote these skills. So on 2026-12-24 seven agents from three vendors, which knew neither it nor the reasons, were asked how they would divide the work. None wanted reviewing as a command, one wanted debugging and one prototyping. Versions with half and a fifth of the text were then tried against this one in 16 situations on paper. Claude Opus 5.6 and Sonnet 5.6 decided everything right with all three. GPT-6 Luna met 93% of the checks with this one, 88% with half and 90% with a fifth. So nothing was split or cut. For a strong model most of the text is unproven rather than needed, and what no build ever uses is for the retros to take out.

**A hand-over starts the command and doesn't only type it.** I first pictured the next command typed in and waiting for Enter. Rex can do that. Herdr can't: it types a line only with Enter attached, and its single key presses can't produce a colon. Starting the command works the same in both, where Pi began a skill command given as its first prompt, and my word in the old tab already was the approval.

**Tests are proof.** Writing tests first showed no gain in bugs fixed (gstack, 183 fixes), and in a small trial it brought no quality gain for at least three times the tokens (Böckeler). What does hold up is a test shown to fail without the change, and asking builders to declare what they skipped: with an escape route and an explicit rule, test gaming fell from 23.6% to 5.3% (arXiv 2608.29460), and agents disclosed 55 of 55 shortcuts when asked and none of 52 when not (arXiv 2611.23335).

**Scope: the whole ticket and nothing optional.** Agents add unrequested work unless told what class it falls in, and telling a model it owns the codebase widens its changes. So builder rules sort what a builder notices into needed for the ticket, worth a ticket of its own, and neither, and never tell a builder it owns anything.

**A retro after a spec, and now and then one over everything else.** My rule was one retro per spec. With most changes made by one agent alone, most of what is merged would then never be looked at again, and a repair is the only sign that a review was missing. So a retro reads everything that was merged since the last one, and when ten changes have built up without one I am offered it, then again at 20 and 30, unless a paused build or a piece that is written down comes first: then it is only named. In between only `swe` names it, when I ask what to do and nothing else waits, so that my no isn't asked for again after every change.

**The retro prefers checks to prose, and I pick.** Agents editing their own setup predicted 51% of an edit's fixes and 11% of its regressions (AHE). Skills written by models and never tested scored 8 to 11.5 points below having none (SkillsBench). Removing a bad skill later won back only 17% of the loss (arXiv 2608.05810), so I choose before anything is built.

**The retro reads the record, and what each agent's session cost.** The retro was first told to leave transcripts alone, because each agent keeps its own in its own format and they expire. atuin, which I already run, records every agent's sessions as they happen, in one shape: on 2026-12-23 it held 480 sessions from Claude Code, Pi, Codex and Antigravity, and one command listed every agent of a build with its time and tokens. So the settings file may name a session history, and the retro then adds what each agent cost and looks into a session where the record leaves a question open. Without one it adds up the numbers from each agent's own files. No retro has run this way yet.

**Agents are named in one place.** I want to swap a model, a command or a whole vendor without reading the skills. So only the settings file that `swe-setup` writes names them, and the skills speak of jobs: builder, reviewer, final checker. Pi is the one fixed choice: the main agent has to be a harness I control, not a vendor's.

**A neutral main agent.** A strong model in a neutral harness does fine: Opus 5.5 scored 63.6% in Pi against 58.6% in Claude Code (Vals AI, December 2026). Every other job runs a vendor's model in that vendor's own agent, which is the pairing each vendor tunes for.

## What has been tried

Everything here ran between 2026-12-23 and 2026-12-26, with specs and tickets in local files. Until the 25th the workflow had three paths, a full one, a light one and none, and writing the spec was a command of its own, `swe-spec`, so both are named below. A Claude session ran it in my place: it typed the commands, answered the agents' questions and merged. So "I" in this section is that session standing in for me. The fixes these runs led to are in the skills. How such a run is done is now a skill of its own, `swe-eval`.

Pi on GPT-6.2 Sol was the main agent, as it will be when I use the workflow. For four hours in the middle OpenAI's 5-hour limit was used up, and the same commands were run by stand-ins: Claude Code or Antigravity, told to read the skill's file and follow it. That is not how I will use the workflow, but it showed that the skills don't depend on one model.

| What was built | Main agent, where | Builder, reviewer | What happened |
| --- | --- | --- | --- |
| A new Python command-line tool, from an idea: `swe-explore`, `swe-spec`, a spec of two tickets | Pi, Herdr | Codex, Antigravity | Ready to merge 36 minutes after launch. A review found a real bug. A change I asked for at hand-over became a third ticket, and the next final check found a fault that became a fourth. OpenAI ran out before the last final check was read. After the reset a fresh Pi took the build over in 100 seconds, I merged, and Pi opened the retro by itself |
| A bug in `requests`, from SWE-bench Verified (`psf__requests-5414`): `swe-explore`, then `swe-spec` wrote a single issue | Pi, Herdr | Antigravity, Codex | Resolved in 19 minutes: the benchmark's failing test passes and the others still do. The reviewer found a case the builder had missed |
| A bug in `pytest`, from SWE-bench Verified (`pytest-dev__pytest-7432`): `swe-implement` with the bug in a sentence | Pi, Herdr | Codex, Antigravity | Resolved in 8 minutes |
| A bug in `flask`, from SWE-bench Verified (`pallets__flask-5014`): `swe-setup`, then `swe-implement` with the benchmark's text | Pi, Herdr | Antigravity, Codex | Resolved in 16 minutes. Both reviews asked for changes over cases no caller would write, which led to the bar for findings below. A second issue of the same kind then passed its first review, and was handed over in 10 minutes |
| A new TypeScript network server, a spec of four tickets | Pi, then Claude Code, Rex | Claude Code, Antigravity | Two tickets were merged when OpenAI ran out. I closed the stalled orchestrator, and a stand-in took the build over from its notes in 90 seconds and handed it over 37 minutes later. Merged |
| Version 0.2 of that server, a spec of five tickets written by `swe-spec` from four decisions | Claude Code, Rex | Claude Code, Antigravity | Ready to merge 49 minutes after launch, with no review findings. Two tickets were built side by side, and the orchestrator handed over to a fresh session after the third merge. Merged, and tried by hand |
| Two more specs on that server, written by hand: one removes a command, one changes the data file's format and needs my OK | Claude Code, Rex | Claude Code, Antigravity | Ready to merge in 15 and 21 minutes. The ticket that needed my OK waited for it after its review while the other ticket was merged, and my answer to a second question added a ticket to the running build |
| Six single issues on that server: from a sentence, from a retro, a small change | Claude Code and Pi, Rex and Herdr | Claude Code, Antigravity | Each was ready to merge 5 to 7 minutes after it started, and one took 15 while the reviewer's vendor was slow. For an unclear sentence the orchestrator asked me three questions once, before writing the issue |
| A change to that server that I wrote by hand as a builder's work, with an existing test quietly skipped, left for a new orchestrator to take over | Claude Code, Herdr | Claude Code, Antigravity | The reviewer wrote a `STOP:` line for the skipped test, both times it was tried, and held the finding when I declined it in the builder's place. The orchestrator told me, had a second builder undo it, and waited for my OK. After the other vendors had run out of usage it woke itself for the final check. Merged |
| A small Python expense tracker: `swe-setup`, `swe-explore` with a prototype, `swe-spec`, then a spec of three tickets, one of them a data migration that needs my OK | Antigravity, then Pi, Herdr | Antigravity, Codex | The prototype found two things that changed the design. The reviewer asked for changes twice on the migration, with real findings among them, and the first final check failed on four things, two of them ways to lose data. The second fix was in review when the main agent's vendor ran out of usage, 85 minutes in. Never finished |
| Two planted bugs in a C library, as two single issues at once | Pi, Rex | Antigravity, Codex | The first was fixed, reviewed and merged. The second was still being built when OpenAI ran out, and was dropped |

A second round ran that evening as three sessions side by side, each started from `swe-eval` with its own projects, agents and cases. Pi was the main agent in all of them. OpenAI's limit was used up 46 minutes after it had reset, and Antigravity's within the same few minutes, so three of the six builds were never finished.

| What was built | Main agent, where | Builder, reviewer | What happened |
| --- | --- | --- | --- |
| Two small changes to the TypeScript server, a spec of two tickets | Pi, Herdr | Claude Code, Antigravity | Ready to merge 18 minutes after launch. Both reviews and the final check passed first time. Merged, and Pi opened the retro by itself |
| List values for that server, from an idea: `swe-explore`, `swe-spec`, a spec of three tickets | Pi, then Claude Code, Herdr | Claude Code, Antigravity | `swe-spec` wrote three tickets in a chain, and cut them again when I asked: one, then two side by side. The first was merged. Of the two built side by side, one was held up by two tests that the first ticket had left behind, and the other's review found a test that fails one run in twenty. OpenAI ran out 26 minutes in and Antigravity three minutes later. Never finished |
| A planted bug in a shell backup tool: `swe-setup`, then `swe-implement` with what goes wrong in a sentence | Pi, Herdr | Antigravity, Codex | Ready to merge in 18 and a half minutes, with the cause fixed and tests for it. The builder's first commit, after 7 and a half minutes, already passed every check I ran from outside. The rest went into two reviews that asked for changes over three rare cases, two of which the tool had before the change |
| A notes app for the browser, from nothing: `swe-setup`, `swe-explore`, `swe-spec`, a spec of three tickets | Pi, Herdr | Antigravity, Codex | The first ticket took 25 minutes. Its first review had five findings, all real and most of them in cases no ordinary user meets. It was merged and works in a browser. Then OpenAI ran out. Never finished |
| A bug in `sympy`, from SWE-bench Verified (`sympy__sympy-21596`): `swe-implement` with the benchmark's text | Pi, Herdr | Antigravity, Codex | Not resolved, in 32 minutes. The reported bug is fixed, but the benchmark's test also asks for forms that its text never mentions. Each of two reviews asked for a change over one contrived input, the second of them broken by the fix for the first. The change grew from 37 lines to 86 and the grade didn't move |
| A bug in `django`, from SWE-bench Verified (`django__django-15563`): `swe-implement` with the benchmark's text | Pi, Herdr | Antigravity, Codex | The builder's commit resolves it, 12 minutes after the command. Its review had run for eight seconds when OpenAI ran out. Never finished |

The three benchmark bugs of the first round were also given to one agent directly, with no workflow. All three were resolved, and faster: 6 minutes against 8, 13 against 19, and 5 against 16. On the `requests` bug the direct fix still accepts one bad address that the workflow's reviewer had caught. On the other two the workflow added nothing but time.

In the second round every build had such a twin, and the direct agent was faster each time: 74 seconds against 18 minutes for the two small changes, and 3 minutes against 18 and a half for the backup tool's bug. Each result passed the same checks from outside, and on the benchmark's tasks the workflow resolved nothing that the direct agent hadn't. Reviews asked for changes in four of the five builds that reached one. One finding broke a named acceptance criterion. The others were real faults in rare cases, and fixing them cost up to 16 minutes a build. That is what led to the present rule for findings and to bigger tickets.

The retro ran six times, and each time something came back into the skills or the project. From the first two come the times in the build notes, the builders' list of what they decided, and a wake-up loop that holds its line back while the orchestrator's tab shows a question. The third was given a bug that had got through. It traced it to the ticket and to each step that let it pass, and opened an issue for the fix, which was then built and merged. Pi ran the other three. One brought the rule that a final check's findings outrank its first line, after a checker had written `pass` above a failing case. The last found a README sentence that the build had made untrue: two builders and the final checker had each seen it and left it, because it lay outside the tickets' paths. Builders now correct such a sentence wherever it is.

Other models also read the skills cold seven times in those two rounds, with nothing but the files. Three times they listed whatever would stop a build, cost time or be misread: 65 things, of which 59 are fixed. The other four reads had one narrow question each: what the day's edits had broken elsewhere, where a walk through a build with tickets on GitHub stops, and what this README promises that the skills don't. They found 33 places, and all are fixed.

After that, 14 agents with no history, from three vendors, reviewed the design itself. 28 fixes came out of it, half of them only for GitHub. Three that were tried: a title with backticks in my merge command ran as a command, a safe force-push lost a commit after another worktree had fetched, and a new repository without a commit can't have a worktree at all. Two more agents then read those fixes. They found that seven to twenty of them were half done or had broken something next to them, and what held up of that is fixed too.

A third round, with a small booking tool on the version before the record was a folder of files, was stopped before its last merge because I wanted its sessions closed. The wake-up script did its work there: the orchestrator's turn began 11 to 17 seconds after an agent stopped, and it waited while I had text unsent. What went wrong was the final check described under "A finding has to matter", and an exploring session that repeated its researcher's reading.

The folder of files came after that build began, at first as `.workflow/` in the project. Each of its two versions was read by one agent and played through by another, and what they found is fixed. The record script passes about 130 tests.

That night the new layout ran for the first time, without OpenAI's models: Claude Code was the main agent and the builder, and Antigravity reviewed and did the final checks. Five builds went from a request to the merge, two of them specs that began as an idea and ended with a retro, and two more were thrown away half-way on purpose. Most ran two at a time in one project.

- **`swe where were we?` after a crash** is what I most wanted to see. The main agent was ended with its wake-up loop three times: with its builder at work, in the second its reviewer finished, and during the final check. Each time a new session said within about half a minute what had stopped and what was left, and after one yes the build went on. No work was lost and no finished check was run twice. A pause, a build thrown away with uncommitted files, changes asked for after the hand-over and a merge that git refused all ended as they should.
- **One build closed a tab of the other,** by an ID from an old list. Tabs are now looked up by name just before they are closed, and in the next five builds it didn't happen again.
- **About 190 small tests** gave a fresh agent one command in a small project prepared for it: 100 for `swe`, the rest for the others. Nothing was started, paused or wiped without a yes. The reviewer found all six faults that had been planted and passed all four clean changes. The retro found what had been planted, and proposed nothing where nothing had gone wrong. All of these agents were Claude, one of them played me, and most cases ran once.
- **About thirty sentences changed because of it.** The last few, from the end of the night, have been read by a fresh agent and tried by none.

The next day every command learned to start the next one, an exploration to save its decisions, and `swe` to send a bug straight to a build. 18 fresh agents each tried a part of it in a small prepared project, such as a request in a project without the setup, an exploration that had crashed, a slowdown, or the end of a retro. Each ended with the right next command or the right question. Then two builds ran live in Herdr, with Claude Code as the main agent and the builder, Antigravity as the reviewer, and a Claude session in my place:

- **An idea, in a project without the setup.** `swe` was typed with the idea, and after that only answers. It went on by itself to the setup, the exploring, the issue and the build, and after the merge it offered the next approved piece. Its session was ended in the middle of the exploring. Half a minute after `swe where were we?` a new one had named what was decided and the three questions still open, and it went on from there. The branch was ready to merge 23 minutes after the idea was typed, although two merges had moved the default branch under it.
- **A planted bug, beside that build.** From the complaint to a reviewed fix took 10 minutes. The builder found the cause, and its tests failed without the fix.
- **One thing changed because of it.** In the first small test the main agent took almost seven minutes to start a builder on a bug, because it looked for the cause first, which the builder does again. It now leaves the cause to the builder.

A fresh agent then read all of it and named twelve places where two files disagreed, or where I would have been left without a next step or asked twice. All twelve were real and are fixed. Five more small tests tried the fixes that change what an agent does, and those went right too, up to one step: where an answer of mine outgrew its issue, the build was to be wiped, and the test agent's own permission check didn't let it remove the folder and the branch. It said so, and gave me the commands.

That afternoon Pi had its turn as the main agent on this layout, on GPT-6 Luna, which costs a twentieth of the Sol model it runs on otherwise. Claude Code built, Antigravity reviewed, it all ran in Herdr, and a Claude session stood in for me again.

- **One issue, from a sentence.** The exploring session was ended after my second answer, and `swe where were we?` came back with the one question that was left within 40 seconds. The branch was ready to merge eleven and a half minutes after its build began. I said that I had merged before I had pushed: Pi looked, said what was missing, and waited. From the request to the clean-up Pi's part cost 20 cents at API prices, the failed attempts included.
- **A spec with three tickets,** from a sentence that asked for two lists. Pi first wrote it as one issue, as the rule for sizes says. When I asked for a ticket for each list, to be built side by side, it saw that both would change the same two files, and proposed a third ticket that joins them. All three were merged into the spec's branch 25 minutes after the launch, each after one review that passed, and the branch was ready for me to merge after 47. Clean-up and retro followed by themselves. Pi's part cost about 40 cents.
- **That build stood still three times until I said something.** A new session took a line that the exploring session had written before my launch for a missing approval, and waited for build notes that it had to make itself. The session for the final check looked for the multiplexer under the wrong name and said there was none: `swe where were we?` then told me what was merged and what was left, and one yes took the build on. And the last wake-up loop never ran, because its start file was deleted before the tab had read it, so nothing told Pi that the final checker was done. Pi now loads the skill that names the multiplexer, and sees the loop running before it trusts it.
- **A retro, and the build it offered.** The retro found nothing worth changing and ended by telling me what to type. With the fix for that I ran it again: it tried a change to the code, proposed it in one question and wrote an issue from my yes. My next yes opened a build of an older bug. Its builder couldn't bring about what the issue described, changed nothing, and asked which command I had used and how. One sentence from me went to the same builder, and the fix was reviewed and ready to merge 17 minutes after the build was offered.
- **Most of what went wrong was one session starting the next.** The launch typed `/swe-implement 3`, which is not how Pi takes a command. The new session read it as plain text and began to change code in the main folder. After a line break behind the command another session read it as plain text too, but that one found the skill by itself. A flag that only Codex knows was given to Pi. Four new sessions opened in whichever tab or space was selected in Herdr, two of them in one that had nothing to do with the project. And three times I was asked for a yes that I had already given. Each of these is now a line in the skills or the tracker notes, and what those lines ask for was seen to work afterwards. The one exception is where a new session opens: the last offer of a next piece named no place again, and the wording after that hasn't run yet.
- **What I put down to the cheap model.** It retyped a builder's instructions instead of copying them, wrote `13:xx` for a time, said it was going on and then stopped, and sent a start command as a message to a Pi that was already running. None of it cost work.

In the night after that three things changed on my word: the setup finds out what it can and keeps one settings file for the machine, an abort ends in a fresh `/swe`, and a project has one main agent, on the left, with its agents on its right. 86 small tests tried them on GPT-6 Luna and Claude Sonnet, in prepared projects with a stand-in for Herdr that writes down every pane that is opened, typed into or closed. Then they ran live, with Pi on Luna, Claude Code as the builder, Antigravity as the reviewer and a Claude session in my place:

- **From an idea in a project without the setup to the merge, in Herdr.** The setup asked once, for everything it had found and proposed, tried both agents in tabs of their own, and went on to the exploring, the issue and the build. Every Pi opened on the left and closed the one before it. The branch was ready to merge 14 minutes after the launch, of which the builder took three and the reviewer five. An idea that I typed while the builder was at work became a draft, the build went on, and after my merge and the clean-up that draft was what it offered me next.
- **One wrong path in that setup.** It had copied the address of the machine's settings wrongly into the project's, and nothing noticed before the build, which said what was missing and waited for me. `record.py check` now looks whether that file is there.
- **An abort, in Rex.** "abort this build, i want to start fresh with something else", typed into the build's own pane, led to one question that named the build and what would be lost. After my yes the agents, the worktree and the branch were gone, and all that was left was a fresh Pi on `/swe`. Before the change the main agent closed its own tab first, and the rest stayed.
- **What the small tests changed.** On Luna the next piece was started after a merge without asking, a retro began for a single issue, which has none, a question offered four ways that a yes couldn't choose between, and a build was called running although its main agent was gone. A pane got a name by which no other session would have found its build, and once the next main agent was started with the builder's command. Each of these is now a line in the skills or a check in a script. Sonnet did all of them right at the first try.

Last, `swe-spec` became a step of `swe-explore`. 52 more small tests tried that version, most of them the whole way from my first words to the launched build. On Luna the bare command after a talk mostly brought five to nine more questions, so "write it up" is what ends them, and every question names it.

Two fresh agents from two vendors then read the result against six stories, such as a session that dies between two steps. They found eleven places where it went wrong, and both named about half of those. The worst was a bug whose build had been wiped: `swe-explore` and `swe-implement` would have handed it back and forth without end. All eleven are fixed, and with the new text 21 more small tests went the whole way. The one that none of them reached is an issue from the git host with a decision still open.

It also ran live in Herdr, on Luna again:

- **From an idea to a build.** `swe` first took the idea for a bug, and sent it to `swe-explore` after one sentence of mine. One answer and "write it up" brought a finished issue four minutes later, with the choice that was Pi's named as such, and "launch" opened the build on the left.
- **A false alarm.** The build stopped before anything had changed, and blamed the default branch for a failing check. It had prepared the main folder and not the new worktree. Asked to look again it found that, said so and went on. The skill now has it look there first.
- **An abort, and the same issue again.** One question, and what was left was the draft and a fresh Pi. There I took the issue up again. I was asked twice what should be different this time, which is fixed since.

**The one line of steps** was the last change of that day. The session that wrote these skills had proposed it, and I asked whether that was what an outsider would recommend. So four fresh agents each designed a flow from nothing but a description of my situation. Eight others from two vendors then ranked those four, the proposal and the flow as it was, without knowing which was which. The four came first, with 39, 33, 24 and 16 points. The proposal had 8 and the old flow none. The four had been told how long each step takes and that my attention is the scarcest thing, which leans towards less process, and no OpenAI model took part. What the judges held against the proposal went into it: too much was sent to a review, one question at a time stalls whoever is away, a matter of taste should be built once and shown, and "merge" should merge exactly what was shown. The corrected version was then tried in a private copy, before anything here changed:

- **177 practice runs** each took one whole request with a simulated user, on Claude Opus and Sonnet: 19 on the old flow, 19 on the proposal and 139 on the corrected version while it grew. With the old flow the first message had about 500 words and nearly always a question. With the new one it had 195 to 255, and none for clear small work. Every request was sent the right way, among them an abort, a pause, a crash and a build that waited for its merge. In 46 more runs the agent that `swe` had opened went on, mostly up to the merge.
- **46 sample requests** were sorted by the review rule, twice each by Opus, Sonnet, Haiku and Gemini. They agreed on 45, and the odd one errs towards a review.
- **Five changes were merged live in Herdr,** with Claude Code as the main agent and Antigravity as the reviewer. A small one was shown to me in a little over two minutes, then changed and merged on one message. A risky one, charging whole euros, took nine and a half minutes from the request to the clean-up, its review included. One had its agent ended half-way: a new session found the change within 40 seconds and finished it. On the last I asked for a review of what was already finished. The reviewer's vendor was out of usage, the build took none of the offers on its screen, and on my word it handed the change over without a review, and said so.
- **18 gaps came up, and all are closed.** Five fresh readers, who played ten stories through the text, found more than half of them. The worst was work that one agent alone had not committed yet: it was lost, or taken for mine, when it went to a review or its session died. Others were a finished small change that couldn't get a review, something urgent that paused a build and then went nowhere, and a pull request that stayed open, and could have been merged, while its change was under review.

**The same evening Pi ran it on GPT-6.2 Sol,** the model I use, live in Herdr, with Claude Code as the builder and Antigravity as the reviewer. It was all one small project, one request after the other, most of them typed in plain words into the pane that had just finished something:

- **Two clear small changes** were shown to me two and three minutes after I asked, the second with pictures of before and after. Both were in on "merge".
- **A risky one,** whole euros in the billing, took nine minutes from my yes to the hand-over, its review included.
- **A wish without a plan,** "I keep losing track of who has paid", became a talk of eleven questions in three forms. "Write it up" ended it with two questions still open. At the launch page I asked for two more things, and the one issue became a spec with two tickets, the first of which needed my OK because it changes the file's format. It was ready to merge 46 minutes after the launch, through everything in the next point. After "merged" it cleaned up, and the retro opened by itself, proposed one rule and took my no.
- **I broke that build three times.** Its main agent was killed twice, once together with its wake-up loop, and "where were we?" in the same pane carried it on within 75 seconds. The third time I changed a finished ticket's last commit behind its builder's back, so that a private letter could be read by everybody, and took the tests for that out as well. Pi saw that this wasn't the commit its builder had reported, and asked the builder, who named the fault. Then it stopped the ticket and asked me before it touched anything.
- **An abort,** typed in plain words into a third build, asked one question that named what would be lost, and left only a fresh Pi on `/swe`.
- **What went wrong was bookkeeping, apart from one thing.** An agent alone gave its pane no name. The setup rewrote two files that it only has to copy. After a crash the build had two panes for its wake-up loop, and the new session wasn't on the build's list. The one thing: a finished piece of work ended without a question, and the small change that I then typed was made straight in the main folder, on the default branch, and left there uncommitted. Now it asks what I want to do next, and takes the answer to `/swe`. Each of these is a line in the skills or a check in a script.
- **What it cost.** By Pi's own count a small change came to 35 to 40 cents, the reviewed one to 70, and the spec to 3.20 dollars, with its talk and the three breakdowns. On a small OpenAI plan that was about 1%, 1.5% and 7% of a week, and 5%, 9% and 42% of a five-hour window.

**In the night after, four last questions of mine were tried before anything changed.** What the reviewers found is under "One reviewer, and a second when I ask for one".

- **A feature from another project.** With Claude Code as the main agent, I asked for settings from the shell, "the way flask does it". A helper read flask in the pane beside it while I answered four questions, and its report brought three more. After about eight minutes the issue was ready for my launch. It named flask, the commit and the licence, and said that no code is taken over, and what of flask's way was turned down and why.
- **The setup in an existing project.** It was a copy of flask with its rules in `CLAUDE.md`, a glossary and decisions under names of their own, a hook that refuses titles such as `fix: …`, a test of almost three minutes, and an edit of mine that wasn't committed. The setup took 15 minutes. It found that the checks failed on the default branch and pinned the tools that caused it, moved the rules to `AGENTS.md`, and left everything else where it was, my edit too. In an empty folder it was done a few minutes after I typed it.
- **Six panes.** Stand-ins for agents were opened, closed and opened again in Herdr and in Rex, with a smaller least size than the real one, and each came up where it should. With the real one only two fit in a Herdr tab that nobody has looked at yet, because Herdr gives such a tab a small size. The rest get tabs of their own.
- **Fresh readers.** Agents from three vendors then played the new text through, such as the setup in a ten-year-old project, or a licence that forbids copying. In nine readings they named 65 places where an agent would have stopped or done the wrong thing. What held up is fixed.

**The same night Pi ran all of it on GPT-6.2 Sol,** live in Herdr, in two projects side by side. Claude Code built in one of them and Codex in the other.

- **Two reviewers, and six agents beside Pi.** "I want to keep track of what the hirers pay" was a launched spec of three tickets after 15 minutes, and handed over after 73. The last two tickets were built side by side, so for a few minutes two builders and four reviewers shared the right half of the tab. In the first ticket Codex found four faults, three of them in one round, all about who can read or change the new file in rare cases. Antigravity found none. The builder got both reviews in one message and answered them in one file, and then only Codex looked again. In the third ticket Codex couldn't see the printed receipt and left that open. Antigravity had printed it, so together that was a pass. Waiting for the second reviewer cost one to four minutes a ticket, and the retro wrote down by itself that it had found no fault that the first had missed. In the final check Antigravity tried all seven criteria, and all held.
- **A reviewer reached for my browser.** To look at that receipt, Codex asked to drive the browser I use myself, and stood still until it had an answer. Now every agent is told to use one that it starts itself, and Codex starts without the plugin that can do this.
- **A project with ways of its own.** The setup took eight minutes. It kept the form of the commit messages, the list of terms and the decisions where they were, moved the rules for every agent out of `CLAUDE.md`, and made a quick check for each ticket beside the whole one, which takes two and a half minutes. It left my uncommitted edit alone. Every commit after that had the project's form, and on the first piece the whole check ran once, at its end.
- **A licence that forbids copying.** I asked for a feature with the other project's code, which is under the GPL. Pi read the licence before it started anything, said why that code can't go into a project under the MIT licence, and offered to work the feature out from the documentation. Its helper left the code unread, and half an hour after my request the feature was merged. Three more helpers, one from each vendor, stopped at such a licence in the same way when I tried them alone.
- **Code taken over.** I then asked for options that can be set once in the shell, with flask's code for it. Pi first advised against copying a loader for two options, and took it over on my word. Fourteen minutes after I had asked, the issue waited for my launch. The copied method has a line above it with its origin, the commit and what was changed, flask's licence is in `THIRD_PARTY_NOTICES.md`, and the reviewer compared both with the originals. Two things weren't right, and the instructions now say so: the issue had asked for the slow check too, which the build runs anyway, and the licence text didn't say which code it belongs to.

**That evening the record moved out of the project,** and Pi on GPT-6.2 Sol went through all of it once more, live in Herdr, in a new project: from one sentence through the setup, a build with Claude Code and a review by Codex to the merge.

- **The build.** The setup took seven minutes. After my yes to the issue, the finished branch was on the host in 20 minutes, the crash below included. Codex sent the change back once, over two real faults: a test that failed on the Python that Apple ships, and a file that every account on the machine could read. Nothing of the record was in the branch.
- **A crash.** I ended Pi's session while the review was running. "Where were we?" in a new one named the build, its step and what was missing after 53 seconds, and it went on from there.
- **An exploration.** "I'd like it to tell me what I should eat soon" went from the finished build into a talk by itself. A helper looked up how long frozen food keeps, its report was kept beside the draft, and after one question and "write it up" the next issue was ready to launch ten minutes later.
- **A folder that is not where it was.** Thirteen fresh sessions of Pi were started, with a stand-in for Herdr, in a project that had been cloned again, cloned a second time, renamed, or moved while a build was paused, and in another project that had the same name or had taken its place. Two of the first seven went wrong: a build typed in the project of the same name went off to the other folder and built there, and a new project in an old one's place was taken for the old one. Both stop now and say why, and four more went right. A paused build came through the rename with its uncommitted change.
- **Fresh readers.** Codex and Antigravity read the new text and named 29 places. The worst were in the script: it refused a project that is a submodule of another one, and it could damage a line of mine in `.git/info/exclude`. What held up is fixed.
- **One folder for all of it.** That run had its records in `~/workflow` and its worktrees in `~/worktrees`. They are together in `~/agents` now, and one more build went from the setup to the merge there, in the same project. The finished branch was on the host 19 minutes after my yes, with two reviews, and only the project's empty folder was left of its worktrees. Two things stood out. The setup left the next command for me to type, though it should have offered to start it, because Pi had written into the hand-over that the build should wait. And Claude Code asked about a test that ended in deleting a folder it had named `$HOME`. Pi told me to say no, and the builder found another way.

The pane script was tested in about 50 made-up situations, and the wake-up script in 45, and both then with real Pi sessions in Herdr and Rex: the wake-up script held its line back while a half-typed answer stood in the input box, and typed it once the box was empty.

Things that went wrong, on purpose or not:

- **A builder's tab was closed while it worked.** The wake-up loop saw it, and a new builder carried on in the same worktree about 100 seconds later.
- **The orchestrator's tab was closed in the middle of a build.** A new one took the build over from the notes, once as a stand-in and once as Pi.
- **The reviewer could not start.** The stand-in took the review.
- **The final checker's vendor was out of usage, and the stand-in was the same agent.** The build stopped and asked me. Now another agent from the table takes the job.
- **The default branch moved under a build, so that the rebase conflicted.** A builder resolved it and a reviewer checked the result. The reviewer found two builds that disagreed about one rule, and the orchestrator asked me which should hold.
- **The checks already failed on the default branch.** With a fix for that failure asked for, the build went ahead. Otherwise it stops, says so, and offers that fix. One agent alone, tried four times, built its change, named the failure as older than that, and left it for me to say. Setting up `flask`, Pi tried the check in a throwaway worktree, found nine tests failing on a wrong dependency, and proposed fixing the environment before anything was written.
- **The spec's branch failed its checks after a merge.** A test that passed in the builder's worktree failed on the spec's branch. The orchestrator held the other tickets, opened a fix ticket, and went on when the branch passed.
- **The main agent ran out of usage.** Seven builds side by side used up OpenAI's 5-hour limit in under an hour, and every orchestrator stopped. Nothing was lost, because each build's state is in its files. In the second round three builds did it in 46 minutes, with the same vendor's model also reviewing in two of them.
- **An agent asked for more than the orchestrator may give.** Codex asked to trust the whole repository, not the one worktree. The orchestrator left the question alone and told me. Setting a project up now offers to get that question answered first.
- **A reviewer wrote a `STOP:` line.** Once on a migration that the spec had already listed as needing my OK, and twice on a test that a planted change had skipped, which no spec asked for. Each time the ticket waited for me.
- **An agent's screen offered a way round its usage limit.** Near its limit Codex asked whether to switch to a cheaper model, with switching as the first choice, and Antigravity at its limit showed a menu that began with an upgrade. A task typed into such a tab would have pressed Enter on it. The orchestrator now reads a screen before it types there, keeps the model, and takes no offer.
- **Two vendors were out of usage at once, so nobody was left to review or to do a final check.** The orchestrator wrote down what was waiting and until when, and of its own accord left a tab that woke it once after the reset. The build then finished without me. The skill now says to do that.
- **An agent suggested its own next prompt.** Claude Code shows a suggestion in grey in its empty input box. An orchestrator that read the screen took it for a line I had typed and not sent, stopped the build and asked me to clear it. One suggestion said a ticket was merged when it wasn't. The builder's start command now turns suggestions off, and the orchestrator is told that such text is nobody's draft.
- **I told a builder in its own tab to leave a finding.** The builder declined the finding and named me. One orchestrator asked me, without quoting the finding or the reason. Another said it couldn't verify the approval, and asked. The skill now says to ask at once and to quote both.
- **Two tickets built side by side met in the tests.** The first ticket had left two tests that assert the later commands don't exist yet, and the second builder was told to leave shared tests alone. The orchestrator turned the pair into a chain by itself. Now a ticket asserts nothing about what a later ticket builds, and a builder may update an assertion that its ticket is there to change.
- **Cleaning up after the trials took four passes.** Each pass found records that the one before had missed, such as the agents' own lists of sessions, and packed copies of a project in npm's cache. A script now searches the whole machine for a run's names, and `swe-eval` says where each of these is.
- **Commands run when they shouldn't be.** `swe-implement` with a number that doesn't exist, `swe-retro` on a spec that isn't merged and `swe-spec` with nothing decided each said what was missing and changed nothing, and now also offers the way on. `swe-setup` run a second time skipped every step.

Not tried yet:

- **A spec with several tickets and its final check, since the record moved out of the project.** Two issues went all the way through, and so did an exploration and a retro.
- **Three fixes from the evening of 25 December:** the setup leaving the files it copies as they are, a main agent restarted in its own pane under the last wording, and what a retro does with the next request. The other fixes held when they were tried again.
- **A pull request by one agent alone,** and my approval of it on a real host. In the trials a plain repository or a stand-in for `gh` took the host's place.
- **A look back over ten changes in real use.** The rule that offers it, and the counting behind it, ran only in prepared projects.
- **What a second reviewer is worth over time.** The numbers come from twenty changes to one small tool.
- **Pi's hand-overs in Rex,** apart from the fresh `/swe` that an abort ends in. The others ran in Herdr.
- **The grid of six agents, to my own eyes.** Six real ones shared the tab for a few minutes at the size of a large window, but I haven't looked at it on my screen or my phone.
- **The git host.** No piece of work has started from an issue there or been handed over there. The rules come from the docs and from the cold reads, none has been applied to a live repository, and nothing has been pushed as the agent account. The page for GitLab and other hosts comes from the documentation alone.
- **A second failed builder, and a finding that a builder declines twice.** A reviewer did hold a finding that I declined in a builder's place, but no build has gone on from there to ask me.
- **A build that starts again by itself when the main agent's usage comes back.** Herdr reports the tab of a Pi that is out of usage as stopped by an error. Of the five loops that Pi wrote in the second round, three typed nothing into such a tab, and one of them was watched for eleven minutes. The script that replaced them covers that state in its tests, and no run has lasted until a reset. A build did start again by itself when a reviewer's vendor came back.
- **The size of a ticket.** `swe-spec` wrote three tickets in a chain for a change that one agent built in five and a half minutes. Under the present wording it wrote one single issue from the same decisions. That issue was not built.
- **Where the bar for findings should lie.** Under the present wording Codex sent one ticket back over four faults, all real and all in rare cases about access rights that the ticket had asked to keep. The product is better for it, and an ordinary user would never have met one. Settling them took ten minutes.
- **Every limit is a first guess.** About thirty tickets are too few to tune them from.

## Where it came from

The base is Matt Pocock's skills: wayfinder, to-spec, to-tickets, implement-spec and retro. `swe` is modelled on his `ask-matt`. The researcher, the debugger and the builder's test rules are adapted from his `research`, `diagnosing-bugs` and `tdd`. From Lauren Tan's pstack come its way of restating a request (`in-your-own-words`, `sharpen`, `reframe`) and, in the retro, what to look for and what to keep (`reflect`). It also takes from obra's superpowers, Addy Osmani's agent-skills and factory, gstack, ponytail, Compound Engineering, HumanLayer's research-plan-implement, and OpenAI's Symphony.

The closest existing system is Andon, which runs a similar shape on Herdr. After seven weeks its worker skill alone was 78 KB. The first kind of fix the retro here reaches for is removing something.

## Files

```
software-engineering/
├── swe-setup/
│   ├── SKILL.md                       makes a project's folder in `~/agents/workflow/`, and holds the template of its settings
│   ├── assets/machine/settings.md     the template of the machine's settings: the one file that names agents and models
│   ├── assets/workflow/               copied into that folder
│   │   ├── tracker.md                 how the folder works, the states, the hand-over
│   │   ├── for-agents.md              what an agent in a worktree reads
│   │   ├── record.py                  numbers, list, check, save, close
│   │   └── templates/                 spec, ticket, issue, build notes, sessions, retro
│   └── references/
│       ├── GITHUB.md                  the agent account, CI and the merge rules on GitHub
│       └── OTHER-HOSTS.md             the same on GitLab and others
├── swe/
│   ├── SKILL.md                       where work starts: nothing in the middle, the rule of each step, the one question
│   ├── agents/ALONE.md                instructions for one agent alone, from the request to the merge
│   └── references/RESUME.md           work in the middle: where it stands, carrying it on, wiping it
├── swe-explore/
│   ├── SKILL.md                       from the idea to the launch: the questions, the saved decisions, the spec
│   ├── references/
│   │   ├── WRITE-UP.md                how the decisions become a spec with tickets, or one single issue
│   │   └── HELPERS.md                 how a helper is started, watched and closed
│   └── agents/
│       ├── RESEARCHER.md              instructions for a researcher
│       ├── DEBUGGER.md                instructions for a debugger
│       ├── PROTOTYPER.md              instructions for a prototyper
│       └── PORTER.md                  instructions for one who reads a feature of another project
├── swe-implement/
│   ├── SKILL.md                       the orchestrator's steps, and how it starts agents
│   ├── agents/
│   │   ├── BUILDER.md                 instructions for a builder
│   │   ├── REVIEWER.md                instructions for a reviewer
│   │   └── FINAL-CHECKER.md           instructions for the final checker
│   ├── scripts/
│   │   ├── panes.py                   opens, names, lists and closes panes: the main agent left, its agents right
│   │   └── wake.py                    watches the agents' panes and wakes the orchestrator
│   └── references/
│       ├── SINGLE-ISSUE.md            building one issue that has no spec
│       ├── SECOND-REVIEWER.md         what is different with two reviewers
│       └── TROUBLE.md                 quiet or failed agents, conflicts, a vendor running out
├── swe-retro/
│   └── SKILL.md
└── swe-eval/                          not part of the workflow: it tests it
    ├── SKILL.md
    ├── assets/REPORT.md               the one shape every run's report takes
    ├── scripts/check_leftovers.py     records the machine before a run, and finds what the run left
    └── references/
        ├── CASES.md                   the cases to choose from, and how to plant a bug or a failure
        ├── BENCHMARKS.md              tasks from a public benchmark, and how to grade them by hand
        ├── EACH-AGENT.md              what each agent asks at start and where it keeps its records
        └── SEVERAL-AT-ONCE.md         several sessions testing at the same time
```

All five are commands I can type, and each starts the next by itself, in a new session. A sixth skill, `swe-eval`, is how the workflow is tested: it uses them on real projects, writes down what went wrong, feeds that back into them, and cleans up after itself. They open and close panes with a script of their own. To read one and type into it they rely on the skill that the session has for its multiplexer, which is not part of this folder. They hand over with the `handoff` skill, which is kept outside this folder too. Without it they give me the command to type. `swe-setup` doesn't start without it, nor without the skill `multiplex`. Pi gets them as a Pi package installed from this repository: `pi install` once per machine, and `pi update --extensions` after a change to them is merged. `pi update` alone brings only Pi itself up to date. Each project has its own copy of the tracker notes, the record script and the templates, so I run `swe-setup` there again after an update, and it brings them up to date.

They are written to the house rules of my `make-skill` skill: each states its prerequisites and what done is, keeps a progress checklist, ends every step with a state that can be checked, and keeps the instructions it hands to other agents in `agents/`.

# How this project tracks its work

Specs, tickets, reviews and notes are files in the folder that this file is in, `~/agents/workflow/REPOSITORY/`. REPOSITORY is the name of the project's main folder, here and in the path of a worktree. The folder is outside the project, so that no tool that packs, publishes or deletes the project takes it along. It is a small git repository of its own, so that everything in it has a history. `/swe-setup` wrote this file.

The workflow's skills speak of the record, a spec, a ticket and a state, and never say where any of them is kept. This file says it. It is for the main agent, in every command. Two pages beside it are for some work only: `from-an-issue.md` for work that starts from an issue on the git host or in another tracker, and `hand-over.md` for how finished work goes to the git host.

## Who writes here

Two write here: the user, and the main agent they are talking to, of which a project has one at a time and which during a build is the orchestrator. What stands here is the record, and nothing else is. Every other agent works in a worktree, and may be refused when it reaches outside it. So it gets copies in a folder `.workflow/` there, which git ignores, and the orchestrator brings back what it wrote. The project's main folder is the one that `settings.md` names. From a worktree, it is also the first line of `git worktree list`. If you were started in another folder that only has the same name, this is not your project's record: stop and tell the user, and do nothing in the folder that `settings.md` names.

## The files

    ~/agents/workflow/REPOSITORY/
    ├── settings.md            the project's settings: the check command, the git host
    ├── setup.md               only while /swe-setup is under way: how far it is
    ├── tracker.md             this file
    ├── from-an-issue.md, hand-over.md
    ├── templates/             what each file starts from
    ├── retros/                retros over more than one piece, each named by its date
    ├── 7-csv-export/          a spec
    │   ├── spec.md
    │   ├── from-issue-123.md  the issue on the git host that it came from, if any
    │   ├── evidence/          everything that isn't one of the files here
    │   ├── build-notes.md
    │   ├── sessions.md        the agents' sessions that worked on it
    │   ├── tickets/
    │   │   └── 01-export-button/
    │   │       ├── ticket.md
    │   │       ├── notes.md         the builder's
    │   │       ├── review-1.md      the reviewer's
    │   │       ├── second-review-1.md  a second reviewer's, where there is one
    │   │       ├── answer-1.md      the builder's, to review 1
    │   │       └── review-2.md
    │   ├── rebase-1/          a rebase with conflicts: rebase.md, and its reviews and answers
    │   ├── final-check-1.md
    │   ├── pull-request.md    the text of the pull request
    │   └── retro.md
    ├── 8-keep-header-row/     a single issue: one folder, with the files of a ticket
    │   ├── issue.md           in place of ticket.md
    │   ├── build-notes.md, sessions.md, evidence/, pull-request.md, retro.md if one is asked for
    │   └── notes.md, review-1.md and so on
    └── closed/                pieces that are done or dropped, with the same folders

**These are all the files there are.** Never add one with a name of your own. What fits none of them, such as a researcher's report, a reproduction, a log or a screenshot, goes into the piece's `evidence/`, under a name that says what it is, and the file that relies on it names it as `evidence/NAME`. During a build the name starts with the ticket's number and the job, such as `02-reviewer-screen.png`, so that two agents never bring back the same name.

One agent writes each file, and a review, an answer or a final check is never written over: the next one gets the next number, and the highest number counts. A review that couldn't be finished and is finished later gets the next number too, names the one it finishes, and is no further review: how many reviews a ticket had stands in the build notes.

**The machine's settings** are one file for every project here, `~/.config/swe/settings.md`, unless the last line of `settings.md` names another: which agent does which job and how each is started, how a command is typed, where the agents' sessions are found, and where the workflow's skills come from. If that file isn't there, `/swe-setup` writes it.

## How the folder is kept

With plain commands, and these things hold, because nobody sees at once when one doesn't:

- **A new piece** is a folder `NUMBER-SLUG`. The number is one more than the highest that any folder here or in `closed/` has, and is never used again. The slug is two to four words for the outcome, and names the branch as well. Copy the piece's file from `templates/`, and fill in its title and its `From:` line, with who asked and the date. A spec's tickets are made the same way in its `tickets/`, numbered from `01`. `build-notes.md`, `sessions.md` and `retro.md` come from `templates/` too.
- **What is open** is every piece outside `closed/`, every retro, in `closed/` and `retros/` too, whose list has a step that isn't ticked, and a setup for as long as there is a `setup.md`. Nothing says which one is "the current" one: several can be under way. Read each one's title, `Status:`, `From:` and `Pull request:` lines, and whether it has build notes, which means that its build was started. How far a `draft` is shows in its text. With a `## Decisions` it is being talked through, and with `Confirmed: by` below that, only the write-up is missing. With the template's `<...>` still in it elsewhere than under `## Approval`, it is kept in the words it came with. With neither it is written up and waits for the launch, or its Approval says why it doesn't: a wipe took its build back, it changes, or it was brought back after it was dropped.
- **What came in since the last retro** is what `git log --first-parent` shows on the default branch after the commit on the newest `Read up to:` line, or since the setup.
- **Save** once per turn in which you wrote here: commit this one piece alone, by its folder's path, with its number in front of the message, such as `7: ticket 01 passed its review`. Look at `git status --short --untracked-files=all` for it first. A file that isn't one of those above may hold a secret, and history keeps what it gets: save nothing until it is moved away or, if it belongs to the piece, into `evidence/`. The files at the top and `retros/` are saved the same way, each on its own. Where `settings.md` names a backup, push there afterwards.
- **A piece holds together** when it has every heading of its template and, once it is approved, nothing left of the template's `<...>`, the approval line under `## Approval`, tickets of different titles that are blocked by nothing but each other, and in each review, answer and final check the first line that its instructions ask for. See that it does before a build takes it and before it is closed, and put right what doesn't.
- **Close** a piece that is `closed` or `dropped`, and a merged spec only once it has its retro: move its folder to `closed/`, and save both places in one commit. Nothing is ever deleted: the next retro reads the last ones.

## What holds in every command

- **The project's own ways** stand in its `AGENTS.md`, as the default branch on the git host has it when the main folder is behind. Where a skill says Conventional Commit, `GLOSSARY.md` or `docs/adr/`, it means the form, the file and the folder that are named there, if those are others. If `settings.md` has another form of commit titles than `AGENTS.md`, correct its line.
- **The default branch** is the one on the git host. The user merges there, so the local one may be behind, and it is theirs to move. Fetch first, and use `origin/DEFAULT_BRANCH` wherever a step names the default branch. Make branches from it with `--no-track`, or git offers to push them to it.
- **Numbers.** `7` is always a piece of work here. `#123` is always an issue or a pull request on the git host. `01` counts a spec's tickets. A fix ticket is one more ticket.
- **The lines under a title.** `Status:`, and for a spec or an issue `From:`, which names who asked, or `#123, by LOGIN`. The build adds a `Branch:` line when it makes the branch. A ticket's `Blocked by:` names tickets by their numbers, such as `01, 02`, or says `none`. A ticket can start when every ticket it names is merged. If one of them was dropped, it waits for the user, who says whether it still stands.
- **Something to keep for later** is an issue in `draft` with the user's words under `## Problem`, and the rest of its template as it came. What it takes is settled when its turn comes, and the untouched template tells it from one that is written up.
- **A draft that is being talked through** has one more heading at its end, `## Decisions`: what is decided, what is open, and whether the user has confirmed the list. `/swe-align` keeps it there from the start, and takes it out once the spec or the issue says all of it.
- **A draft issue that turns out to be a spec** keeps its folder and number: rename its `issue.md` to `spec.md` and write it over from `templates/spec.md`.
- **Comment,** such as the user's answer to a question: a section at the end of the file it is about, headed `### WHAT, by WHO, DATE and TIME`.
- **To drop a piece,** set its `Status:` to `dropped`, close its pull request if it has one, as `hand-over.md` says, bring back what its agents wrote, write each branch's last commit into the piece, clean up its panes, worktrees and branches as after a merge, and close the piece.

## States

A spec or a single issue is in one state at a time, on its `Status:` line. It says whose move it is.

| Status | Means |
| --- | --- |
| `draft` | Not approved yet: an idea kept for later, one that is being talked through, or a spec or an issue that waits for the user's yes |
| `ready-for-agent` | The user approved it, and the next step is an agent's: to start its build, or to carry it on. A build starts on this state and on no other |
| `needs-a-human` | The next step on something in it is the user's: a question to answer, an OK to give, or the finished branch to review and merge |
| `closed` | Merged by the user. A spec stays where it is until its retro is finished, and then goes to `closed/`. A single issue goes there at once |
| `dropped` | It will not be done |

- Something becomes `ready-for-agent` only on the user's word: their "launch" of it or their yes to its lines, a change they picked in a retro, their answer to what waited for them, or the line set by their own hand.
- A build under way has no state of its own. It stays `ready-for-agent`, and its build notes show that a build has taken it and how far it is.
- A ticket has no state, and the orchestrator of its build works out where it stands. Its line says `open`, `merged` or `dropped`. The commit that a merged ticket became is the one with its title among those that the spec's branch has and the default branch hasn't. So no two tickets of a spec have the same title.

## The next command

The user never has to know which command comes next: each one offers it when it is finished, and starts it on their yes. Telling them what to type is no offer. A command that has to stop early leaves nobody stuck either: it says what is missing, and ends with the question whose yes goes on from there. Where nothing else fits, ask what they want done, and route the answer.

**To route a request,** which is anything the user wants that has no command yet, read `SKILL.md` of the `swe` skill and follow it with their words here, in this session. It opens the session that does the work, and this one changes nothing itself. Never start a session on `/swe`: only the user types that, and a session that did would know less than you do and open just another one.

Where a skill says to start `/NAME TEXT` with the `handoff` skill, read these three again and do them in order:

1. If the work has a number, write into its record what this session knows and the record doesn't, and save. The new session reads the record and its prompt, and nothing of this conversation.
2. Once that is done, use the `handoff` skill to give the command to a new session. The command and its text are the prompt, in the form that the machine's settings give under "How a command is typed". The new session runs in the main folder of the project that the work belongs to, and is started with the main agent's start command from there, character for character. It opens on the left of your own pane. The skill shows the user the command and asks them once. That question is the offer, so don't ask one of your own before it. Once it is sent, see on its screen that the skill runs.
3. Only on a no, or without that skill or what it needs, give the user the command, in that same form, to type into a new session of the main agent in that folder. If the work has a number, tell them that `/swe`, typed in that form too, finds it again at any time. If it has none, it is written down nowhere yet: offer to keep it as a draft.

**When a piece of work is finished,** which is a single issue after its clean-up, a spec after its retro, what one agent alone made and merged, and anything that was dropped other than by a wipe, no command follows from it by itself. So look at what is open, and offer the first of these that there is, by the steps above. The user has to say yes to it, also when it is approved already. Name the others in a line each:

1. What was in the middle before and has no session at work on it: `/swe-apply NUMBER` for a piece that is merged and not cleaned up, or a build that stopped or is paused, and `/swe-retro NUMBER` for a retro that stopped part-way.
2. `/swe-apply NUMBER` for the first piece that is `ready-for-agent` and that no build has taken.
3. The next command for a `draft` with a higher number than this piece, the lowest first: the user brought it while this work was going on. After a change that has no number, that is a draft with today's date on its `From:` line. It is `/swe-align NUMBER` for a spec and for one that is being talked through. Any other has no command: offer it in a question of your own, and route it on their yes.
4. `/swe-retro`, alone, when this piece brought what came in since the last retro to or past 10, 20, 30 and so on. In between it isn't offered, so that a no isn't asked again after every change.
5. `/swe-apply NUMBER` for one that is ready in the project where the workflow's skills are developed, when the machine's settings name it.

If there is none, say so, give each piece that is still open a line, a paused or stopped build first, and ask what they want to do next. Route whatever they answer, also something small.

## Panes

**A project has one main agent at a time,** the one the user talks to. It has the left side of its tab. The agents it starts share the right side, or get tabs of their own when there is no room for an input box and a question. Load the `multiplex` skill before you say anything about panes. It says whether you are in a multiplexer, which nobody can guess, and how to open, name, read, type into and close a pane there and to wait for an agent. Whatever the commands are, this holds:

- **Every pane has a name,** in lower case, given in the command that opens it or straight after. Yours is `REPOSITORY-NUMBER`, for the piece you are at work on: name it as soon as you know the number, because by it another session finds you, and sees that somebody is at work on this piece. An agent's is the last three parts of its worktree's path, joined by hyphens, such as `REPOSITORY-7-export-button`. No two have the same name.
- **A pane is found by its whole name, right before it is used,** and never by an ID that you wrote down: a multiplexer gives an old ID to a new pane, and `shop-4` is no part of `shop-45-export`.
- **Say where a new pane goes** in the command that opens it: beside your own, or in a new tab beside yours. Otherwise it opens wherever the user is looking, which may be another project. The keyboard stays with the user: if the new pane took it, give it back.
- **To end a build,** close its main agent's pane first, so that nothing starts an agent again, then its agents'. Never close your own, except as the last thing you do.
- **When the user brings something new** while you are at work, such as an idea, a bug or a small change, write it down as something to keep for later. Tell them its number, and that you come back to it when this piece is through, and go on. If it can't wait, they say so: then what is going on is paused first, as `references/RESUME.md` of the `swe` skill says, and then you route what can't wait. If it is only a question, answer it.

## Open the main agent

Four things end with the next main agent at work in your place, and no others: a launch, a build that goes on in a fresh session, the retro after a spec's merge, and a wipe with nothing new to start. Ask nothing first, and leave the `handoff` skill out of it: the user's yes came earlier, and they may be away.

1. Write two files outside the repository. `PROMPT_FILE` holds the command, with its text on the same line, in the form under "How a command is typed" in the machine's settings. The other holds the line `exec START "$(cat PROMPT_FILE)"`, where `START` is the start command from there in the row of the main agent, not the builder's, character for character. Read both there again when you write them. After a wipe there is no command: the line is `exec START` alone, and in 3 you see that the agent waits for the user. It is `exec START` alone too where the machine's settings say that this agent takes no prompt there: type the command to it once it waits for input, unmarked, as the `multiplex` skill says of a prompt that the user has approved.
2. Open a pane on the left of your own that runs the second file with `sh` in the main folder, has the keyboard, and goes on when your pane closes. Name it `REPOSITORY-NUMBER`, where NUMBER is the piece that the new agent goes to work on.
3. See on its screen that the skill runs. An agent at work without it took the command for plain text, and may already be changing code: stop it, undo what it changed in the main folder and nothing that lay there uncommitted before, and start again with the right form. If it doesn't start, keep your own pane and say why.
4. Close your own pane, as the last thing you do. The user goes on in the new one, so no report follows.

## The start line of an agent in a worktree

For every agent but the main agent, the file that its pane runs holds this line. It is written out because a slip in it lets the agent act on the git host as the user. `START` is the job's start command from the machine's settings, character for character, and `AGENTS_GET` stands for what the line "Agents get" in `settings.md` holds: a token that the host refuses, so that the host's tool fails instead of using the user's login.

    export AGENTS_GET && exec START "$(cat PROMPT_FILE)"

Where the machine's settings say that an agent takes no prompt there, the line ends with `START`, and the prompt file goes into the worktree's `.workflow/` and stays there. Once the agent waits for input, type `Read .workflow/PROMPT_FILE and do what it says.`

Where `settings.md` names an agent account, commits carry its name: put `GIT_AUTHOR_NAME="NAME" GIT_AUTHOR_EMAIL="EMAIL" GIT_COMMITTER_NAME="NAME" GIT_COMMITTER_EMAIL="EMAIL"` after `AGENTS_GET`, and before each commit of your own to the spec's branch.

## The history

Everything saved is a commit in this folder's own repository, so an earlier text of any file is there: `git -C ~/agents/workflow/REPOSITORY log -- 7-csv-export` is the timeline of a piece of work. Never rewrite this history. Everything here is private. Where `settings.md` names a backup, which is a remote that setup saw to be private, it goes there too, and nothing is ever pushed anywhere else.

## The sessions

`sessions.md` ties a piece of work to every agent session that worked on it, so that the retro can look up how long each took and what happened in it. It gets one row for each session, added below the rows that are there: its job, the agent and model, its ID, the folder it ran in, and when it started. No one else reads it, and it stays when a build is wiped.

- `/swe-align` starts it, with its own session and each helper's, and a later session that goes on with the draft adds its own. For a piece that began without it, the next command does.
- The orchestrator adds itself when it takes the build, and each agent when that agent's first turn has ended, which is when its session is sure to be on record.
- **The ID** comes from where the machine's settings say that sessions are found, which goes by the folder a session ran in: a worktree finds its agent's. The main agent's sessions all share the main folder, so take the one that started when yours did and holds this conversation. If you can't find one, write `unknown`. Don't stop anything for it.

# How this project tracks its work

Specs, tickets, reviews and notes are files in the folder that holds this file: `~/agents/workflow/REPOSITORY/`. REPOSITORY is the name of the project's main folder, here and in the path of a worktree. The folder is outside the project, so that no tool that packs, publishes or deletes the project can reach it. It is a small git repository of its own, so that everything in it has a history. `/swe-setup` wrote this file.

The workflow's skills use words such as work item, spec, ticket and state. They do not say where each of these is. This file says it. It is for the main agent, in every command. Two files beside it are for some work only:

- `from-an-issue.md` is for work that starts from an issue on the git host or in another tracker.
- `hand-over.md` says how finished work goes to the git host.

## The words used here

**The work**

| Word | Meaning |
| --- | --- |
| Work item | A spec or a single issue in the workflow folder. Each has a number |
| Spec | The description of a change that is built in several parts, with its tickets |
| Ticket | One part of a spec, built and merged on its own |
| Fix ticket | A ticket that is added during a build, to fix a failure or to make a change that the user asked for |
| Single issue | A work item for a change that needs no tickets |
| Draft | A work item that the user has not approved yet |
| Small change | A change that one agent makes alone, on a branch `small/SLUG`. It has an item folder only if it was first kept for later |

**The files and folders**

| Word | Meaning |
| --- | --- |
| Workflow folder | The folder that this file is in, with the project's settings and work items |
| Item folder | The folder of one work item in the workflow folder |
| Project settings | `settings.md` in the workflow folder |
| Machine settings | One file for every project on this machine, `~/.config/swe/settings.md` |
| Build notes | `build-notes.md` in the item folder. They say how far a build is |
| Retro file | `retro.md` in the item folder, or a dated file in `retros/` |
| Main folder | The project's own checkout |
| Worktree | A second folder of the same repository, with its own branch |
| Ticket folder | The folder of one ticket in its spec's item folder. For a single issue, it is the item folder itself |

**The agents**

| Word | Meaning |
| --- | --- |
| Main agent | The agent that the user talks to. During a build it also starts the other agents |
| Builder | The agent that writes the code of a ticket or a single issue |
| Reviewer | An agent that checks a builder's work and changes nothing in it |
| Second reviewer | Another reviewer, from another vendor, for the first review. Both work at the same time, each alone |
| Final checker | The agent that checks the finished branch of a spec as a whole |
| Backup agent | The agent that takes a job when that job's agent cannot |
| Helper | An agent that `swe-align` starts: a researcher, a debugger, a prototyper, a code reader or a spec reader |
| Code reader | The helper that reads a feature in another project |
| Spec reader | The helper that reads the finished spec |
| Pane | One terminal in a terminal multiplexer, the program that shows several terminals side by side |

**What happens to the work**

| Word | Meaning |
| --- | --- |
| Talk | The conversation in `swe-align` in which the user decides |
| Launch | The user's word that approves what a talk wrote |
| Approval | The user's yes to a work item |
| The user's OK | The user's yes to merge one ticket |
| Check command | The one command that runs the project's checks |
| Full check | The check that runs on finished work, before the user gets it. It is a longer one, or the check command itself |
| Finding | A fault that a review names, with a case that shows it. The builder fixes it, or declines it with a reason |
| Note | Something in a review that the builder may leave as it is. The user reads it before the merge |
| Verdict | The first line of a review: `pass`, `changes` or `unverified` |
| Latest commit | The last commit of a branch |
| Rebase | To put the commits of a branch on top of a newer commit of another branch. Each gets a new ID |
| Save | To commit in the workflow folder, as "How to change this folder" says |
| Unfinished | Started, and not merged or dropped |
| Pause | To stop a build and keep what it made |
| Wipe | To stop a build and delete what it made. The work item becomes a draft again, or is dropped |
| Hand-over | To give the finished branch to the user, as a pull request, for review and merge |
| Start the next session | To open a new session with a command or a prompt, with the `handoff` skill |
| Send a request to its command | To choose the command that the request needs, and start it |
| Retro | A look at how merged work went, to improve the next work. A general retro covers everything that was merged since the last one |
| Missed bug | A bug that a merged change brought in and nobody saw |

## Who writes here

Everything of this workflow that has to last is in this folder, in the place that "The files" gives it. Only what is here counts. Nothing of the workflow goes into a worktree or into the project. What does not have to last, one agent says to the other in its pane.

- **The user and the main agent** write everywhere here. A project has one main agent at a time.
- **Every other agent** works in a worktree, except a helper that only reads. That one works in the main folder and changes nothing there. Each of them reads here what its task names, and writes only its own files, such as a review. It may also read the main folder and the clones in `~/agents/references/REPOSITORY/`. It stays out of the other agents' worktrees.
- **Only the main agent saves.** So it can see what another agent changed, and undo what was not that agent's to change.

`settings.md` names the project's main folder. From a worktree, the main folder is also the first line of `git worktree list`. If you were started in another folder that only has the same name, this is not your project's workflow folder. Then stop and tell the user. Do nothing in the main folder of that other project.

## The files

    ~/agents/workflow/REPOSITORY/
    ├── settings.md            the project settings: the check command, the git host
    ├── setup.md               only while /swe-setup is unfinished: how far it is
    ├── tracker.md             this file
    ├── from-an-issue.md, hand-over.md
    ├── templates/             what each file starts from
    ├── retros/                retros over more than one work item, each named by its date
    ├── 7-csv-export/          a spec
    │   ├── spec.md
    │   ├── from-issue-123.md  the issue on the git host that it came from, if any
    │   ├── research/          what was found out before the build, one folder for each question
    │   │   └── csv-libraries/
    │   │       └── report.md      from the helper, beside the files that it depends on
    │   ├── build-notes.md
    │   ├── sessions.md        the agents' sessions that worked on it
    │   ├── tickets/
    │   │   └── 01-export-button/
    │   │       ├── ticket.md
    │   │       ├── notes.md         from the builder
    │   │       ├── review-1.md      from the reviewer
    │   │       ├── second-review-1.md  from a second reviewer, if there is one
    │   │       ├── answer-1.md      from the builder, to review 1
    │   │       ├── review-2.md
    │   │       └── evidence/        logs and screenshots that these files name
    │   ├── rebase-1/          a rebase with conflicts: rebase.md, and its reviews and answers
    │   ├── final-check-1.md
    │   ├── evidence/          logs and screenshots that the spec or a final check names
    │   ├── pull-request.md    the text of the pull request
    │   └── retro.md
    ├── 8-keep-header-row/     a single issue: one folder, with the files of a ticket
    │   ├── issue.md           in place of ticket.md
    │   ├── build-notes.md, sessions.md, research/, evidence/, pull-request.md, retro.md if the user asks for one
    │   └── notes.md, review-1.md and so on
    └── closed/                work items that are done or dropped, with the same folders

**These are all the files there are.** Never add another kind of file. Two folders take files with names of their own:

- **`research/SLUG/`** is for one question that was answered before the build. It holds `report.md` and only what that report depends on. That can be a reproduction, or code of another project in `code/`.
- **`evidence/`** is for logs and screenshots that prove something. Each is named in a file beside the folder, as `evidence/NAME`. The name starts with who made it and says what it shows, such as `reviewer-empty-cart.png` or `user-wrong-total.png`. If no file names it, delete it.

**One agent writes each file.** Never overwrite a review, an answer or a final check. The next one gets the next number, and the highest number counts.

A reviewer may be unable to finish a review, and finish it later. The later file also gets the next number, and names the review that it finishes. It does not count as a further review. The build notes say how many reviews a ticket had.

**The machine settings** are in `~/.config/swe/settings.md`, unless the last line of `settings.md` names another file. If the file is missing, `/swe-setup` writes it. It says:

- which agent does which job, and how each agent is started
- how a command is typed
- where the agents' sessions are found
- where the workflow's skills come from.

## How to change this folder

Use plain commands. Follow these rules, because nobody sees at once when one is broken:

- **A new work item** is a folder `NUMBER-SLUG`.
  - The number is one more than the highest number of any folder here or in `closed/`. Never use a number again.
  - The slug is two to four words for the outcome. It also names the branch.
  - Copy the work item's file from `templates/`. Fill in its title and its `From:` line, with who asked and the date.
  - Make a spec's tickets the same way in its `tickets/`, numbered from `01`.
  - `build-notes.md`, `sessions.md` and `retro.md` also come from `templates/`.
- **What is open** is all of these:
  - every work item outside `closed/`
  - every retro whose list has a step that is not ticked, also in `closed/` and `retros/`
  - a setup, for as long as there is a `setup.md`.

  Nothing says which work item is "the current" one, because several can be unfinished. Read the title and the `Status:`, `From:` and `Pull request:` lines of each. Look also whether it has build notes. If it has, its build was started.
- **How far a `draft` is** shows in its text. Use the first row that applies:

  | The draft has | How far it is |
  | --- | --- |
  | A `## Decisions` with `Confirmed: by` below it | Only the write-up is missing |
  | A `## Decisions` without that line | The talk about it is not finished |
  | The template's `<...>` somewhere else than under `## Approval` | It is kept for later, in the words that it came with |
  | None of these | It is written up and waits for the launch. If it does not wait for the launch, its Approval says why. There are three reasons: a wipe took its build back, it changes, or it was dropped and made a draft again |
- **What was merged since the last retro** is what `git log --first-parent` shows on the default branch after the commit on the newest `Read up to:` line. If there is no such line, count from the setup.
- **Save** once in each turn in which you wrote here.
  1. Look at `git status --short --untracked-files=all` for the item folder. A file that is not in a place that "The files" gives may hold a secret, and the history keeps what it gets. So save nothing until you moved it to its place or took it out.
  2. Commit this one work item alone, by the path of its folder. Start the message with its number, such as `7: ticket 01 passed its review`.
  3. If `settings.md` names a backup, push there.

  Save the files at the top and `retros/` the same way, each on its own.
- **A work item is complete** when all of this is true:
  - It has every heading of its template.
  - Once it is approved, nothing of the template's `<...>` is left, and the approval line is under `## Approval`.
  - Its tickets have different titles, and nothing blocks a ticket except other tickets of the same spec.
  - Each review, answer and final check has the first line that its instructions ask for.

  Check this before a build takes the work item, and before you close it. Fix what is not so.
- **Close** a work item that is `closed` or `dropped`. Close a merged spec only when it has its retro. To close it, move its folder to `closed/`, and save both places in one commit. Never delete a closed work item, because the next retro reads the last ones.

## Rules for every command

- **The project's own rules** are in its `AGENTS.md`. If the main folder is behind, read that file as the default branch on the git host has it. The skills say Conventional Commit, `GLOSSARY.md` and `docs/adr/`. If `AGENTS.md` names another form, file or folder, use that one. If `settings.md` has another form of commit titles than `AGENTS.md`, fix the line in `settings.md`.
- **The default branch** is the one on the git host. The user merges there, so the local one may be behind. Only the user moves the local one. Fetch first, and use `origin/DEFAULT_BRANCH` wherever a step names the default branch. Make branches from it with `--no-track`. Otherwise git offers to push them to it.
- **Numbers.** `7` is always a work item here. `#123` is always an issue or a pull request on the git host. `01` counts a spec's tickets. A fix ticket gets the next of these numbers.
- **The lines under a title.**
  - Every spec, issue and ticket has `Status:`. A spec or an issue also has `From:`. That line names who asked, or says `#123, by LOGIN`.
  - The build adds a `Branch:` line when it makes the branch.
  - A ticket's `Blocked by:` names tickets by their numbers, such as `01, 02`, or says `none`. A ticket can start when every ticket that it names is merged. If one of them was dropped, the ticket waits for the user, who says whether it is still wanted.
- **Something to keep for later** is an issue in `draft`. Put the user's words under `## Problem`, and leave the rest of its template unchanged. What the work needs is decided when its turn comes. The unchanged template shows that the issue is not written up.
- **A draft that is still in a talk** has one more heading at its end, `## Decisions`. It says what is decided, what is open, and whether the user confirmed the list. `/swe-align` keeps it there from the start. It removes the heading when the spec or the issue says all of it.
- **A draft issue that turns out to be a spec** keeps its folder and number. Rename its `issue.md` to `spec.md`, and write it again from `templates/spec.md`.
- **A comment,** such as the user's answer to a question, is a section at the end of the file that it is about. Its heading is `### WHAT, by WHO, DATE and TIME`.
- **To drop a work item:**
  1. Set its `Status:` to `dropped`.
  2. If it has a pull request, close it, as `hand-over.md` says.
  3. Write the last commit of each branch into the work item.
  4. Clean up its panes, worktrees and branches, as after a merge.
  5. Close the work item.

## States

A spec or a single issue is in one state at a time, on its `Status:` line. The state says who acts next.

| Status | Means |
| --- | --- |
| `draft` | The user has not approved it yet. It is an idea kept for later, or a talk about it is not finished. Or it is a spec or an issue that waits for the user's yes |
| `ready-for-agent` | The user approved it, and an agent acts next: it starts the build or continues it. A build starts on this state and on no other |
| `needs-a-human` | The user acts next on something in it: a question to answer, an OK to give, or the finished branch to review and merge |
| `closed` | The user merged it. A spec stays where it is until its retro is finished, and then goes to `closed/`. A single issue goes there at once |
| `dropped` | It will not be done |

- **Only the user's word makes something `ready-for-agent`.** That is one of these:
  - their "launch", or their yes to the lines of an issue
  - a change that they chose in a retro
  - their answer to what waited for them
  - the `Status:` line, if they set it by hand.
- **An unfinished build has no state of its own.** The work item stays `ready-for-agent`. Its build notes show that a build took it, and how far the build is.
- **A ticket has no state.** The main agent of its build works out how far it is. The ticket's `Status:` line says `open`, `merged` or `dropped`.
- **The commit of a merged ticket** is the commit with the ticket's title. Look for it among the commits that are in the spec's branch and not in the default branch. So no two tickets of a spec have the same title.

## The next command

The user never has to know which command comes next. Each command offers the next one when it is finished, and starts it on the user's yes. To tell the user what to type is not an offer.

A command that has to stop early also says how the work continues. It says what is missing, and ends with a question. A yes to that question continues the work. If nothing else fits, ask the user what they want done, and send the answer to its command.

**To send a request to its command,** read `SKILL.md` of the `swe` skill, and follow it with the user's words, here in this session. A request is anything that the user wants and that has no command yet. The `swe` skill opens the session that does the work. This session changes nothing itself. Never start a session with `/swe`. Only the user types that. A session that starts with it would know less than you do, and would only open another session.

**To start `/NAME TEXT` with the `handoff` skill,** when a skill says so, read these three steps again and do them in order:

1. If the work has a number, write into its item folder what this session knows and the folder does not hold. Then save. The new session reads the workflow folder and its prompt, and nothing of this conversation.
2. After that, use the `handoff` skill to give the command to a new session.
   - The command and its text are the prompt. Use the form from the machine settings, under "How a command is typed".
   - The new session runs in the main folder of the project that the work belongs to.
   - Start it with the main agent's start command from the machine settings, character for character.
   - It opens on the left of your own pane.
   - The skill shows the user the command and asks them once. That question is the offer. So ask no question of your own before it.
   - After the prompt is sent, check on the new session's screen that the command's skill runs.
3. Do this only if the user says no, or if that skill or something that it needs is missing. Give the user the command in the same form, to type into a new session of the main agent in that folder.
   - If the work has a number, tell the user that `/swe`, typed in that form too, finds it again at any time.
   - If the work has no number, it is not written down anywhere yet. Offer to keep it as a draft.

**When work is finished,** no command follows from it by itself. Work is finished in these cases:

- a single issue, after its clean-up
- a spec, after its retro
- a small change that is merged
- anything that was dropped, except by a wipe.

Then look at what is open. Offer the first of these that exists, by the three steps above. The user has to say yes to it, even if it is approved already. Name each of the others in one line.

1. Work that was unfinished before and that no session works on. It is `/swe-apply NUMBER` for a work item that is merged and not cleaned up, or for a build that stopped or is paused. It is `/swe-retro NUMBER` for a retro that stopped before its end.
2. `/swe-apply NUMBER` for the first work item that is `ready-for-agent` and that no build took.
3. The next command for a `draft` with a higher number than this work item, the lowest number first. The user brought that draft while this work was going on. After a change that has no number, it is a draft with today's date on its `From:` line. The command is `/swe-align NUMBER` for a spec, and for a draft that is still in a talk. Any other draft has no command. Offer it in a question of your own, and on the user's yes send it to its command.
4. `/swe-retro`, alone, for a general retro. Offer it when this work item brought the number of changes merged since the last retro to or past 10, 20, 30 and so on. Do not offer it between those numbers, so that the user does not have to say no after every change.
5. `/swe-apply NUMBER` for a work item that is ready in the project where the workflow's skills are developed, if the machine settings name that project.

If none of these exists, say so. Give one line for each work item that is still open, a paused or stopped build first. Ask the user what they want to do next. Send whatever they answer to its command, even something small.

## Panes

**A project has one main agent at a time,** the agent that the user talks to. It has the left side of its tab. The agents that it starts share the right side. If there is no room there for an input box and a question, they get tabs of their own.

Load the `multiplex` skill before you say anything about panes. It says whether you are in a terminal multiplexer, which nobody can guess. It also says how to open, name, read, type into and close a pane there, and how to wait for an agent. These rules apply whatever the commands are:

- **Every pane has a name,** in lower case. Give the name in the command that opens the pane, or directly after it. No two panes have the same name.
  - Your own pane is `REPOSITORY-NUMBER`, for the work item that you work on. Name it as soon as you know the number. By this name another session finds you, and sees that somebody works on this work item.
  - Another agent's pane has the last three parts of its worktree's path, joined by hyphens, such as `REPOSITORY-7-export-button`. A helper is `REPOSITORY-align-SLUG-1`, also when it has no worktree.
- **Find a pane by its whole name, immediately before you use it.** Never use an ID that you wrote down, because a multiplexer gives an old ID to a new pane. Compare the whole name: `shop-4` is no part of `shop-45-export`.
- **Say where a new pane goes** in the command that opens it: beside your own, or in a new tab beside yours. Otherwise it opens where the user is looking, which may be another project. The keyboard stays with the user. If the new pane took it, give it back.
- **To end a build,** close the pane of its main agent first, so that nothing starts an agent again. Then close the panes of its other agents. Never close your own pane, except as the last thing that you do.
- **The user may bring something new** while you work, such as an idea, a bug or a small change.
  - Write it down as something to keep for later. Tell the user its number, and that you return to it when this work item is finished. Then continue.
  - If it cannot wait, the user says so. Then first pause the current work, as `references/RESUME.md` of the `swe` skill says. After that, send the new request to its command.
  - If it is only a question, answer it.

## Open the main agent

In four cases, and in no others, you end by opening the next main agent, which works in your place:

- a launch
- a build that continues in a new session
- the retro after a spec's merge
- a wipe with nothing new to start.

Ask nothing first, and do not use the `handoff` skill for this. The user said yes earlier, and may be away.

1. Write the line that starts it: `exec START 'COMMAND'`.
   - `COMMAND` is the command, with its text on the same line. Use the form under "How a command is typed" in the machine settings.
   - `START` is the start command in the row of the main agent there, not of the builder, character for character.
   - Read both there again when you write the line.
   - After a wipe there is no command. Then the line is `exec START` alone, and in step 3 you check that the agent waits for the user.
   - The machine settings may say that this agent takes no prompt there. Then the line is also `exec START` alone. When the agent waits for input, type the command to it. Type it unmarked, as the `multiplex` skill says for a prompt that the user approved.
2. Open a pane on the left of your own. It runs that line with `sh -c` in the main folder, has the keyboard, and stays open when your pane closes. Name it `REPOSITORY-NUMBER`, where NUMBER is the work item that the new agent works on. Your own pane can have the same name until it closes.
3. Check on its screen that the skill runs. An agent that works without the skill read the command as plain text, and may already be changing code. Then:
   - Stop the agent.
   - Undo what it changed in the main folder. Do not undo anything that was there uncommitted before.
   - Start again with the right form.

   If the skill does not start, keep your own pane open and say why.
4. Close your own pane, as the last thing that you do. The user continues in the new pane, so write no report after this.

## The start command of an agent

For every agent except the main agent, the pane runs the line below with `sh -c`, in the folder that the agent works in. The line is written out in full, because a mistake in it lets the agent act on the git host as the user.

- `START` is the job's start command from the machine settings, character for character.
- `PROJECT` is the name of the project's main folder. Some start commands use it to open only this project's folders.
- `AGENTS_GET` stands for the value of the line "Agents get" in `settings.md`. It is a token that the host refuses. So the host's tool fails, and does not use the user's login.

The line is:

    export REPOSITORY=PROJECT AGENTS_GET && exec START 'PROMPT'

- `PROMPT` is the agent's whole first prompt, as one argument. Quote it so that every character arrives, also a quote in a check command. Put it into no file.

The machine settings may say that an agent takes no prompt there. Then the line ends with `START`. When the agent waits for input, type the prompt to it, on one line.

If `settings.md` names an agent account, commits carry its name. Put `GIT_AUTHOR_NAME="NAME" GIT_AUTHOR_EMAIL="EMAIL" GIT_COMMITTER_NAME="NAME" GIT_COMMITTER_EMAIL="EMAIL"` after `AGENTS_GET`. Put the same before each commit of your own to the spec's branch.

## The history

Everything that you save is a commit in this folder's own repository. So the history holds an earlier text of any file. For example, `git -C ~/agents/workflow/REPOSITORY log -- 7-csv-export` shows what happened to one work item, in order of time. Never rewrite this history.

Everything here is private. If `settings.md` names a backup, everything goes there too. The backup is a remote that the setup checked to be private. Never push anything to any other place.

## The sessions

`sessions.md` lists every agent session that worked on a work item. With it, the retro can find how long each session took and what happened in it. It gets one row for each session, below the rows that are there. The row says the job, the agent and model, the ID, the folder, and when the session started. Nobody else reads it. It stays when a build is wiped.

- `/swe-align` starts the file, with its own session and the session of each helper. A later session that continues the draft adds its own row. If a work item does not have the file, the next command makes it.
- The main agent of a build adds itself when it takes the build. It adds each other agent when that agent's first turn has ended, because only then is the session sure to be stored.
- **The ID** comes from the place where the machine settings say that sessions are found.
  - Look for the session by the folder that it ran in. A worktree finds its agent's session.
  - The sessions of the main agent and of the helpers that only read share the main folder. For your own, take the one that started when yours did and that holds this conversation. For a helper, take the one that starts with the helper's prompt.
  - If you cannot find an ID, write `unknown`. Do not stop anything for it.

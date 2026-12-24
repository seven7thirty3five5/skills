# Issue tracker: local files

Specs, tickets and pull requests for this project are files under `.scratch/` in the project's main folder, which git ignores. Nothing here touches a hosting service: no issue, no pull request, no push, no agent account. `/swe-setup` wrote this file, and `AGENTS.md` points to it.

The workflow's skills and agents speak of a spec, a ticket, a state, a pull request, a review and a hand-over, and never say where any of them is kept. This file says where each one is in this project. It writes a command out only where a wrong one does harm.

## Whose writing counts

The record is the files under `.scratch/` in the main folder. Two write there: the user, and the main agent they are talking to, which during a build is the orchestrator. Every other agent works in a worktree, where it may be refused or questioned when it reaches outside. So it reads and writes only `.scratch/` in that worktree, and the orchestrator carries its files into the record.

## Specs, tickets and single issues

    .scratch/NUMBER-NAME/spec.md                a spec
    .scratch/NUMBER-NAME/tickets/NN-SLICE.md    its tickets, one file each
    .scratch/NUMBER-NAME/issue.md               a single issue, with no spec.md and no tickets/ beside it

- **Publish:** write the file. `NUMBER` is one more than the highest number a folder under `.scratch/` starts with, or 1, and it is the number the user gives a command. `NAME` is a short slug of the outcome. `NN` counts a spec's tickets in build order from 01, and `SLICE` is a short slug of what the ticket delivers, which also names its branch. A fix ticket is a new file in `tickets/` with the next number. A draft issue that turns out to be a spec has its `issue.md` renamed to `spec.md` and written over.
- **How a file starts:** its title as a `#` heading, then a `Status:` line. A spec's or a single issue's holds its state. A ticket's says `open`, `closed` or `dropped`, and has one line before it and one after:

      Part of spec NUMBER.
      Status: open
      Blocked by: 01, 02

  `Blocked by:` says `none` for a ticket that nothing blocks. A ticket can start when every ticket it names is closed. If one of them was dropped, it waits for the user, who says whether it still stands.
- **Read:** the file.
- **List:** the `Status:` line of every `spec.md` and `issue.md` under `.scratch/`, the closed ones too. One that is `ready-for-agent` is under way when a `build-notes.md` lies beside it.
- **Comment:** add a section at the end of the file, headed `### WHAT, by WHO, DATE and TIME`.
- **Close:** set the line to `Status: closed`. Something dropped is set to `Status: dropped`.

## States

A spec or a single issue is in one state at a time, on its `Status:` line. The state says whose move it is. A ticket has no state: its line says `open`, `closed` or `dropped`, and the orchestrator of its build works out where it stands.

| State | Means |
| --- | --- |
| `draft` | Written, and not approved |
| `ready-for-agent` | The user approved it, and the next step is an agent's: to start its build, or to carry it on. A build starts on this state and on no other |
| `needs-a-human` | The next step on something in it is the user's: a question to answer, an OK to give, or the finished branch to review and merge |

- `closed` means merged, and `dropped` means that it will not be done.
- Something becomes `ready-for-agent` only on the user's word: their "launch" of it, a change they asked for in their own words, a change they picked in a retro, their answer to what waited for them, or the line set by their own hand.
- A build under way has no state of its own. It stays `ready-for-agent`, and its build notes show that a build has taken it and how far it is.

## Pull requests

No hosting service holds a pull request here, so a file stands for each one. The work itself is the commits on a branch, and the file holds everything that is said about them:

    .scratch/NUMBER-NAME/pull-requests/NN-SLICE.md    a ticket's branch, into the spec's branch
    .scratch/NUMBER-NAME/pull-requests/spec.md        the spec's branch, into the default branch
    .scratch/NUMBER-NAME/pull-requests/issue.md       a single issue's branch, into the default branch

- **Open:** the orchestrator writes the file when it starts the builder, and the spec's own when it makes the spec's branch: the title as a `#` heading, then the lines `Branch:`, `Base:` and `State: open`.
- **What is said there:** a builder's notes, a review with its verdict, an answer to a review, a final check's summary and a note about a rebase are each a section at the end of the file, headed `### WHAT, by WHO, DATE and TIME`. Where a file has several of one kind, the latest counts.
- **The checks pass** when the builder's notes say `in review` and their `Head:` line names the branch's head commit. On the spec's branch they pass when the check command passes in its worktree, run by the orchestrator.
- **Merged:** the line reads `State: merged as COMMIT`, with the commit the work became in the branch it went into.
- **The user's review:** the user reads the branch with the commands of the hand-over and answers the orchestrator in its tab. They can also write a section of their own at the end of the pull request's file, which is read when they next type the build's command.
- **List:** the `State:` line of every file in a `pull-requests/` folder under `.scratch/`. One that waits for the user is `spec.md` or `issue.md` with `State: open`, once its spec or issue is `needs-a-human` after the hand-over. A ticket's is the orchestrator's to merge.

## For an agent in a worktree

An orchestrator started you in a worktree. What you read and write is in `.scratch/` in that worktree. Git ignores it there too: keep it out of every commit. The orchestrator puts files there before it starts you and before it types to you, and takes yours when your turn ends. Push nothing, and open nothing anywhere. To rebase, take the base branch as it is in this repository: every worktree shares it, so there is nothing to fetch.

| What your instructions call | Is here |
| --- | --- |
| The ticket and its spec | `.scratch/ticket.md` and `.scratch/spec.md`. A single issue is `ticket.md` alone. A final checker gets every ticket, in `.scratch/tickets/`, and every pull request file with its builder's notes, in `.scratch/pull-requests/` |
| A builder's notes | `.scratch/notes.md`, kept by the builder |
| The pull request | the commits on your branch. The builder's notes are its description, and there is nothing to open |
| The change under review | `git diff BASE...HEAD` in your worktree, with three dots |
| The checks pass | the check command passes in your worktree at your head commit |
| A review | `.scratch/review.md`, written by the reviewer in place of any earlier one. For a reviewer, the one before it is `.scratch/previous-review.md` |
| An answer to a review | `.scratch/answer.md`, written by the builder in place of any earlier one |
| A final check's summary | `.scratch/final-check.md` |
| A note about a rebase | `.scratch/rebase.md` |

## For the orchestrator of a build

- **The build notes** are `.scratch/NUMBER-NAME/build-notes.md`.
- **Waiting for the user** is the state `needs-a-human` on the spec or the issue, with a line in the build notes saying which ticket waits and what for. Tell the user in your tab, and they answer there. Add their answer as a comment on the ticket, or to the build notes when no one ticket is concerned, and set the state back to `ready-for-agent` when nothing else waits for them.
- **The spec's branch.** Make it at the start, from the default branch, in a worktree of its own at `~/worktrees/REPOSITORY/NUMBER/final`, prepared like any other, which the final check uses too. Tickets are merged there and the check command runs there, so the main folder stays as it is.
- **Carry the files.** Before you start an agent or type to one, copy what it needs into `.scratch/` in its worktree. Copy the spec and the ticket again each time you type to one, since an answer or an amendment may have changed them. When its turn has ended, read what it wrote there and add it to the record as a new section, unless you have already added that same file from that same turn.

  | Agent | Give it | Take from it |
  | --- | --- | --- |
  | Builder | `spec.md`, and its ticket as `ticket.md`. Later, each review as `review.md` | `notes.md`, and later `answer.md`, into the ticket's pull request file |
  | Reviewer | `spec.md`, `ticket.md` and the builder's `notes.md`. For its second review, or when it takes over from another reviewer, also the last review as `previous-review.md`, the builder's `answer.md` if there is one, and its `notes.md` as they are then | `review.md`, into the ticket's pull request file |
  | Final checker | `spec.md`, the whole `tickets/` folder and the whole `pull-requests/` folder | `final-check.md`, into the spec's pull request file |
  | Builder resolving a rebase | `spec.md`. Later, a review of it as `review.md` | `rebase.md`, and later `answer.md`, into the spec's pull request file |
  | Reviewer checking a rebase | `spec.md` and the builder's `rebase.md`. For its second review, the last one as `previous-review.md` and the builder's `answer.md` | `review.md`, into the spec's pull request file |

- **The line for an agent's task:**

      Specs, tickets and pull requests are local files, as docs/agents/issue-tracker.md says. Yours are in .scratch/ in your worktree. Push nothing.

- **The start line.** `START` is the job's start command, character for character:

      exec START "$(cat PROMPT_FILE)"

- **Merge a ticket** in the worktree of the spec's branch, as one squashed commit that has the ticket's title, and only while the ticket's branch still ends at the commit you found fit: compare the two just before you merge. If the merge conflicts, undo it there with `git reset --merge`, because a squash leaves nothing for `git merge --abort` to abort, and type to the builder to rebase onto the spec's branch. After the commit, write the pull request's `State:` line, close the ticket, and run the check command in that worktree yourself: that is the check of the spec's branch. Git never sees a squashed branch as merged, so delete the ticket's branch by force once its commit is in the spec's branch.
- **Hand over.** Set the spec's state to `needs-a-human`. Tell the user in your tab that the branch is ready and that the final check's summary is in the spec's pull request file. Give them these commands, to run in the project's main folder on the default branch. They are written out because the user pastes them onto their own branch:

      git log --oneline DEFAULT_BRANCH..COMMIT
      git diff DEFAULT_BRANCH...COMMIT
      git merge --ff-only COMMIT

  `COMMIT` is the full commit that the final check passed at, or that it failed at when it failed twice, so that what they merge is what they read. The last command keeps one commit per ticket, and refuses if the default branch has moved: then they tell you. Never run it yourself: the default branch is the user's. When they say they have merged, see for yourself that the spec's branch is now part of the default branch, then write the pull request's `State:` line and close the spec. If they ask for changes instead, take the hand-over back: set the state to `ready-for-agent`.
- **A single issue.** Each agent gets `issue.md` as its `ticket.md`, with no `spec.md`, and the pull request file is `pull-requests/issue.md`. To hand over, set the issue's state to `needs-a-human` and give the user these commands, to run in the project's main folder on the default branch:

      git diff BASE COMMIT
      sh .scratch/NUMBER-NAME/merge.sh

  `COMMIT` is the full commit you hand over, and `BASE` the default branch's commit that it was built and checked on, which is the default branch's last commit at that moment. The second runs a script that you write there, with the words in capitals filled in. `MESSAGE_FILE` is a file beside it that holds the title, and a title never goes into the script itself: a shell would run what stands between backticks in it.

      set -e
      test "$(git symbolic-ref --short HEAD)" = 'DEFAULT_BRANCH' || { echo "Not merged: this folder is not on DEFAULT_BRANCH."; exit 1; }
      changes=$(git status --porcelain --untracked-files=no)
      test -z "$changes" || { echo "Not merged: there are changes here that aren't committed."; exit 1; }
      test "$(git rev-parse HEAD)" = BASE || { echo "Not merged: DEFAULT_BRANCH has moved. Tell the build, and it brings the branch up to date."; exit 1; }
      git merge --squash COMMIT
      git commit -F 'MESSAGE_FILE'

  When they say they have merged, see for yourself that the default branch has a commit after `BASE` with the same files as `COMMIT`, then write the pull request's `State:` line and close the issue. A hand-over is taken back as for a spec.
- **After the merge.** Leave `.scratch/NUMBER-NAME/` where it is: the retro reads it.

## A wiped build

When the user has a build wiped, the record goes back to before its launch. In `.scratch/NUMBER-NAME/`, move `build-notes.md` and `pull-requests/` into a new folder `wiped-YYYY-MM-DD-HHMM/`. Under `## Approval`, add a line saying that the launch was taken back by a wipe, and when. Set to `dropped` every ticket that the build opened itself, which its notes name. Set the spec's other tickets back to `open`, and the spec, or the single issue, to `draft`.

## The retro's record

A build's record is the spec's folder under `.scratch/`, with its tickets, its pull request files and its build notes, and the commits that the spec's branch brought into the default branch. The retro's own record is `retro.md` in that folder.

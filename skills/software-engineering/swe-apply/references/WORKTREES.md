# What goes into a worktree, and what comes back

For the main agent. Use this page:

- before you start an agent
- each time before you type to an agent
- when an agent's turn ended
- before you remove a worktree.

An agent may be refused when it reaches outside its worktree. For this reason it works on copies in a folder `.task/` in its worktree. Only you copy files between that folder and the workflow folder.

**Git has to ignore `.task/`** before anything is in it. Run `git check-ignore .task/x` in the worktree. It prints that path if git ignores the folder. If it prints nothing, the project was cloned again: add the line `/.task/` to `info/exclude` in the project's common git folder.

## What an agent gets

Every agent gets:

- this skill's `agents/FOR-AGENTS.md`, as `for-agents.md`
- from the item folder of the spec or the issue, its `from-issue-N.md` and its `evidence/`, if there are any.

It also gets:

| For | From the item folder |
| --- | --- |
| A ticket | `spec.md`, and all the files of the ticket's folder |
| A single issue | The files of its folder, without `build-notes.md`, `sessions.md` and `pull-request.md`. Copy `issue.md` as `ticket.md`. There is no `spec.md` |
| A rebase | `spec.md`, and the files of the `rebase-N/` folder in place of a ticket's files. For the first builder there are none yet |
| The final check | `spec.md`, the whole `tickets/` folder, and the earlier final checks |

Replace the copies that are there already, because an answer or an amendment may have changed the originals. Never replace a file that this agent wrote and that you did not copy back yet.

A worktree can go to another agent, as the worktree of the spec's branch does. Then first copy back what the last agent wrote there, and empty its `.task/`.

## What you bring back

When an agent's turn ended, copy what it wrote into the folder that its files came from:

- a builder's `notes.md` and `answer-N.md`
- a reviewer's `review-N.md`
- a second reviewer's `second-review-N.md`
- a final checker's `final-check-N.md`
- the `rebase.md` of an agent that resolved a conflict
- what any of them added to `evidence/`. Never replace a file there that has the same name.

Do not copy back the files that you gave the agent, such as `spec.md`. They may be older than those in the workflow folder.

**An unfinished review or final check** is one of these. Leave it where it is:

- its first line, the verdict, is missing
- its agent stopped before the end of its turn, whatever the first line says.

## Removing a worktree

1. **Copy back everything that its agent wrote,** whatever the reason for the removal. Git ignores these files, so `git status` does not show them. They are deleted with the worktree. Put `unfinished-` in front of the name of an unfinished review or final check. It counts as nothing.
2. **Remove the worktree with `git worktree remove`, never by force.** Git refuses when something in the worktree is not committed, and offers `--force`, which would delete that too.
   - A check or a tool may have left a file there, such as a coverage file. Delete it yourself, and try again.
   - Anything else may be somebody's work. Leave the worktree, and tell the user what it holds.
3. **Delete its branch** only when the work on it is merged or dropped. A merge can give the work new commit IDs, as a squash does. Then git does not see the branch as merged. First check that its work is in the branch that it was merged into, or that its pull request is merged. Then delete it with `git branch -D`.

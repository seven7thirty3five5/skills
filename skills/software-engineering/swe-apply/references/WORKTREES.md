# What goes into a worktree, and what comes back

For the orchestrator: before it starts an agent, each time before it types to one, when an agent's turn has ended, and before it removes a worktree. An agent may be refused when it reaches outside its worktree. So it works on copies in a folder `.workflow/` there, and only you carry files between that folder and the record.

**Git has to ignore `.workflow/`** before anything is in it: `git check-ignore .workflow/x` in the worktree prints that path. If it prints nothing, the project was cloned anew: add the line `/.workflow/` to `info/exclude` in its common git folder.

## What an agent gets

Every agent gets this skill's `agents/FOR-AGENTS.md`, as `for-agents.md`, and from the folder of the spec or the issue its `from-issue-N.md` and its `evidence/`, if there are any. With them come:

| For | From the record |
| --- | --- |
| A ticket | `spec.md`, and all the files of the ticket's folder |
| A single issue | the files of its folder, without `build-notes.md`, `sessions.md` and `pull-request.md`. `issue.md` is copied as `ticket.md`, and there is no `spec.md` |
| A rebase | `spec.md`, and the files of the `rebase-N/` folder in place of a ticket's. For the first builder there are none yet |
| The final check | `spec.md`, the whole `tickets/` folder, and the earlier final checks |

Copy over what is there, because an answer or an amendment may have changed it, but never over a file that this agent wrote and you have not brought back yet. When a worktree goes to another agent, as the one of the spec's branch does, bring back what the last one wrote there and empty its `.workflow/` first.

## What you bring back

When its turn has ended, copy what the agent wrote into the folder that its files came from: a builder's `notes.md` and `answer-N.md`, a reviewer's `review-N.md`, a second reviewer's `second-review-N.md`, a final checker's `final-check-N.md`, the `rebase.md` of one that resolved a conflict, and what any of them added to `evidence/`, never over a file that is there under the same name. Leave the copies you gave it, such as `spec.md`: they may be older than the record's.

**Unfinished** is a review or a final check without its first line, the verdict, and one whose agent stopped in the middle of its turn, whatever its first line says. Leave it where it is.

## Removing a worktree

1. **Bring back all that its agent wrote,** whatever the reason: git ignores these files, so `git status` doesn't show them, and they go with the worktree. An unfinished review or final check comes back with `unfinished-` in front of its name, and counts as nothing.
2. **Remove it with `git worktree remove`, never by force.** Git refuses when something in it isn't committed, and offers `--force`, which would delete that too. What a check or a tool left there, such as a coverage file, you delete yourself, and try again. Anything else may be somebody's work: leave the worktree, and tell the user what it holds.
3. **Delete its branch** only when the work on it is merged or dropped. A branch whose work got new commit IDs in the merge, as a squash gives it, doesn't look merged to git: delete it with `git branch -D` once you have seen that its work is in the branch it went into, or that its pull request is merged.

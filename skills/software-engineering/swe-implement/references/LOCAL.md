# When specs and tickets are in local files

For the orchestrator. Nothing here touches GitHub: no issue, no pull request, no push, no agent account. Where each part of the record is, and the commands.

**Whose writing counts.** The record is the files under `.scratch/` in the project's main folder, and you are the only one who writes there. Other agents work in their own worktrees and may be refused or questioned when they reach outside them, so you carry files both ways, as "Carry the files" says.

| Part of the record | In local files |
| --- | --- |
| The spec | `.scratch/NUMBER-NAME/spec.md`. A folder that holds `issue.md` instead is a single issue |
| Its tickets | `.scratch/NUMBER-NAME/tickets/NN-SLICE.md`, each with a `Blocked by:` line |
| The approval line | under `## Approval` in the spec or the single issue |
| The build notes | `.scratch/NUMBER-NAME/build-notes.md` |
| A ticket's state | the `Status:` line at the top of its file, which you write: one of the states in the skill's table |
| A builder's notes, a verdict, an answer, the user's answer | sections you add at the end of the ticket's file, each headed `### WHAT, by WHO, DATE and TIME` |
| A ticket's work | the commits on its branch. There is no pull request |
| Its checks pass | the builder's notes say `in review`, and their `Head:` line names the branch's head commit |
| Waiting for the user | `Status: Waiting for the user` in the ticket's file, and a line in the build notes saying what for. When no one ticket is concerned, only that line |
| The final check's summary | `.scratch/NUMBER-NAME/final-check.md`. A later final check's summary goes above the earlier one, which stays |

**The spec's branch.** Make it at the start of step 2, in the worktree that step 3 uses too. Tickets are merged there and the check command runs there:

    git worktree add -b spec/NUMBER-SLUG ~/worktrees/REPOSITORY/NUMBER/final DEFAULT_BRANCH

The checks pass on the spec's branch when the check command passes in that worktree, run by you.

**Carry the files.** Before you start an agent or type to one, copy what it needs into `.scratch/` in its worktree. Git ignores that folder in every worktree. After an agent reports or its turn ends, read what it wrote there and add it to the record as a new section, unless the same text is already there. Where the record has several sections of one kind, the latest is the one that counts.

| Agent | Give it | Take from it |
| --- | --- | --- |
| Builder | `spec.md`, and its ticket as `ticket.md`. Later, each review as `review.md` | `notes.md`. Later, `answer.md` |
| Reviewer | `spec.md`, `ticket.md`, and the builder's `notes.md`. For its second review, the builder's `answer.md` if there is one, and its `notes.md` as they are then | `review.md` |
| Final checker | `spec.md` and the whole `tickets/` folder | `final-check.md`, which you add to the one beside the spec, above what is there |
| Builder resolving a rebase | `spec.md`. Later, a review of it as `review.md` | `rebase.md`, which goes into the build notes. Later, `answer.md` |
| Reviewer checking a rebase | `spec.md` and the builder's `rebase.md`. For its second review, the builder's `answer.md` | `review.md`, which goes into the build notes |

**The line for an agent's task.**

    Specs and tickets are in local files. Yours are in .scratch/ in your worktree. Push nothing.

**The start line.** `START` is the job's start command, character for character:

    exec START "$(cat PROMPT_FILE)"

**Merge a ticket.** In the worktree of the spec's branch, and only while the ticket's branch still ends at the commit you found fit, `SHA`:

    [ "$(git rev-parse BRANCH)" = "SHA" ] && git -C ~/worktrees/REPOSITORY/NUMBER/final merge --squash BRANCH && git -C ~/worktrees/REPOSITORY/NUMBER/final commit -m "TITLE"

`TITLE` is the ticket's title. If the merge conflicts, undo it there with `git reset --merge`, and type to the builder to rebase onto the spec's branch. After the commit, set the ticket's `Status:` to `Merged`, and run the check command in that worktree yourself: that is the check of the spec's branch. The ticket's branch was squashed, so git doesn't see it as merged: delete it with `git branch -D` once its commit is in the spec's branch.

**A fix ticket** is a new file in `tickets/` with the next number.

**Waiting for the user.** Set the ticket's `Status:`, add the line to the build notes, and tell the user in this tab. They answer in this tab. Add their answer to the ticket's file as a section, or to the build notes when no one ticket is concerned.

**Hand over.** Tell the user in this tab that the branch is ready and where the final check's summary is. Give them these commands, to run in the project's main folder on the default branch:

    git log --oneline DEFAULT_BRANCH..spec/NUMBER-SLUG
    git diff DEFAULT_BRANCH...spec/NUMBER-SLUG
    git merge --ff-only spec/NUMBER-SLUG

The last one keeps one commit per ticket. Never run it yourself: the default branch is the user's. When they say they have merged, confirm it:

    git merge-base --is-ancestor spec/NUMBER-SLUG DEFAULT_BRANCH

**After the merge.** Leave `.scratch/NUMBER-NAME/` where it is: the retro reads it.

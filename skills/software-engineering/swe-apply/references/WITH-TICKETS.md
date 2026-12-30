# A spec with tickets

Steps 2 to 5 of `SKILL.md`, for a spec that was split.

## Step 2: Build the tickets

**Before the first ticket:**

1. Create the spec's branch, `spec/NUMBER-SLUG`, from the default branch. Give it its own worktree at `~/agents/worktrees/REPOSITORY/NUMBER/final`, and prepare that worktree like every other one. You merge the tickets there. The check command and the final check run there. The main folder stays as it is.
2. Changes that are not committed on the default branch are not in the build. If the main folder has uncommitted changes, tell the user once.
3. Before the first builder starts, check that the checks pass on the spec's branch as it is. If they fail, and the spec is not there to fix that failure, start nothing. Read `references/TROUBLE.md`.

**On every run,** find the stage of each ticket from these files:

- the tickets, which say what blocks them
- the branches
- the builders' notes
- the verdicts and the answers
- the progress file. It says what you started already, and whom you told already, so that no run does the same thing twice. It names commits by their titles, because a rebase gives every commit a new ID.

What "the checks pass" means:

- **On a ticket:** its builder's notes say `in review`, and their `Head:` line names the branch's latest commit.
- **On the spec's branch:** you ran the check command in its worktree at its latest commit, and it passed.

| Stage | How you know | What you do |
| --- | --- | --- |
| Waiting | A ticket that blocks it is not merged | Nothing |
| Free to start | Nothing blocks it, and the progress file shows no builder | Start a builder |
| Being built | The progress file shows a builder, and its checks do not pass yet | Nothing, unless the builder was quiet too long or its notes say `blocked` or `failed` |
| Under review | The progress file shows that a review started, and there is no verdict since then | Nothing |
| To review | Its checks pass, a review is left, and no review runs. One of these is also true: there is no verdict yet. Or an `ANSWER:` to the last verdict names the latest commit. Or the latest commit changed since a `pass` | Start its reviewer. For its second review, type to that reviewer |
| To fix | The latest verdict says `changes`, and no `ANSWER:` follows it yet | Tell its builder once that the review is there |
| Not verified | The latest verdict says `unverified`. Or it lists something under `Not verified` that nobody ran since then | If the verdict also names something to fix, first tell its builder to fix it. Then the ticket waits for the user, even if reviews are left. Either the user gives what is missing, and the same review is finished. Or they say to merge without it |
| To merge | Its checks pass. A `pass` verdict, or the user's word to merge without one, names the latest commit. When no review is left, the rules below the table can also allow it | Merge it into the spec's branch |
| Merged | Its line says `merged`, or a commit with its title is in the spec's branch | Nothing, if the progress file says how the checks went after the merge. Otherwise, run the checks first |
| Waiting for the user | The progress file says so, and no answer follows | Nothing until the user answers |

**A ticket needs the user's OK** if the spec's approval lists it, or if a verdict on it has a `STOP:` line. Never merge such a ticket without the user's answer. When it would otherwise be merged, it waits for the user.

**When no review is left:**

- A `changes` verdict without an answer is still "To fix".
- A second answer that declines a finding waits for the user.
- A ticket that is "Not verified" stays so.
- In every other case, merge the ticket when its checks pass at its latest commit, also without a `pass` verdict for that commit. Examples are a second answer that fixed everything, and a rebase after a pass. List the commit in the progress file, so that the final checker looks at it first.

**Start a builder.**

1. Name its branch for what the ticket delivers: a short slug from its title without the Conventional Commit prefix, such as `export-button`. If that name exists already, add the ticket's number to the end.
2. Create the branch from the latest commit of the spec's branch. Its worktree is `~/agents/worktrees/REPOSITORY/NUMBER/SLICE`: the spec's number, then the branch.
3. Write the builder and its branch into the progress file.
4. Start the builder's agent there with `agents/BUILDER.md`.

Build tickets at the same time only if they do not touch the same code. `settings.toml` can say that worktrees share something, such as a database or a port. Then only one agent works at a time.

**Review.** Make a detached worktree of the ticket's latest commit, at the builder's path with `-review` added. Start the reviewer there with `agents/REVIEWER.md`. A second review is the same reviewer's second turn: move its worktree to the new latest commit, then type to it. A ticket gets at most two reviews.

**Merge.** If the checks failed at the latest commit of the spec's branch, merge only a fix ticket.

1. Immediately before the merge, compare the latest commit of the ticket's branch with the commit that you found ready. Merge only if they are the same.
2. Merge the ticket as one squashed commit in the worktree of the spec's branch, with the ticket's title. Give the title to `git commit` from a file, with `-F`.
3. If the merge conflicts, undo it with `git reset --merge`. After a squash, `git merge --abort` has nothing to abort. Then type to the builder to rebase onto the spec's branch.
4. After the commit, set the ticket's `Status:` to `merged`.
5. Tell the user once which choices the builder's notes list as left open by the ticket. Keep these choices in the progress file. The build does not wait for the user here. If the user wants a choice changed, that becomes a fix ticket.
6. Close the ticket's panes. Remove its worktrees and delete its branch, as `references/WORKTREES.md` says.
7. Run the check command on the spec's branch at its new commit. If it fails twice, write a fix ticket under the spec that names what failed. Start a builder on it.
8. If the default branch moved and no agent works, rebase as step 3 says before the next builder starts.

**A new session.** Give the build to a new session when all of these are true:

- you merged three or more tickets since you started or continued the build
- no agent of the build is open
- nothing waits for the user.

Do this before you start anything else, also before the final check. Write it into the progress file. Then do what `rules/next.md` says for a build that continues in a new session.

Done when: every ticket is merged or dropped, and the checks pass at the latest commit of the spec's branch.

## Step 3: Final check

Start this step when every ticket is merged or dropped and the spec's branch passes its checks. Work in its worktree.

**Final check command:** use `full_check` from `settings.toml`. On GitHub, if `full_check` is absent or `none`, use the project's `check` command instead. Use the same choice for the final checker and for the checks after a clean rebase.

**If the default branch moved,** rebase onto it there, and run the checks again.

- **It had no conflict, and the commit immediately before it had its final check:** that final check still counts, if it passed or the user accepted what it found. Run the final check command and the spec's Verify commands at the new latest commit. If all of them pass, write the two commits and the results into the progress file, and continue with step 4. If one fails, write a fix ticket for it, as after any merge that breaks the checks. Then a new final check is needed.
- **It had a conflict,** or the branch changed since the final check: that final check does not count any more. Write this into the progress file.

If the rebase stops at a conflict:

1. Leave the rebase stopped there.
2. Start a builder to resolve the conflict, and then a reviewer to check the result. Say so in each task, because their instructions have a section for it.
3. Treat the two like the builder and the reviewer of a ticket. A `changes` verdict goes back to that builder. A `STOP:` line waits for the user. There are at most two reviews.
4. At the point where a ticket would be merged, close both and continue.

**Then start the final checker** there with `agents/FINAL-CHECKER.md`. Give it the final check command. Its task lists the commits that were merged without a review of their final form, by the IDs that they have now.

**Read the whole summary.** The final check failed if the summary shows one of these, whatever its first line says:

- a criterion that failed or was not run
- a finding that the summary says must change.

**After a failure:**

- A criterion that the final checker could not run because it had no access waits for the user.
- All its other failures together become one fix ticket, which goes through the same steps. Make more than one only if they can be built at the same time.
- Then the final check runs again. A new agent does each final check. First close the last one, and move the worktree to the latest commit of the spec's branch.
- After a second failure, start nothing more. Hand over the branch, and show the failures.
- A final check that you repeat only because of a rebase does not count toward the two.

Done when: a `FINAL CHECK: pass` summary that shows no failure names the latest commit of the spec's branch. It may also name the commit before a rebase without a conflict. Or a second final check failed, and the progress file says so.

## Step 4: Hand over the branch

Hand over the spec's branch to the user, as `rules/hand-over.md` in the workflow folder says. In your message to the user, report the [acceptance evidence](ACCEPTANCE-EVIDENCE.md). Also include:

- any other checks with no conclusive result
- the checks that failed at random
- what the builders noted for a later ticket
- the reviewers' notes that nobody acted on.

Then end your turn. `hand-over.md` says how you learn of the user's review or merge.

- **If the user asks for changes,** take the branch back as that file says. The changes together become one fix ticket. Make more than one only if they can be built at the same time. The count of final checks starts again. Then hand over the branch again.
- **If the user's merge is refused because the default branch moved,** also take the branch back, and return to step 3.

Done when: the user merged the spec's branch.

## Step 5: After the merge

1. Do what `rules/hand-over.md` says under "When it is merged". It sets the state, and records the commits.
2. Remove every worktree and delete every branch of this build, as `references/WORKTREES.md` says.
3. Delete the folder `~/agents/worktrees/REPOSITORY/NUMBER`.
4. Close every pane of the build except yours.
5. Do what `rules/next.md` says.

Done when: `git worktree list` and the multiplexer show nothing of this build except your own pane, and the next session has started.

# A single issue

Steps 2 to 5 of `SKILL.md`, for one issue that is not a spec and that says what done means.

Step 1, the rules, "When to stop and ask the user" and the limits apply unchanged. The issue takes the place of both the spec and its one ticket. Each file goes where it would go for a ticket. The build notes go where they would go for a spec.

The list in the build notes has five items here:

- the build is started
- the issue is built and reviewed
- the user merged the branch
- everything is cleaned up
- the user answered the offer of the next command.

## Step 2: Build

1. Create the branch `issue/NUMBER-SLUG` from the default branch, in a worktree at `~/agents/worktrees/REPOSITORY/NUMBER/build`.
2. Changes that are not committed on the default branch are not in the build. If the main folder has uncommitted changes, tell the user once.
3. Prepare the worktree, then run the check command there. If it fails before anything changed, and the issue is not there to fix that failure, start nothing. Read `references/TROUBLE.md`.
4. The issue can name a branch `small/*` that has work on it already. Then do item 3 without that work. After it, move the commits of that branch into yours, and delete that branch. The builder checks that work against the issue, finishes it and writes its notes.
5. Start a builder there with `agents/BUILDER.md`. Its base is the default branch.

## Step 3: Review

If the line under `## Approval` says that the issue goes without a review, there is none. Say so in the hand-over, and continue with step 4.

Otherwise, wait until the builder's notes say `in review` and their `Head:` line names the branch's latest commit. Then start a reviewer with `agents/REVIEWER.md`, in a detached worktree at `~/agents/worktrees/REPOSITORY/NUMBER/review`.

- **`changes`:** the verdict goes back to the builder. As for a ticket, there are at most two reviews. The second is the same reviewer's second turn: move its worktree to the new latest commit, then type to it.
- **`unverified`:** the issue waits for the user. Either they give what is missing, and the same review is finished. Or they say to continue without it.

With a second reviewer, `references/SECOND-REVIEWER.md` says what is different.

## Step 4: Hand over the branch

There is no spec's branch and no final check, and you merge nothing.

1. **Rebase.** If the default branch moved since the issue's branch was created, type to the builder to rebase onto it first. The builder then runs the issue's Verify command and the check command at the new latest commit, even if nothing conflicted. If the rebase had conflicts and a review is left, have it reviewed.
2. **Full check.** The project's `settings.md` can name a full check that is not the check command. If it does, run it now in the builder's worktree, at the commit that you will hand over. Skip this if it passed at that commit already. What fails goes to the builder. If a review is left, have the fix reviewed.
3. **Hand over** the issue's branch to the user, as `hand-over.md` in the workflow folder says. The hand-over has these six things, each on its own line. Write `none` where there is none:
   - what a `STOP:` line in a verdict says that the user has to decide
   - commits that no review saw
   - what nobody verified, with any check that failed at random
   - the choices that the builder made where the issue left one open
   - what the builder noted for a later ticket
   - the reviewer's notes that nobody acted on.

   Take them from the builder's notes and the verdicts as they are now, because the build notes do not hold them.

After that:

- **If the user's merge is refused because the default branch moved,** take the branch back as `hand-over.md` says. Do this step again from item 1.
- **If the user asks for changes,** also take the branch back, and type the changes to the builder. If a review is left, have the new commit reviewed. Then hand over the branch again.

## Step 5: After the merge

1. Remove the worktrees and delete the branch, as `references/WORKTREES.md` says. Then delete their folder.
2. Close every pane of the build except yours.
3. No retro follows. Continue as `tracker.md` says for a finished work item, under "The next command".

## If the user answers a question or drops the issue

A question whose answer changes what the product does waits for the user, as for a ticket. Write the answer into the issue's file.

The answer can make this more work than one issue holds. Then say so, and ask whether to decide the whole first. Say that this wipes the build. On the user's yes:

1. Wipe the build, as `references/TROUBLE.md` says for a build that the user throws away.
2. Use the `handoff` skill to start `/swe-align` with the issue's number and the user's answer, as `tracker.md` says under "The next command".

If the user drops the issue, do what `tracker.md` says for that. Then continue as for a finished issue.

This page is done when: the user merged the issue's branch or dropped the issue. Nothing of the build still runs or is on disk.

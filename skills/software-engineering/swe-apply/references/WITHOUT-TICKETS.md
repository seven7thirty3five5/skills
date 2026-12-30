# A spec without tickets

Steps 2 to 5 of `SKILL.md`, for a spec that is built as one change.

Step 1, the rules, "When to stop and ask the user" and the limits apply unchanged. The spec takes the place of its one ticket too. Its files are the same as those of a spec with tickets.

The list of steps in the progress file has five items here:

- the build is started
- the spec is built and reviewed
- the user merged the branch
- everything is cleaned up
- you did what `rules/next.md` says.

## Step 2: Build

1. Create the branch `spec/NUMBER-SLUG` from the default branch, in a worktree at `~/agents/worktrees/REPOSITORY/NUMBER/build`.
2. Changes that are not committed on the default branch are not in the build. If the main folder has uncommitted changes, tell the user once.
3. Prepare the worktree, then run the check command there. If it fails before anything changed, and the spec is not there to fix that failure, start nothing. Read `references/TROUBLE.md`.
4. The spec can name a branch `small/*` that has work on it already. Then do item 3 without that work. After it, move the commits of that branch into yours, and delete that branch. The builder checks that work against the spec, finishes it and writes its notes.
5. Start a builder there with `agents/BUILDER.md`. Its base is the default branch.

## Step 3: Review

If the line under `## Approval` says that the spec goes without a review, there is none. Say so in the hand-over, and continue with step 4.

Otherwise, wait until the builder's notes say `in review` and their `Head:` line names the branch's latest commit. Then start a reviewer with `agents/REVIEWER.md`, in a detached worktree at `~/agents/worktrees/REPOSITORY/NUMBER/review`.

- **`changes`:** the verdict goes back to the builder. As for a ticket, there are at most two reviews. The second is the same reviewer's second turn: move its worktree to the new latest commit, then type to it.
- **`unverified`:** the spec waits for the user. Either they give what is missing, and the same review is finished. Or they say to continue without it.

With a second reviewer, `references/SECOND-REVIEWER.md` says what is different.

## Step 4: Hand over the branch

There is no final check, and you merge nothing.

1. **Rebase.** If the default branch moved since the spec's branch was created, type to the builder to rebase onto it first. The builder then runs the spec's Verify command and the check command at the new latest commit, even if nothing conflicted. If the rebase had conflicts and a review is left, have it reviewed.
2. **Full check.** The project's `settings.toml` can name a full check that is not the check command. If it does, run it now in the builder's worktree, at the commit that you will hand over. Skip this if it passed at that commit already. What fails goes to the builder. If a review is left, have the fix reviewed.
3. **Hand over** the spec's branch to the user, as `rules/hand-over.md` in the workflow folder says. In your message to the user, report the [acceptance evidence](ACCEPTANCE-EVIDENCE.md). Also give each of these on its own line. Write `none` where there is none:
   - what a `STOP:` line in a verdict says that the user has to decide
   - commits that no review saw
   - any other checks with no conclusive result, and any checks that failed at random
   - the choices that the builder made where the spec left one open
   - what the builder noted for a later ticket
   - the reviewer's notes that nobody acted on.

   Take them from the builder's notes and the verdicts as they are now, because the progress file does not hold them.

After that:

- **If the user's merge is refused because the default branch moved,** take the branch back as `hand-over.md` says. Do this step again from item 1.
- **If the user asks for changes,** also take the branch back, and type the changes to the builder. If a review is left, have the new commit reviewed. Then hand over the branch again.

## Step 5: After the merge

1. Do what `rules/hand-over.md` says under "When it is merged". It sets the state, and records the commits.
2. Remove the worktrees and delete the branch, as `references/WORKTREES.md` says. Then delete their folder.
3. Close every pane of the build except yours.
4. Do what `rules/next.md` says.

## If the user answers a question or drops the spec

A question whose answer changes what the product does waits for the user, as for a ticket. Write the answer into `spec.md`.

The answer can make this more work than one change. Then say so, and ask whether to decide the whole first. Say that this wipes the build. On the user's yes, tell them to type `/swe wipe NUMBER` here. That command shows what would be deleted, and asks once. The user's answer is in the spec already, so the next talk has it.

If the user drops the spec, do what `tracker.md` says for that. Then do what `rules/next.md` says.

This page is done when: the user merged the spec's branch or dropped the spec. Nothing of the build still runs or is on disk.

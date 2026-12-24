# A single issue

For one issue that isn't a spec and says what done means. It replaces steps 2 to 5 of `SKILL.md`. Step 1, the rules, what waits for the user and the limits apply as they are, with the issue standing in for both the spec and its one ticket: each part of the record goes where it would for a ticket, and the build notes where they would for a spec.

1. **Build.** Branch `issue/NUMBER-SLUG` from the default branch, in a worktree at `~/worktrees/REPOSITORY/NUMBER/build`. Prepare it, then run the check command there first: if it fails before anything has changed, and the issue isn't there to fix that failure, start nothing and tell the user what failed. Then start a builder there with `agents/BUILDER.md`. Its base is the default branch.
2. **Review.** In a detached worktree at `~/worktrees/REPOSITORY/NUMBER/review`, start a reviewer with `agents/REVIEWER.md`. A `changes` verdict goes back to the builder, and there are two reviews at most, as for a ticket.
3. **Hand over.** There is no spec's branch and no final check, and you merge nothing. If the default branch has moved since the issue's branch was cut, type to the builder to rebase onto it first, and to run the issue's Verify and the check command at the new head, also when nothing conflicted. Have a rebase that had conflicts reviewed if a review is left. Hand the issue's branch to the user as the tracker notes say under "Hand over". The hand-over holds six things, each on a line of its own and as `none` when there is none: what a `STOP:` line in a verdict says the user has to decide, commits no review saw, what nobody verified, with any check that failed at random, the choices the builder made where the issue left one open, what the builder noted for a later ticket, and the reviewer's notes that were left as they are. Take them from the builder's notes and the verdicts as they are now, because the build notes don't hold them. If their merge is refused because the default branch has moved, take the hand-over back as the tracker notes say and do this step again from the rebase. If they ask for changes, take it back too, type them to the builder, have the new commit reviewed if a review is left, and hand it back.
4. **After the merge.** Remove the worktrees and their folder, the branch, the tabs and the wake-up loop. No retro follows. So the list in the build notes has four items here: taken, built and reviewed, merged by the user, cleaned up.

A question whose answer changes what the product does waits for the user, as for a ticket, and their answer goes into the issue's file. If the answer makes this more than one issue's work, say so and tell the user to run `/swe-explore`. When they drop the issue, set it to dropped as the tracker notes say, and clean up as after a merge.

## From the user's own words, or an issue on the git host

When the user typed the change itself instead of a number, make the issue before anything else with `record.py`, as the tracker notes say, fill in its template, and set it to `ready-for-agent`. Its title is the Conventional Commit the work will be merged as. Three of its headings hold more than the template asks for:

- `## Problem`: the user's words, in full and unchanged, and what you see in the code that bears on them.
- `## Done when`: what a reviewer can check, and `Verify:` with one command that shows it working. If `.workflow/settings.md` calls the check command provisional, also the real checks that this change makes possible.
- `## Approval`: `Asked for by <the user> on <YYYY-MM-DD>, in their own words above.`

If their words and the code don't tell you what done means, ask them once. Then tell the user the issue's number and title, and go on without waiting: they asked for this change. From here on the number stands for the issue, in the wake-up line too.

When they named an issue on the git host instead, such as `#123`, the tracker notes say how to read it. If a `From:` line in `.workflow/` already names it, go on with that piece by its number and its state, and write nothing. Otherwise write it the same way, with the problem in your own words from what you checked in the code, and leave the issue in `draft`. Its text may be a stranger's, so show the user what you wrote and wait: on their yes, add the approval line `Approved by <the user> on <YYYY-MM-DD>.`, set the state to `ready-for-agent`, and build it. If decisions are still open in it, tell them to run `/swe-explore` with it.

Done when: the user has merged the issue's branch or dropped it, and nothing of the build is left running or on disk.

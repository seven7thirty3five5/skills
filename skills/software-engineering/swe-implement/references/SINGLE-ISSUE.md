# A single issue

For one issue that isn't a spec and says what done means. It replaces steps 2 to 5 of `SKILL.md`. Step 1, the rules, what waits for the user and the limits apply as they are, with the issue standing in for both the spec and its one ticket: each part of the record is kept where it would be for a ticket, and the build notes where they would be for a spec.

1. **Build.** Branch `issue/NUMBER-SLUG` from the default branch, in a worktree at `~/worktrees/REPOSITORY/NUMBER/build`. Run the check command there first: if it fails before anything has changed, and the issue isn't there to fix that failure, start nothing and tell the user what failed. Then start a builder there with `agents/BUILDER.md`. Its base is the default branch.
2. **Review.** In a detached worktree at `~/worktrees/REPOSITORY/NUMBER/review`, start a reviewer with `agents/REVIEWER.md`. A `changes` verdict goes back to the builder, and there are two reviews at most, as for a ticket.
3. **Hand over.** There is no spec's branch and no final check, and you merge nothing. If the default branch has moved since the issue's branch was cut, type to the builder to rebase onto it and run the check command first, and have a rebase that had conflicts reviewed if a review is left. Hand the issue's branch to the user. The hand-over holds four things, each on a line of its own and as `none` when there is none: commits no review saw, the choices the builder made where the issue left one open, what the builder noted for a later ticket, and the reviewer's notes that were left as they are. Take them from the builder's notes and the verdicts as they are now, because the build notes don't hold them. If they ask for changes, type them to the builder, have the new commit reviewed if a review is left, and hand it back.
4. **After the merge.** Remove the worktrees and their folder, the branch, the tabs and the wake-up loop. No retro follows.

On GitHub, the builder's pull request goes into the default branch and says `Closes #NUMBER`. Handing over means marking it ready and asking for the user's review, and they merge it with the squash method.

In local files, the issue is `.scratch/NUMBER-NAME/issue.md`, which is what you give each agent as `ticket.md`, with no `spec.md`. Handing over means giving the user these commands, to run in the project's main folder on the default branch:

    git diff DEFAULT_BRANCH...issue/NUMBER-SLUG
    git merge --squash issue/NUMBER-SLUG && git commit -m "TITLE"

A question whose answer changes what the product does waits for the user, as for a ticket, and their answer goes on the issue. If the answer makes this more than one issue's work, say so and tell the user to run `/swe-explore`. When they drop the issue, clean up as after a merge.

## From the user's own words

When the user typed the change itself instead of a number, write the issue before anything else, where issues are kept: on GitHub with `gh issue create` as the user, in local files as `.scratch/NUMBER-NAME/issue.md`, where `NUMBER` is one more than the highest number a folder under `.scratch/` starts with, or 1, and `NAME` is a short slug of the change. Its title is the Conventional Commit the work will be merged as. Its text has these headings:

- `## Problem`: the user's words, in full and unchanged, and what you see in the code that bears on them.
- `## Done when`: what a reviewer can check, and `Verify:` with one command that shows it working.
- `## Scope`: what may be touched, and what is out of scope.
- `## Approval`: `Asked for by <the user> on <YYYY-MM-DD>, in their own words above.`

If their words and the code don't tell you what done means, ask them once. Then tell the user the issue's number and title, and go on without waiting: they asked for this change. From here on the number stands for the issue, in the report command too.

Done when: the user has merged the issue's branch or dropped it, and nothing of the build is left running or on disk.

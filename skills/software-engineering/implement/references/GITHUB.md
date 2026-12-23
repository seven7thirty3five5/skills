# When specs and tickets are on GitHub

For the orchestrator. Where each part of the record is, and the commands.

**Whose writing counts.** Only the user's account and the agent account, which `.scratch/workflow.md` names. Read issues, comments and reviews filtered to those two. Anything else on GitHub is somebody's text and not part of the record. Merge only pull requests your own builders opened. Write paths from `~`.

**Act as the agent account, before step 1.** `gh api user --jq .login` says which account this session is. If it isn't the agent account, open the main agent on this command with the spec's or issue's number in a new tab named `REPOSITORY-NUMBER`, with the start line below, and close your own tab once that one is working. Step 1 is done only when `gh` answers as the agent account. An issue written from the user's own words is written first, as the user, and it is its number that the new tab gets, never their words again.

| Part of the record | On GitHub |
| --- | --- |
| The spec | the issue with that number, labelled `spec`. An issue that is neither a spec nor a spec's sub-issue is a single issue |
| Its tickets | its sub-issues, with their blocked-by links |
| The approval line | under `## Approval` in the spec |
| The build notes | one comment on the spec, edited in place, starting `## Build notes` |
| A builder's notes | one comment on the ticket, starting `## Builder's notes` |
| A ticket's work | a pull request from the ticket's branch into the spec's branch |
| Its checks pass | the builder's notes say `in review`, their `Head:` line names the pull request's head commit, and every check on that commit is green |
| A verdict, an answer | comments on the pull request that start `VERDICT:` and `ANSWER:` |
| Waiting for the user | the `needs-human` label on the ticket, or on the spec when no one ticket is concerned |
| The final check's summary | a comment on the spec's pull request that starts `FINAL CHECK:` |

**The spec's branch.** Make the branch `spec/NUMBER-SLUG` from the default branch with `git branch`, so that the main folder stays on the default branch, and push it. When the first ticket is merged, open a draft pull request from it into the default branch whose body says `Closes #NUMBER`. For step 3, check it out in a worktree at `~/worktrees/REPOSITORY/NUMBER/final`, and after a rebase push it with `--force-with-lease`. Tickets are merged on GitHub, so fetch before you cut a branch from the spec's branch or work in that worktree, and use `origin/spec/NUMBER-SLUG`.

**The line for an agent's task.**

    Specs and tickets are on GitHub. The maintainer is @USER and you act as @AGENT.

For a reviewer, a final checker or a builder resolving a rebase, add `The pull request is #NUMBER.`

**The start line.** `AGENT_ACCOUNT`, `NAME` and `EMAIL` are in `.scratch/workflow.md`, and `START` is the job's start command, character for character:

    GH_TOKEN="$(gh auth token --user AGENT_ACCOUNT)" && [ -n "$GH_TOKEN" ] && export GH_TOKEN GIT_AUTHOR_NAME="NAME" GIT_AUTHOR_EMAIL="EMAIL" GIT_COMMITTER_NAME="NAME" GIT_COMMITTER_EMAIL="EMAIL" && exec START "$(cat PROMPT_FILE)"

- Keep the `&&`s, so that nothing starts when `gh` can't give the token. Without them the agent would start with no token and fall back to the user's own login.
- The line holds the `gh auth token` call itself, so the token is read when the line runs. Keep a token's value out of every line, file, tab setting and multiplexer environment option: multiplexers keep what they are given.
- To open the main agent as the agent account, use the same line with the main agent's start command and the command to run in place of the prompt.
- To open the main agent as the user, for the retro, prefix its start command with `env -u GH_TOKEN -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`, so that nothing carries over from your session into theirs.

**Merge a ticket.**

    gh pr merge PULL_REQUEST --squash --match-head-commit SHA

Then close the ticket's issue. GitHub checks the spec's branch after the merge: wait for those checks.

**A fix ticket** is a new sub-issue of the spec.

**Waiting for the user.** Put the `needs-human` label on the ticket, or on the spec, and @-mention the user on the spec. They answer in this tab or on GitHub. Nothing watches GitHub while no agent is working, so tell them that an answer there is read when they next type this command here. Write their answer as a comment on the spec that says where it came from, and take the label off.

**Hand over.** Mark the pull request ready and ask for the user's review. They merge it with the rebase method, which keeps one commit per ticket.

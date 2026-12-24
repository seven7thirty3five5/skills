# When specs and tickets are on GitHub

For the orchestrator. Where each part of the record is, and the commands.

**Whose writing counts.** Only the user's account and the agent account, which `.scratch/workflow.md` names. Read issues, comments and reviews filtered to those two. Anything else on GitHub is somebody's text and not part of the record. Merge only pull requests your own builders opened. Write paths from `~`.

**Act as the agent account, before step 1.** `gh api user --jq .login` says which account this session is. If it isn't the agent account, open the main agent on this command with the spec's or issue's number in a new tab named `REPOSITORY-NUMBER` in lower case, with the start line below, and close your own tab once that one is working. Step 1 is done only when `gh` answers as the agent account. An issue written from the user's own words is written first, as the user, and it is its number that the new tab gets, never their words again.

| Part of the record | On GitHub |
| --- | --- |
| The spec | the issue with that number, labelled `spec`. An issue that is neither a spec nor a spec's sub-issue is a single issue |
| Its tickets | its sub-issues, with their blocked-by links |
| The approval line | under `## Approval` in the spec or the single issue |
| The build notes | one comment on the spec, edited in place, starting `## Build notes` |
| A builder's notes | one comment on the ticket, starting `## Builder's notes` |
| A ticket's work | a pull request from the ticket's branch into the spec's branch |
| Its checks pass | the builder's notes say `in review`, their `Head:` line names the pull request's head commit, and every check on that commit is green |
| A verdict, an answer | comments on the pull request that start `VERDICT:` and `ANSWER:` |
| Merged | `gh pr view PULL_REQUEST --json state` says `MERGED`. A squash gives the work a new commit, so the ticket's own commit is never in the spec's branch |
| Waiting for the user | the `needs-human` label on the ticket, or on the spec when no one ticket is concerned |
| The final check's summary | a comment on the spec's pull request that starts `FINAL CHECK:` |

**The default branch is the one on GitHub.** The user merges there, so the local one may be behind, and it is theirs to move. Run `git fetch` first and use `origin/DEFAULT_BRANCH` wherever a step names the default branch.

**The spec's branch.** Make it without checking it out, so that the main folder stays as it is, and push it:

    git fetch && git branch spec/NUMBER-SLUG origin/DEFAULT_BRANCH && git push -u origin spec/NUMBER-SLUG

When the first ticket is merged, open a draft pull request from it into the default branch whose body says `Closes #NUMBER`. Tickets are merged on GitHub, so the local branch falls behind: fetch before you cut a ticket's branch, and cut it from `origin/spec/NUMBER-SLUG`. For step 3, bring the local branch to what GitHub has, in the worktree where the final check runs:

    git fetch && git worktree add -B spec/NUMBER-SLUG ~/worktrees/REPOSITORY/NUMBER/final origin/spec/NUMBER-SLUG

After a rebase there, push it with `--force-with-lease`.

**The checks on a commit.** For a pull request, `gh pr checks PULL_REQUEST --watch`. The spec's branch has no pull request until its first ticket is merged, so ask for the runs on its head commit:

    gh run list --branch spec/NUMBER-SLUG --commit SHA --json databaseId,status,conclusion
    gh run watch ID --exit-status

No run for that commit yet means the checks haven't started: wait a little and ask again.

**A comment that is edited in place.** `gh issue comment --edit-last` edits whichever comment this account wrote last, which may be another one: on a single issue the build notes and the builder's notes are both the agent account's. Find the comment by its first line and write to it by its ID:

    gh api repos/{owner}/{repo}/issues/NUMBER/comments --paginate --jq '.[] | select(.body | startswith("## Build notes")) | .id'
    gh api -X PATCH repos/{owner}/{repo}/issues/comments/ID -F body=@FILE

If there is none yet, write it with `gh issue comment NUMBER --body-file FILE`.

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

**Hand over.** Mark the pull request ready and ask for the user's review. They merge it with the rebase method, which keeps one commit per ticket. That gives the commits new IDs, so the spec's branch never looks merged to git: it is merged when `gh pr view PULL_REQUEST --json state` says `MERGED`.

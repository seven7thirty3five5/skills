# Setting up GitHub

Read this when specs and tickets are kept on GitHub. It is step 5 of the skill: do its four parts in order, then come back for the settings file.

The workflow makes one hard promise: nothing reaches the default branch unless the user approved that exact commit. These parts make that true on GitHub where it can be, and the table at the end says where it can't.

The flags were checked against `gh` 2.108 on 2026-12-23. The ruleset's field names were read from a live repository's rules, but this ruleset has not been applied anywhere yet. If the API rejects something, read the error, fix the call, and tell the user so this file gets corrected.

In `gh api` paths, `{owner}` and `{repo}` are filled in by `gh` from the current repository. Angle brackets are yours to fill in. `<maintainer>` is the user's own login, which in an organization is not `{owner}`.

## First, look

    gh repo view --json owner,isInOrganization,visibility,defaultBranchRef,viewerPermission
    gh api repos/{owner}/{repo}/collaborators --jq '.[] | select(.permissions.admin) | .login'
    gh api repos/{owner}/{repo}/rulesets
    gh auth status

The second line lists everyone with admin. More than one name there means the merge rule can't promise that the user approved, only that an admin did.

Tell the user who owns the repository, who else has admin on it, whether it is public, the merge methods, any rulesets, `CODEOWNERS`, CI, and which accounts `gh` is logged in as. Two things limit what GitHub can enforce, and the final table has to say so where they apply:

- Rulesets and code-owner review exist on public repositories and on paid plans. On a private repository on the free plan, nothing enforces the merge rule.
- The rule assumes the user is the repository's only admin. Every other admin, and in an organization every owner, holds the same bypass.

## Part 1: The agent account

Nobody can approve their own pull request on GitHub. If agents opened pull requests as the user, the user couldn't be required to approve them. So agents get an account of their own. The account, its password and its token are the user's to handle, in their browser and their own terminal. Keep tokens out of this conversation: check that one works without printing it. These steps are the user's:

1. Create a second GitHub account for their agents. GitHub allows each person one machine account.
2. Invite it to the repository with write access, and accept as that account.
3. As that account, create a token that can push code and write issues and pull requests but can't change workflow files.
4. In their own terminal, add the account to `gh` with that token, then switch `gh` back to themselves.

The token is a classic personal access token with the scopes `repo` and `read:org`, and without `workflow`. Leaving `workflow` out is what stops the account pushing changes under `.github/workflows/`. Fine-grained tokens may not reach a repository their owner is only a collaborator on, so check GitHub's current docs before choosing one.

The invitation, which the user's session can send once they agree:

    gh api -X PUT repos/{owner}/{repo}/collaborators/<agent>

In the user's own terminal:

    gh auth login --hostname github.com --git-protocol https --with-token
    gh auth switch --user <maintainer>

The first command reads the token from standard input: paste it, press Enter, then Ctrl-D. It also makes the new account the active one, which is why the second command follows.

Checks:

    gh auth status
    GH_TOKEN="$(gh auth token --user <agent>)" gh api user --jq .login
    GH_TOKEN="$(gh auth token --user <agent>)" gh api -i user | grep -i '^x-oauth-scopes'
    gh api repos/{owner}/{repo}/collaborators/<agent>/permission --jq .permission
    git remote get-url origin
    git config --get-all credential.https://github.com.helper

The remote should start with `https://`, and the helper should name `gh auth git-credential`. If it doesn't, `gh auth setup-git` sets it, and the user can switch an SSH remote with `git remote set-url`.

The email that links a commit to the agent account:

    gh api users/<agent> --jq '"\(.id)+\(.login)@users.noreply.github.com"'

Every one of those checks has to pass: `gh` lists both accounts with the user's active, the token answers as the agent account, its scopes leave out `workflow`, the account has write access and no more, and the remote is HTTPS with `gh` as git's credential helper. Over SSH a push goes out under the user's own key, whatever token is set.

## Part 2: Files, in one pull request

Open one pull request as the user with a CI workflow, `CODEOWNERS`, the two notes files and two blocks in `AGENTS.md`. Leave it open until part 4.

**CI.** A workflow that runs the check command in a job named `check`, on every pull request whatever branch it targets and on every push to a `spec/` branch. That way a ticket is checked before it is merged into its spec's branch, and the spec's branch after.

The workflow's triggers, with one job named `check` that runs the check command:

```yaml
on:
  pull_request:
  push:
    branches: ["spec/**"]
```

`pull_request` has no branch filter on purpose: ticket pull requests target spec branches. Ticket branches are named for their slice, with no `spec/` prefix, so the push rule fires only for spec branches.

**`CODEOWNERS`.** One line naming the user for everything. Never the agent account, which could then approve for them.

`.github/CODEOWNERS`, one line:

    * @<maintainer>

GitHub skips a line it can't parse without saying so. Check the pull request's branch. Without `ref`, this reads the default branch, where the file isn't yet, and answers 404:

    gh api "repos/{owner}/{repo}/codeowners/errors?ref=<branch>"

**The tracker notes.** `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md` and the `## Agent skills` block in `AGENTS.md`, written as step 6 of the skill says.

**`AGENTS.md`.** This block too, for any agent that works in the repository. Keep it to what an agent can't work out from the repository, because it is read on every run.

    ## Workflow
    - Check: `<command>` runs everything CI runs. A change isn't done until it passes.
    - Maintainer: @<maintainer>. Only they approve and merge into the default branch.
    - Agent account: @<agent>. Agents open pull requests and comment as it, and commit as `<name> <email>`.
    - Check-defining files: `.github/`, `AGENTS.md`, <the check command's own files>. Change them only when a ticket says to.
    - Pull request titles are Conventional Commits.

## Part 3: The merge rule

Propose these, and apply each on a yes. On a private repository on the free plan GitHub refuses rulesets: skip them, say so, and let the final table say that nothing enforces the merge rule there.

**Merge settings.** Squash and rebase only, with the pull request's title and description as the squash commit's message, and branches deleted on merge.

    gh repo edit --enable-squash-merge --enable-rebase-merge --enable-merge-commit=false --delete-branch-on-merge --enable-auto-merge=false
    gh api -X PATCH repos/{owner}/{repo} -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY

Squash is how a ticket is merged into its spec's branch and how a single issue's pull request is merged. Rebase is how the user merges a spec's pull request, which keeps one commit per ticket.

**A ruleset on the default branch.** Changes arrive by pull request, a code owner approves, an approval is dismissed when new commits arrive, review threads are resolved, `check` has passed on a branch that is up to date, and there are no force pushes and no deletion. An admin can bypass it through a pull request, which the user needs for their own pull requests.

    gh api -X POST repos/{owner}/{repo}/rulesets --input ruleset.json

```json
{
  "name": "Maintainer approval on the default branch",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "bypass_actors": [
    {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}
  ],
  "rules": [
    {"type": "deletion"},
    {"type": "non_fast_forward"},
    {"type": "pull_request", "parameters": {
      "required_approving_review_count": 1,
      "require_code_owner_review": true,
      "dismiss_stale_reviews_on_push": true,
      "require_last_push_approval": false,
      "required_review_thread_resolution": true,
      "allowed_merge_methods": ["squash", "rebase"]
    }},
    {"type": "required_status_checks", "parameters": {
      "strict_required_status_checks_policy": true,
      "required_status_checks": [{"context": "check"}]
    }}
  ]
}
```

Role 5 is repository admin. On a personal repository with no other admin, that is the maintainer alone. The `pull_request` bypass mode still makes an admin open a pull request. It lets them merge one without an approval, which the maintainer needs for their own, and it works on anyone's pull request. So this rule is only as strong as the maintainer's login is private, and it doesn't bind another admin at all.

The strict policy is what requires the branch to be up to date with the default branch. Add the status-check rule only once a `check` job has run on a pull request. Before that, every pull request would wait for a check that never reports.

### Stricter: only an admin can merge

The ruleset above requires the maintainer's approval of the exact commit. It doesn't stop the agent account pressing merge once that approval is given. To close that, add a second ruleset whose one rule restricts updates, with admins as its only bypass:

```json
{
  "name": "Only admins update the default branch",
  "target": "branch",
  "enforcement": "active",
  "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
  "bypass_actors": [
    {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "pull_request"}
  ],
  "rules": [{"type": "update"}]
}
```

The cost is that every merge then asks the maintainer to confirm they are bypassing a rule. This one is untried: offer it, and test it on the first pull request if the user wants it.

**Labels.**

Create `spec`, and each of the five state labels, by its name in the middle column of `docs/agents/triage-labels.md`. Create only those the repository lacks, and leave the ones it has as they are:

    gh label list --limit 1000 --json name --jq '.[].name'
    gh label create spec --description "A spec: problem, solution and tickets"
    gh label create <label> --description "<what it means, in a few words>"

## Part 4: Merge, and read back

The user merges the pull request from part 2 once its `check` run is green. Then read the rules back from GitHub:

    gh api repos/{owner}/{repo}/rules/branches/<default branch>

## What to report

The table for step 7 of the skill, filled in for this repository:

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved that commit | The ruleset and `CODEOWNERS`. Nothing on a free private repository, and nothing against another admin |
| The checks passed on an up-to-date branch | The ruleset |
| Only the user presses merge | Agents' instructions. The agent account could merge a pull request the user has approved, unless the stricter ruleset is added |
| Agents can't change CI | The agent token's missing `workflow` scope |
| A change that makes the checks require less gets seen | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec or issue the user approved | The `ready-for-agent` label. Only accounts with write access can set a label, and the agent account is one of them |
| Agents can't act as the user | Nothing, while agents run on the user's machine as the user |

Be direct about the last row. An agent in a tab on the user's machine can reach the user's own `gh` login. The agent account stops accidents and makes the merge rule real for an agent that follows its instructions. Only a container or a separate operating-system user stops one that doesn't.

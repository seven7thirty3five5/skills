# A second account for the agents

Read this only when the user asked for it, after part 2 of `references/GITHUB.md`. With it, GitHub can require the user's approval of each pull request. It costs a second account, a token that expires, and one more approval for each change.

The rule assumes that the user is the repository's only admin. Every other admin, and in an organization every owner, has the same bypass. In a repository with other people, the rule also needs the user's approval for their pull requests. Say both before you start.

Nobody applied this to a real repository yet. On another host than GitHub, find that host's own way to the same result. On GitLab, a protected branch can limit who merges to a role. So give the user Maintainer and this account Developer, and let only Maintainers merge into the default branch.

## 1. The account

Nobody can approve their own pull request on GitHub. If agents opened pull requests as the user, GitHub could not require the user's approval. So agents get an account of their own. It does one thing: it pushes a finished branch and opens its pull request.

On a private repository on the free plan, nothing can require an approval, so the account gains little. Say so before you start.

Only the user handles the account, its password and its token, in their browser and their own terminal. Keep tokens out of this conversation: check that a token works without printing it. The user does these steps:

1. Create a second GitHub account for their agents. GitHub allows each person one machine account.
2. Invite it to the repository with write access, and accept as that account. This session can send the invitation when the user agrees.
3. As that account, create a classic personal access token with the scopes `repo` and `read:org`, and without `workflow`. Without `workflow`, the account cannot push changes under `.github/workflows/`. A fine-grained token may not reach a repository on which its owner is only a collaborator. So check GitHub's current documentation before you choose one.
4. In their own terminal, add the account to `gh` with that token. `gh` can read the token from standard input, so that it appears in no command. `gh` makes an added account the active one, so the user then switches `gh` back to their own account.
5. Give this account access to nothing else, because a classic token reaches every repository that its account does. Note the day on which the token expires, for the settings file.

With an agent account, check all of this. Continue only when all of it is true:

- `gh` lists both accounts, and the user's is active.
- The token answers as the agent account. Pass it from `gh`'s own store directly into that one call, so that it is never shown.
- Its scopes do not include `workflow`. GitHub names a token's scopes in a header of its answer.
- The account has write access to the repository, and no more.

The email that links a commit to the agent account is its no-reply address, `ID+LOGIN@users.noreply.github.com`, with the account's numeric ID.

## 2. Who approves

**`CODEOWNERS`,** at `.github/CODEOWNERS`: one line that names the user for everything.

- If the project has this file, change it only as the user says. Look who it names for each path. Anybody that it names besides the user can give the approval there. Say so, and put it in the final table.
- Never name the agent account, because it could then approve for the user.
- GitHub skips a line that it cannot parse, and does not say so. So ask GitHub for the file's errors on the pull request's branch. The default branch does not have the file yet.

**One more active ruleset on the default branch.** The repository admin role may bypass it, and only through a pull request. It is separate from the ruleset for the checks, because a bypass passes a whole ruleset:

- One approval is required, and it has to come from a code owner.
- New commits dismiss an approval.

Only the admin role is on that bypass list. GitHub's API takes a role as a plain number: admin is 5. The number 4 is write, the role that the agent account has. With 4 on the list, that account could pass the rule.

The bypass lets the user merge their own pull requests, which nobody else can approve. It works on anyone's pull request. So the rule is only as strong as the user's login is private, and it does not bind another admin at all.

The rule also blocks the pull requests that are open already. Tell the user which.

**Stricter: only an admin can merge.** The rulesets require the user's approval of the change. They do not stop the agent account from merging after that approval. One more rule in this ruleset prevents that: it restricts updates to the default branch. The cost is that every merge then asks the user whether they want to bypass a rule. Nobody tried this yet. Offer it, and test it on the first pull request if the user wants it.

Read the ruleset back from GitHub, as the user. Its bypass list has only the admin role, through a pull request. Ask the user to look once at the ruleset's page, which shows that list in words.

## 3. The lines for the settings file

Fill in `[agent_account]` in `settings.toml`. These two lines are written out here because a mistake in one acts on GitHub as the user, and nobody sees it.

For a repository on a company's own GitHub server, put that server's name in place of `github.com`. Add `--hostname` with that name to `gh auth token`. Use `GH_ENTERPRISE_TOKEN` in place of `GH_TOKEN`.

- `run_as`:

      ( GH_TOKEN="$(gh auth token --user LOGIN)" && [ -n "$GH_TOKEN" ] && export GH_TOKEN && COMMAND )

- `push`, in place of the line that is there. It is a `COMMAND` for the line above. It names the address, because over SSH a push would use the user's own key:

      git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/OWNER/REPO.git COMMIT:refs/heads/BRANCH

  `references/HAND-OVER.md` says what to put in for `COMMIT` and `BRANCH`.

Try both lines once, on the user's yes:

1. In a temporary worktree on a new branch, commit one small file. Its author and committer are the agent account's name and no-reply address.
2. Push the branch, and open a draft pull request with a title that calls it a trial.
3. Change the commit, and push it again with a lease.
4. Check on GitHub that the agent account did all of this, and that `check` ran.
5. Close the pull request. Delete the branch in both places, and remove the worktree.

## What changes in the report

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The approval ruleset and `CODEOWNERS`. New commits need a new approval. Nothing against another admin |
| Only the user presses merge | Agents' instructions. This account could merge a pull request that the user approved, unless the stricter rule is added |
| A change to CI passes through the user's hands | The token's missing `workflow` scope: only the user can push a branch that changes `.github/workflows/` |

An agent on the user's machine can still reach the user's own login, and the token of this account.

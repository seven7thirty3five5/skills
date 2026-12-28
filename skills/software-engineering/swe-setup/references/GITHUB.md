# Setting up GitHub

Read this when the project's git host is GitHub. It is step 4 of the skill. Do its parts in order, then continue with step 5.

Specs, tickets and reviews never go to GitHub. Each finished work item goes there as one pull request. The workflow makes one hard promise about it: nothing reaches the default branch unless the user approved the change. These parts make that true on GitHub where that is possible. The table at the end says where it is not.

`gh` and GitHub's REST API do everything here, and their own help and documentation say how. This file says what has to be true afterwards, and names what is easy to get wrong. Nobody applied it to a real repository yet. If GitHub refuses something, read the error, fix the call, and tell the user, so that somebody can fix this file.

## First, look

Tell the user:

- who owns the repository, and whether that is an organization
- whether it is public
- its default branch
- everyone who has admin rights on it
- the merge methods that it allows
- any rulesets, `CODEOWNERS` and CI
- which accounts `gh` is signed in as.

Two things limit what GitHub can enforce. Where they apply, the final table has to say so:

- Rulesets and code-owner review exist on public repositories and on paid plans. On a private repository on the free plan, nothing enforces the merge rule.
- The rule assumes that the user is the repository's only admin. Every other admin, and in an organization every owner, has the same bypass. With more than one admin, the rule cannot promise that the user approved, only that an admin did.

## Part 1: The agent account

Nobody can approve their own pull request on GitHub. If agents opened pull requests as the user, GitHub could not require the user's approval. So agents get an account of their own. It does one thing: it pushes a finished branch and opens its pull request.

On a private repository on the free plan, nothing can require an approval, so the account gains little. Say so, and leave it out if the user agrees. The settings file then says `Agent account: none`, and agents open pull requests as the user.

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

## Part 2: Files, in one pull request

Open one pull request as the user. It has a CI workflow, `CODEOWNERS`, a block in `AGENTS.md`, and what step 2 of the skill adds to the project. Make it in a temporary worktree, on a branch from the default branch as it is on GitHub. Then the main folder, and what the user did not commit there, stay as they are. Leave the pull request open until part 4.

**CI.** The job `check` runs on every pull request into the default branch.

- **The project has CI:** keep it, and ask the user which of its jobs a change has to pass. If those jobs leave out part of the full check, add a job that runs it. Then add a job named `check` that waits for all of these jobs. It runs whatever their result is (`if: always()`), and fails unless every one of them succeeded. Without that, GitHub skips it when one of them fails, and allows the merge.
- **The project has no CI:** write a workflow with one job named `check`. It prepares the checkout and runs the full check. It has read access to the repository and no secrets.
- No other condition and no path filter may skip `check`, because GitHub counts a skipped job as passed.

**`CODEOWNERS`,** at `.github/CODEOWNERS`: one line that names the user for everything.

- If the project has this file, change it only as the user says. Look who it names for each path. Anybody that it names besides the user can give the approval there. Say so, and put it in the final table.
- Never name the agent account, because it could then approve for the user.
- GitHub skips a line that it cannot parse, and does not say so. So ask GitHub for the file's errors on the pull request's branch. The default branch does not have the file yet.

**`AGENTS.md`.** Add these lines, for any agent that works in the repository, whoever runs it. They say nothing about this workflow, or about the user's accounts and machine, because other people work here in another way. If the file says the same already, do not change it.

    ## Checks
    - `<command>` runs everything CI runs. A change isn't done until it passes.

    ## Git
    - Commit messages are Conventional Commits, such as `feat(export): add a button`.
    - One logical change per commit. The body says why, when that isn't obvious.

    ## Words and decisions
    - `GLOSSARY.md`, where there is one, has the words this project uses for its own things. Use them in code, tests and texts.
    - `docs/adr/`, where there is one, has the decisions behind the design. Don't undo one in passing.

Fit the lines to the project:

- **The full check is a command of its own:** the first line names that command. Add one more line that names the quick check, for use during the work.
- **Commit messages follow another form,** or a contributing guide gives one: write that form under `## Git` in place of the first line. Look at the history first.
- **The project keeps a glossary or its decisions under another name:** name those in place of the two here.
- **A file that only some agents read has rules that apply to every agent:** if the user agreed, move those rules in here. One line in that file points to this one.

The user's personal habits do not go here. They belong in the instructions file that each of the user's agents reads for every project.

Create no glossary and no decisions now. The first change that decides on a term or makes such a decision brings the file.

## Part 3: The merge rules

Propose each of these, and apply it on the user's yes. On a private repository on the free plan, GitHub refuses rulesets. Skip them there, say so, and let the final table say that nothing enforces the merge rules.

First look for rules that exist already, both rulesets and the older branch protection. GitHub applies them all together. A rule that asks for signed commits or a merge queue changes how a merge works here.

**Merge settings:**

- Squash and rebase are allowed, and merge commits are not.
- A squash commit takes the pull request's title and description as its message.
- GitHub deletes branches on merge, and auto-merge is off.

The user merges a single issue's pull request with squash. They merge a spec's pull request with rebase, which keeps one commit per ticket. If they want a spec to be one commit too, leave rebase off. `Merge a spec with` in `settings.md` then also says squash.

**Two rulesets on the default branch,** both active. There are two because a bypass passes a whole ruleset. With only one, the user would skip the checks each time they merged a pull request of their own.

*The checks,* which nobody may bypass:

- Changes arrive by pull request, merged by squash or rebase.
- The `check` job passed, on a branch that is up to date with the default branch. Name GitHub Actions as the source that it has to come from, so that nothing else can report a `check`.
- No force push, and no deletion.

*The approval,* which the repository admin role may bypass, and only through a pull request:

- One approval is required, and it has to come from a code owner.
- New commits dismiss an approval.

Only the admin role is on that bypass list. GitHub's API takes a role as a plain number: admin is 5. The number 4 is write, the role that the agent account has. With 4 on the list, that account could pass the rule.

The bypass lets the user merge their own pull requests, which nobody else can approve. It works on anyone's pull request. So the rule is only as strong as the user's login is private, and it does not bind another admin at all.

Add the `check` requirement only after a `check` job ran on a pull request. Before that, every pull request would wait for a check that never reports. The rules also block the pull requests that are open already. Tell the user which, and that each has to be brought up to date, and approved, before it can be merged. Do not require that review threads are resolved: on a public repository, anyone's comment would then block a merge.

**Stricter: only an admin can merge.** The two rulesets require the user's approval of the change. They do not stop the agent account from merging after that approval. One more rule in the approval ruleset prevents that: it restricts updates to the default branch. The cost is that every merge then asks the user whether they want to bypass a rule. Nobody tried this yet. Offer it, and test it on the first pull request if the user wants it.

## Part 4: Merge, and read back

The user merges the pull request from part 2 when its `check` run is green. Then update the main folder, as the end of the skill's step 4 says.

If the rulesets were made, read both back from GitHub, as the user. Compare them with the lists in part 3, line by line:

- Both are active.
- The first has an empty bypass list.
- The second has only the admin role on its bypass list, through a pull request.

The rules that GitHub lists for a branch leave out the bypass list, so they are not enough. Say which line GitHub does not show. Ask the user to look once at each ruleset's page, which shows the bypass list in words.

## Part 5: One trial of the agent account

The settings file needs these lines, with the names filled in. With `Agent account: none`, it needs only the last three. They are written out here because a mistake in one acts on GitHub as the user, and nobody sees it.

For a repository on a company's own GitHub server, change three things. Put that server's name in place of `github.com`. Add `--hostname` with that name to `gh auth token`. Use `GH_ENTERPRISE_TOKEN` in place of `GH_TOKEN`, which `gh` does not read for such a server.

- As the agent account:

      ( GH_TOKEN="$(gh auth token --user LOGIN)" && [ -n "$GH_TOKEN" ] && export GH_TOKEN && COMMAND )

- Push, which is a `COMMAND` for the line above. It names the address, because over SSH a push would use the user's own key:

      git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/OWNER/REPO.git COMMIT:refs/heads/BRANCH

  `references/HAND-OVER.md` says what to put in for `COMMIT` and `BRANCH`.

- Agents get: `GH_TOKEN=none`. GitHub refuses that token, so `gh` fails and does not use the user's login.

- Hear of a review or a merge, where `URL` stands for the pull request's address:

      gh event listen --resource URL --event com.github.pull_request.review.submitted.v1,com.github.pull_request.comment.created.v1,com.github.pull_request.state.changed.v1

  This is a preview that GitHub switches on for one account at a time, and `gh` has it since 2.105. Try it as the user, with `--timeout 10s`, on the pull request from part 2, even if that one is merged already. If it prints that it is listening, write the line. If GitHub refuses it, or `gh` does not know it, write `none`. The user then says when they merged.

With an agent account, try the first two lines once now, on the user's yes:

1. In a temporary worktree on a new branch, commit one small file. Its author and committer are the agent account's name and no-reply address.
2. Push the branch, and open a draft pull request with a title that calls it a trial.
3. Change the commit, and push it again with a lease.
4. Check on GitHub that the agent account did all of this, and that `check` ran.
5. Close the pull request. Delete the branch in both places, and remove the worktree.

## What to report

The table for step 6 of the skill, filled in for this repository. Where a rule or the account was left out, the row says "agents' instructions only":

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The approval ruleset and `CODEOWNERS`. New commits need a new approval. A rebase merge gives the approved commits new IDs. Nothing on a free private repository, and nothing against another admin |
| The checks passed on an up-to-date branch | The checks ruleset, for the user too. The project's own files decide what the checks cover, and agents can change those files |
| Only the user presses merge | Agents' instructions. The agent account could merge a pull request that the user approved, unless the stricter rule is added |
| A change to CI passes through the user's hands | The agent token's missing `workflow` scope: only the user can push a branch that changes `.github/workflows/`. This does not cover other files of CI |
| Somebody sees a change that makes the checks require less | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec or issue that the user approved | The state `ready-for-agent` in the workflow folder, which is no lock |
| Agents cannot act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

Be direct about the last two rows. An agent in a pane on the user's machine can reach the user's own `gh` login. A program that the agent runs can reach it too, such as a dependency's install script. That program can also read the agent account's token. The agent account stops accidents, and makes the merge rule real for an agent that follows its instructions. Only a container or a separate operating-system user stops an agent that does not.

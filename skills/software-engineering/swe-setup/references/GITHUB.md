# Setting up GitHub

Read this when the project's git host is GitHub. It is step 4 of the skill: do its parts in order, then go on to the folder.

Specs, tickets and reviews never go there. One pull request does for each finished piece of work, and the workflow makes one hard promise about it: nothing reaches the default branch unless the user approved the change. These parts make that true on GitHub where it can be, and the table at the end says where it can't.

`gh` and GitHub's REST API do everything here, and their own help and documentation say how. This file says what has to be true afterwards, and names what is easy to get wrong. None of it has been applied to a real repository yet: if GitHub refuses something, read the error, fix the call, and tell the user so that this file gets corrected.

## First, look

Tell the user who owns the repository and whether that is an organization, whether it is public, its default branch, everyone who has admin on it, the merge methods it allows, any rulesets, `CODEOWNERS`, CI, and which accounts `gh` is signed in as. Two things limit what GitHub can enforce, and the final table has to say so where they apply:

- Rulesets and code-owner review exist on public repositories and on paid plans. On a private repository on the free plan, nothing enforces the merge rule.
- The rule assumes the user is the repository's only admin. Every other admin, and in an organization every owner, holds the same bypass. With more than one, the rule can't promise that the user approved, only that an admin did.

## Part 1: The agent account

Nobody can approve their own pull request on GitHub. If agents opened pull requests as the user, the user couldn't be required to approve them. So agents get an account of their own, which does one thing: it pushes a finished branch and opens its pull request. On a private repository on the free plan, where nothing can require an approval, it gains little: say so, and leave it out if the user agrees. The settings file then says `Agent account: none`, and pull requests are opened as the user. The account, its password and its token are the user's to handle, in their browser and their own terminal. Keep tokens out of this conversation: check that one works without printing it. These steps are the user's:

1. Create a second GitHub account for their agents. GitHub allows each person one machine account.
2. Invite it to the repository with write access, and accept as that account. This session can send the invitation once they agree.
3. As that account, create a classic personal access token with the scopes `repo` and `read:org`, and without `workflow`. Leaving `workflow` out is what stops the account pushing changes under `.github/workflows/`. A fine-grained token may not reach a repository that its owner is only a collaborator on, so check GitHub's current documentation before choosing one.
4. In their own terminal, add the account to `gh` with that token, which `gh` can read from standard input so that it appears in no command. Adding an account makes it the active one, so they then switch `gh` back to themselves.
5. Give this account access to nothing else: a classic token reaches every repository that its account does. Note the day the token expires, for the settings file.

With an agent account, check all of this, and go on only when all of it holds:

- `gh` lists both accounts, with the user's active.
- The token answers as the agent account. Pass it from `gh`'s own store straight into that one call, so that it is never shown.
- Its scopes leave out `workflow`. GitHub names a token's scopes in a header of its answer.
- The account has write access to the repository, and no more.

The email that links a commit to the agent account is its no-reply address, `ID+LOGIN@users.noreply.github.com`, with the account's numeric ID.

## Part 2: Files, in one pull request

Open one pull request as the user with a CI workflow, `CODEOWNERS`, a block in `AGENTS.md`, and what step 2 of the skill adds to the project. Make it in a throwaway worktree, on a branch from the default branch as it is on GitHub, so that the main folder and what the user hasn't committed there stay as they are. Leave it open until part 4.

- **CI.** If the project has CI, keep it, and ask the user which of its jobs a change has to pass. If those leave out part of the whole check, add a job that runs it. Then a job named `check` waits for all of these, runs whatever became of them (`if: always()`), and fails unless every one of them succeeded: without that, GitHub skips it when one of them fails, and lets the merge through. Otherwise write a workflow with one job named `check`, which prepares the checkout and runs the whole check, with read access to the repository and no secrets. No other condition and no path filter may skip `check`: GitHub counts a skipped job as passed. It runs on every pull request into the default branch.
- **`CODEOWNERS`,** at `.github/CODEOWNERS`: one line naming the user for everything. If the project has one, change it only as the user says, and look who it names for each path: anybody it names besides the user can give the approval there. Say so, and put it in the final table. Never the agent account, which could then approve for them. GitHub skips a line it can't parse without saying so, so ask GitHub for the file's errors on the pull request's branch: the default branch doesn't have the file yet.
- **`AGENTS.md`.** These lines, for any agent that works in the repository, whoever runs it. They say nothing about this workflow or about the user's accounts and machine, because other people work here another way. If the file says the same already, leave it alone.

      ## Checks
      - `<command>` runs everything CI runs. A change isn't done until it passes.

      ## Git
      - Commit messages are Conventional Commits, such as `feat(export): add a button`.
      - One logical change per commit. The body says why, when that isn't obvious.

      ## Words and decisions
      - `GLOSSARY.md`, where there is one, has the words this project uses for its own things. Use them in code, tests and texts.
      - `docs/adr/`, where there is one, has the decisions behind the design. Don't undo one in passing.

  Where the whole check is a command of its own, the first line names that one, and one more names the quick check, for while someone works. Look at the history first. If its commit messages follow another form, or a contributing guide gives one, write that form under `## Git` in place of the first line. If it keeps a glossary or its decisions under another name, name those in place of the two here. If the user agreed to it, what holds for every agent in a file that only some agents read moves in here, and one line there points to this file. The user's personal habits don't go here. They belong in the instructions file that each of their agents reads for every project.

  Create neither a glossary nor decisions now: the first change that settles a term or such a decision brings the file.

## Part 3: The merge rules

Propose each of these, and apply it on a yes. On a private repository on the free plan GitHub refuses rulesets: skip them, say so, and let the final table say that nothing enforces the merge rules there. Look first for rules that are there already, rulesets and the older branch protection both: GitHub applies them all together, and one that asks for signed commits or a merge queue changes how a merge works here.

**Merge settings.** Squash and rebase are allowed, and merge commits are not. A squash commit takes the pull request's title and description as its message. Branches are deleted on merge, and auto-merge is off. Squash is how a single issue's pull request is merged. Rebase is how the user merges a spec's pull request, which keeps one commit per ticket. If they want a spec to be one commit as well, leave rebase off, and `Merge a spec with` in `settings.md` says squash too.

**Two rulesets on the default branch,** both active. They are two because a bypass passes a whole ruleset: in one, the user would skip the checks each time they merged a pull request of their own.

*The checks,* which nobody may bypass:

- changes arrive by pull request, merged by squash or rebase;
- the `check` job has passed, on a branch that is up to date with the default branch. Name GitHub Actions as the source it has to come from, so that nothing else can report a `check`;
- no force push, and no deletion.

*The approval,* which the repository admin role may bypass, and only through a pull request:

- one approval is required, and it has to come from a code owner;
- an approval is dismissed when new commits arrive.

Nothing but the admin role is on that bypass list. GitHub's API takes a role as a bare number: admin is 5. 4 is write, the role the agent account has, and with it that account could pass the rule. The bypass is what lets the user merge their own pull requests, which nobody else can approve. It works on anyone's pull request, so the rule is only as strong as the user's login is private, and it doesn't bind another admin at all.

Add the `check` requirement only once a `check` job has run on a pull request: before that, every pull request would wait for a check that never reports. The rules hold up the pull requests that are open already, too: tell the user which, and that each has to be brought up to date, and approved, before it can be merged. Don't require that review threads are resolved: on a public repository, anyone's comment would then hold up a merge.

**Stricter: only an admin can merge.** The two rulesets require the user's approval of the change. They don't stop the agent account pressing merge once that approval is given. One more rule in the approval ruleset closes that: it restricts updates to the default branch. The cost is that every merge then asks the user to confirm that they are bypassing a rule. It is untried: offer it, and test it on the first pull request if the user wants it.

## Part 4: Merge, and read back

The user merges the pull request from part 2 once its `check` run is green. Then bring the main folder up to date, as the end of the skill's step 4 says.

Where the rulesets were made, read both back from GitHub, as the user, and compare them with the lists in part 3, line by line: both are active, the first has an empty bypass list, and the second's holds the admin role alone, through a pull request. The rules that GitHub lists for a branch leave the bypass list out, so they are not enough. Say which line GitHub doesn't show, and ask the user to look once at each ruleset's page, where the bypass list is in words.

## Part 5: One trial of the agent account

The settings file needs these lines, with the names filled in. With `Agent account: none`, it needs only the last three. They are written out because a slip in one acts on GitHub as the user, and nobody sees it. For a repository on a GitHub server of a company's own, put that server's name in place of `github.com`, add `--hostname` with it to `gh auth token`, and use `GH_ENTERPRISE_TOKEN` in place of `GH_TOKEN`, which `gh` doesn't read for such a server.

- As the agent account:

      ( GH_TOKEN="$(gh auth token --user LOGIN)" && [ -n "$GH_TOKEN" ] && export GH_TOKEN && COMMAND )

- Push, which is a `COMMAND` for the line above. It names the address, because over SSH a push would go out under the user's own key:

      git -c credential.helper= -c credential.helper='!gh auth git-credential' push https://github.com/OWNER/REPO.git COMMIT:refs/heads/BRANCH

  `references/HAND-OVER.md` says what goes in for `COMMIT` and `BRANCH`.

- Agents get: `GH_TOKEN=none`. GitHub refuses that token, so `gh` fails instead of using the user's login.

- Hear of a review or a merge, where `URL` stands for the pull request's address:

      gh event listen --resource URL --event com.github.pull_request.review.submitted.v1,com.github.pull_request.comment.created.v1,com.github.pull_request.state.changed.v1

  This is a preview that GitHub turns on for one account at a time, and `gh` has it since 2.105. Try it as the user, with `--timeout 10s`, on the pull request from part 2, also when that one is merged already. If it prints that it is listening, write the line. If GitHub refuses it, or `gh` doesn't know it, write `none`: the user then says when they have merged.

With an agent account, try the first two once now, on the user's yes. In a throwaway worktree on a new branch, commit one small file with the agent account's name and no-reply address as author and committer, push the branch, open a draft pull request that is titled as a trial, change the commit and push it again with a lease. See on GitHub that all of it was done by the agent account and that `check` ran. Then close the pull request, and remove the branch in both places and the worktree.

## What to report

The table for step 6 of the skill, filled in for this repository. Where a rule or the account was left out, the row says "agents' instructions only":

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The approval ruleset and `CODEOWNERS`. New commits need a new approval. A rebase merge gives the approved commits new IDs. Nothing on a free private repository, and nothing against another admin |
| The checks passed on an up-to-date branch | The checks ruleset, for the user too. What the checks cover is up to the project's own files, which agents can change |
| Only the user presses merge | Agents' instructions. The agent account could merge a pull request the user has approved, unless the stricter rule is added |
| A change to CI passes through the user's hands | The agent token's missing `workflow` scope: a branch that changes `.github/workflows/` can only be pushed by the user. Other files of CI are not covered |
| A change that makes the checks require less gets seen | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec or issue the user approved | The state `ready-for-agent` in the record, which is no lock |
| Agents can't act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

Be direct about the last two rows. An agent in a pane on the user's machine can reach the user's own `gh` login, and so can a program it runs, such as a dependency's install script, which can also read the agent account's token. The agent account stops accidents and makes the merge rule real for an agent that follows its instructions. Only a container or a separate operating-system user stops one that doesn't.

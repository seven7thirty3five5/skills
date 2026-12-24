# Setting up GitHub

Read this when specs and tickets are kept on GitHub. It is step 5 of the skill: do its parts in order, then come back for the settings file.

The workflow makes one hard promise: nothing reaches the default branch unless the user approved the change. These parts make that true on GitHub where it can be, and the table at the end says where it can't.

`gh` and GitHub's REST API do everything here, and their own help and documentation say how. This file says what has to be true afterwards, and names what is easy to get wrong. None of it has been applied to a real repository yet: if GitHub refuses something, read the error, fix the call, and tell the user so that this file gets corrected.

## First, look

Tell the user who owns the repository and whether that is an organization, whether it is public, its default branch, everyone who has admin on it, the merge methods it allows, any rulesets, `CODEOWNERS`, CI, and which accounts `gh` is signed in as. Two things limit what GitHub can enforce, and the final table has to say so where they apply:

- Rulesets and code-owner review exist on public repositories and on paid plans. On a private repository on the free plan, nothing enforces the merge rule.
- The rule assumes the user is the repository's only admin. Every other admin, and in an organization every owner, holds the same bypass. With more than one, the rule can't promise that the user approved, only that an admin did.

## Part 1: The agent account

Nobody can approve their own pull request on GitHub. If agents opened pull requests as the user, the user couldn't be required to approve them. So agents get an account of their own. The account, its password and its token are the user's to handle, in their browser and their own terminal. Keep tokens out of this conversation: check that one works without printing it. These steps are the user's:

1. Create a second GitHub account for their agents. GitHub allows each person one machine account.
2. Invite it to the repository with write access, and accept as that account. This session can send the invitation once they agree.
3. As that account, create a classic personal access token with the scopes `repo` and `read:org`, and without `workflow`. Leaving `workflow` out is what stops the account pushing changes under `.github/workflows/`. A fine-grained token may not reach a repository that its owner is only a collaborator on, so check GitHub's current documentation before choosing one.
4. In their own terminal, add the account to `gh` with that token, which `gh` can read from standard input so that it appears in no command. Adding an account makes it the active one, so they then switch `gh` back to themselves.
5. Give this account access to nothing else: a classic token reaches every repository that its account does. Note the day the token expires, for the settings file.

Then check all of this, and go on only when all of it holds:

- `gh` lists both accounts, with the user's active.
- The token answers as the agent account. Pass it from `gh`'s own store straight into that one call, so that it is never shown.
- Its scopes leave out `workflow`. GitHub names a token's scopes in a header of its answer.
- The account has write access to the repository, and no more.
- The remote is HTTPS, and git's credential helper for GitHub is `gh`. Over SSH a push goes out under the user's own key, whatever token is set. `gh` can set the helper, and the user can switch an SSH remote.

The email that links a commit to the agent account is its no-reply address, `ID+LOGIN@users.noreply.github.com`, with the account's numeric ID.

## Part 2: Labels

Create the label `spec`, and each label in the "States" table of the tracker notes, where the repository doesn't have it. If it already uses one of those names for something else, `spec` included, agree another label with the user, and write that one into the notes in part 3.

## Part 3: Files, in one pull request

Open one pull request as the user with a CI workflow, `CODEOWNERS`, the tracker notes and two blocks in `AGENTS.md`. Leave it open until part 5.

- **CI.** If the project has CI, keep it, and ask the user which of its jobs a change has to pass. Then a job named `check` waits for those, runs whatever became of them (`if: always()`), and fails unless every one of them succeeded: without that, GitHub skips it when one of them fails, and lets the merge through. Otherwise write a workflow with one job named `check`, which prepares the checkout and runs the check command, with read access to the repository and no secrets. No other condition and no path filter may skip `check`: GitHub counts a skipped job as passed. It runs on every pull request, whatever branch it targets, because ticket pull requests target spec branches. It also runs on every push to a branch under `spec/`, so that a spec's branch is checked after each ticket is merged into it. Ticket branches are named for their slice, with no `spec/` in front, so a push to one starts nothing.
- **`CODEOWNERS`,** at `.github/CODEOWNERS`: one line naming the user for everything. If the project has one, change it only as the user says. Never the agent account, which could then approve for them. GitHub skips a line it can't parse without saying so, so ask GitHub for the file's errors on the pull request's branch: the default branch doesn't have the file yet.
- **The tracker notes** and the `## Agent skills` block in `AGENTS.md`, written as step 6 of the skill says.
- **`AGENTS.md`.** This block too, for any agent that works in the repository. Keep it to what an agent can't work out from the repository, because it is read on every run.

      ## Workflow
      - Check: `<command>` runs everything CI runs. A change isn't done until it passes.
      - Maintainer: @<maintainer>. Only they approve and merge into the default branch.
      - Agent account: @<agent>. The workflow starts its agents as this account. Never run `gh auth switch`: it changes the account for the whole machine.
      - Check-defining files: `.github/`, `AGENTS.md`, <the check command's own files>. Change them only when a ticket says to.
      - Pull request titles are Conventional Commits.

## Part 4: The merge rules

Propose each of these, and apply it on a yes. On a private repository on the free plan GitHub refuses rulesets: skip them, say so, and let the final table say that nothing enforces the merge rules there. Look first for rules that are there already, rulesets and the older branch protection both: GitHub applies them all together, and one that asks for signed commits or a merge queue changes how a merge works here.

**Merge settings.** Squash and rebase are allowed, and merge commits are not. A squash commit takes the pull request's title and description as its message. Branches are deleted on merge, and auto-merge is off. Squash is how a ticket is merged into its spec's branch and how a single issue's pull request is merged. Rebase is how the user merges a spec's pull request, which keeps one commit per ticket.

**Two rulesets on the default branch,** both active. They are two because a bypass passes a whole ruleset: in one, the user would skip the checks each time they merged a pull request of their own.

*The checks,* which nobody may bypass:

- changes arrive by pull request, merged by squash or rebase;
- the `check` job has passed, on a branch that is up to date with the default branch. Name GitHub Actions as the source it has to come from, so that nothing else can report a `check`;
- no force push, and no deletion.

*The approval,* which the repository admin role may bypass, and only through a pull request:

- one approval is required, and it has to come from a code owner;
- an approval is dismissed when new commits arrive.

Nothing but the admin role is on that bypass list. GitHub's API takes a role as a bare number: admin is 5. 4 is write, the role the agent account has, and with it that account could pass the rule. The bypass is what lets the user merge their own pull requests, which nobody else can approve. It works on anyone's pull request, so the rule is only as strong as the user's login is private, and it doesn't bind another admin at all.

Add the `check` requirement only once a `check` job has run on a pull request: before that, every pull request would wait for a check that never reports. Don't require that review threads are resolved: on a public repository, anyone's comment would then hold up a merge.

**Stricter: only an admin can merge.** The two rulesets require the user's approval of the change. They don't stop the agent account pressing merge once that approval is given. One more rule in the approval ruleset closes that: it restricts updates to the default branch. The cost is that every merge then asks the user to confirm that they are bypassing a rule. It is untried: offer it, and test it on the first pull request if the user wants it.

## Part 5: Merge, and read back

The user merges the pull request from part 3 once its `check` run is green. Then bring the main folder to the default branch as it now is on GitHub, with a fast-forward, and see that the tracker notes are there: every other command looks for them in that folder. If it holds changes that aren't committed, say so and let the user do it.

Read both rulesets back from GitHub, as the user, and compare them with the lists in part 4, line by line: both are active, the first has an empty bypass list, and the second's holds the admin role alone, through a pull request. The rules that GitHub lists for a branch leave the bypass list out, so they are not enough. Say which line GitHub doesn't show, and ask the user to look once at each ruleset's page, where the bypass list is in words.

## Part 6: One trial of the builder

A builder has to push and comment on GitHub by itself, and nobody is there to answer when its harness asks. So try it once now, on the user's yes, after step 4's questions are answered. In a throwaway worktree on a new branch, start the builder's agent with the start line from the tracker notes, its values taken from part 1 and step 4 because the settings file isn't written yet, and have it do this without help: say which account `gh` answers as, commit one small file, push, open a draft pull request that is titled as a trial, comment on it, change the commit's message and force-push it as the tracker notes say. Every step has to work without a question on its screen, and as the agent account. If it stops at one, show the user the question: how that agent is set up is theirs to change. Then close the pull request, and remove the branch, the worktree and the tab.

The reviewer and the final checker don't use GitHub, so they need no trial.

## What to report

The table for step 7 of the skill, filled in for this repository:

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The approval ruleset and `CODEOWNERS`. New commits need a new approval. A rebase merge gives the approved commits new IDs. Nothing on a free private repository, and nothing against another admin |
| The checks passed on an up-to-date branch | The checks ruleset, for the user too. What the checks cover is up to the project's own files, which agents can change |
| Only the user presses merge | Agents' instructions. The agent account could merge a pull request the user has approved, unless the stricter rule is added |
| Agents can't change CI | The agent token's missing `workflow` scope, for the files under `.github/workflows/` and no others |
| A change that makes the checks require less gets seen | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec or issue the user approved | The `ready-for-agent` label. Only accounts with write access can set a label, and the agent account is one of them |
| Agents can't act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

Be direct about the last two rows. An agent in a tab on the user's machine can reach the user's own `gh` login, and so can a program it runs, such as a dependency's install script, which can also read the agent account's token. The agent account stops accidents and makes the merge rule real for an agent that follows its instructions. Only a container or a separate operating-system user stops one that doesn't.

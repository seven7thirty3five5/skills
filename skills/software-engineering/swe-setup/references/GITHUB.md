# Setting up GitHub

Read this when the project's git host is GitHub. It is step 4 of the skill. Do its parts in order, then continue with step 5.

Specs, tickets and reviews never go to GitHub. Each finished spec goes there as one pull request. Agents push the branch and open the pull request with the user's own login. Their instructions say that only the user merges. The table at the end says what enforces each promise.

If the user asks for more, a second account for the agents lets GitHub require the user's approval. Only then read `references/AGENT-ACCOUNT.md`. Do not propose it.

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

Rulesets exist on public repositories and on paid plans. On a private repository on the free plan, nothing enforces the merge rules.

## Part 1: Files, in one pull request

Open one pull request as the user. It has a CI workflow, a block in `AGENTS.md`, and what step 2 of the skill adds to the project. Make it in a temporary worktree, on a branch from the default branch as it is on GitHub. Then the main folder, and what the user did not commit there, stay as they are. Leave the pull request open until part 3.

**CI.** The job `check` runs on every pull request into the default branch.

- **The project has CI:** keep it, and ask the user which of its jobs a change has to pass. If those jobs leave out part of the full check, add a job that runs it. Then add a job named `check` that waits for all of these jobs. It runs whatever their result is (`if: always()`), and fails unless every one of them succeeded. Without that, GitHub skips it when one of them fails, and allows the merge.
- **The project has no CI:** write a workflow with one job named `check`. It prepares the checkout and runs the full check. It has read access to the repository and no secrets.
- No other condition and no path filter may skip `check`, because GitHub counts a skipped job as passed.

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

## Part 2: The merge rules

Propose each of these, and apply it on the user's yes. On a private repository on the free plan, GitHub refuses rulesets. Skip them there, say so, and let the final table say that nothing enforces the merge rules.

First look for rules that exist already, both rulesets and the older branch protection. GitHub applies them all together. A rule that asks for signed commits or a merge queue changes how a merge works here.

**Merge settings:**

- Squash and rebase are allowed, and merge commits are not.
- A squash commit takes the pull request's title and description as its message.
- GitHub deletes branches on merge, and auto-merge is off.

The user merges the pull request of a spec without tickets with squash. They merge that of a spec with tickets with rebase, which keeps one commit per ticket. If they want that to be one commit too, leave rebase off. `merge_with_tickets` in `settings.toml` then also says squash.

**One active ruleset on the default branch,** which nobody may bypass:

- Changes arrive by pull request, merged by squash or rebase.
- The `check` job passed, on a branch that is up to date with the default branch. Name GitHub Actions as the source that it has to come from, so that nothing else can report a `check`.
- No force push, and no deletion.

Add the `check` requirement only after a `check` job ran on a pull request. Before that, every pull request would wait for a check that never reports. The rules also block the pull requests that are open already. Tell the user which, and that each has to be brought up to date before it can be merged. Do not require that review threads are resolved: on a public repository, anyone's comment would then block a merge.

## Part 3: Merge, and read back

The user merges the pull request from part 1 when its `check` run is green. Then update the main folder, as the end of the skill's step 4 says.

If the ruleset was made, read it back from GitHub, as the user. Compare it with the list in part 2, line by line. It is active, and its bypass list is empty. The rules that GitHub lists for a branch leave out the bypass list, so they are not enough.

## Part 4: The lines for the settings file

The settings file needs these three.

- `push`: `git push origin COMMIT:refs/heads/BRANCH`. Put the name of the remote in place of `origin`, if it is another. `references/HAND-OVER.md` says what to put in for `COMMIT` and `BRANCH`.
- `agents_get`: `GH_TOKEN=none`. GitHub refuses that token, so `gh` fails and does not use the user's login. On a company's own GitHub server, the variable is `GH_ENTERPRISE_TOKEN`.
- `hear_of_merge`, where `URL` stands for the pull request's address:

      gh event listen --resource URL --event com.github.pull_request.review.submitted.v1,com.github.pull_request.comment.created.v1,com.github.pull_request.state.changed.v1

  This is a preview that GitHub switches on for one account at a time, and `gh` has it since 2.105. Try it as the user, with `--timeout 10s`, on the pull request from part 1, even if that one is merged already. If it prints that it is listening, write the line. If GitHub refuses it, or `gh` does not know it, write `none`. The user then says when they merged.

## What to report

The table for step 6 of the skill, filled in for this repository. Where a rule was left out, the row says "agents' instructions only":

| Promise | Held by |
| --- | --- |
| Only the user merges, after they approved the change | Agents' instructions only |
| The checks passed on an up-to-date branch | The checks ruleset, for the user too. The project's own files decide what the checks cover, and agents can change those files |
| Somebody sees a change that makes the checks require less | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec that the user approved | The state `ready-for-agent` in the workflow folder, which is no lock |
| Agents cannot act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

Be direct about this. An agent in a pane on the user's machine can reach the user's own `gh` login. A program that the agent runs can reach it too, such as a dependency's install script. `agents_get` stops accidents only. Only a container or a separate operating-system user stops an agent that ignores its instructions.

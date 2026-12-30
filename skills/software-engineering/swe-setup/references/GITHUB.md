# Setting up GitHub

Read this only when the project's remote in step 1 is on GitHub. This is step 4 of the skill. Do its parts in order, then continue with step 5. Use `gh` with the host, owner and repository from that remote. The user's signed-in account must have admin rights on that repository.

Specs, tickets and reviews never go to GitHub. Each finished spec goes there as one pull request. Agents push the branch and open the pull request with the user's own login. Their instructions say that only the user merges. The table at the end says what enforces each promise.

Use `gh` and GitHub's REST API. If a setting is unavailable on this host or plan, report it as not enforced.

## First, look

Tell the user:

- who owns the repository, and whether that is an organization
- whether it is public
- its default branch
- everyone who has admin rights on it
- the settings from part 2 that differ from the baseline
- any rulesets, classic branch protection, `CODEOWNERS` and CI
- any known automation that pushes to the default branch
- which accounts `gh` is signed in as.

Check which settings the repository's plan supports. For example, GitHub Free supports branch rulesets on public repositories, but not private repositories.

## Part 1: Files, in one pull request

If the project needs file changes, open one pull request as the user. It holds the CI and `AGENTS.md` changes and any files from step 2. Make a temporary worktree from the default branch as it is on GitHub. Leave the main folder as it is. Leave the pull request open until part 3. If no files need changes, skip the setup pull request.

**CI.** If the user wants to keep the current gate, leave its CI, required checks, and strict mode unchanged. Do the same for a non-software repository with a gate, such as a dotfiles repository that requires `lint`. If a project still uses two check commands, leave its CI and gate alone until the user approves one command. Skip the remaining CI instructions for these exceptions.

For a software project, prepare one GitHub Actions job that reports the unique check name `check`. Prepare the checkout as agreed in step 2. Run the same `check` command that agents use locally, with the same coverage. Give the job read access to the repository and no secrets.

- **The project has a `check` job:** reuse it if it runs the agreed command on every eligible pull request into the default branch. Propose only the changes needed to meet that condition.
- **The project has CI but no `check` job:** propose adding `check`. Keep the old jobs running while GitHub still requires them. If `check` depends on other jobs, use `if: always()` and fail `check` unless all those jobs succeeded.
- **The project has no CI:** propose a workflow with one job named `check`.

Use no path filter or job condition that can skip `check` on a pull request into the default branch. A skipped job can count as passing. A workflow skipped by a filter can leave the check pending.

**`AGENTS.md`.** Read `references/PROJECT-AGENTS.md` for the lines to add and how to fit them to this project.

## Part 2: The GitHub baseline

Use this baseline for software projects. Compare it with the current settings. Show the exact proposed changes and their effects on existing automation and open pull requests. Wait for the user's yes. Apply only the approved changes to this repository. Leave settings that match as they are.

GitHub applies rulesets and classic branch protection together. Report conflicts before you change anything. Keep existing protections unless the user explicitly approves a change to them. If a tool pushes directly to the default branch, wait for an approved migration or exception before you require pull requests.

**Merge settings:**

- Allow squash only (`allow_squash_merge: true`, `allow_merge_commit: false`, `allow_rebase_merge: false`). A pull request for a spec with tickets also becomes one commit.
- Use the pull request title and a blank body (`squash_merge_commit_title: PR_TITLE`, `squash_merge_commit_message: BLANK`).
- Enable auto-merge, deletion of merged branches, and the option to update a behind pull request branch (`allow_auto_merge`, `delete_branch_on_merge`, `allow_update_branch`). Enabling auto-merge does not authorize the agent to arm it or merge a pull request.

**Branch ruleset:** Use an active repository ruleset that targets the default branch (`~DEFAULT_BRANCH`). Keep the existing default branch name. Update the applicable ruleset instead of creating a duplicate. Set no bypass actors in the baseline ruleset.

- Require pull requests and allow squash merges only.
- Require linear history. Block force pushes and deletion of the default branch.
- Require resolved review threads. Dismiss stale approvals on new pushes.
- Set zero required approvals. Require no CODEOWNERS approval or approval of the last push.

**Actions and repository security:**

- Set the default `GITHUB_TOKEN` permissions to read-only (`default_workflow_permissions: read`). Turn off the option for Actions to create or approve pull requests (`can_approve_pull_request_reviews: false`). Report workflows that depend on the option before you turn it off.
- Keep secret scanning and push protection on. Enable them if they are off and the repository supports them.
- Enable Dependabot alerts where supported. Leave Dependabot security updates and the version-update configuration as they are.

**Repository features:** Propose turning off Wiki and Projects (`has_wiki: false`, `has_projects: false`). If the project uses either feature, show the effect before asking for approval.

**Required checks:** Skip this section for the exceptions in part 1. First verify that GitHub Actions reports `check` on a pull request to the default branch. Read the check run for its exact context and the GitHub Actions app ID. Until you have this evidence, do not propose a gate switch or add a required check. Keep any existing gate and report what is missing.

After you verify the run, propose `check` from that app as the single required CI check. Replace old requirements only if `check` covers their work and the user approves the switch. If coverage is missing, keep the old requirements and report the gap. Do not remove or rename an old job while GitHub still requires it.

Propose strict mode for `check` (`strict_required_status_checks_policy: true`). It requires the pull request branch to be up to date with the default branch before merge. Show which open pull requests are behind before you propose turning it on. Do not create an empty required-check rule to turn on strict mode.

**Project choices:** Keep other settings as they are. This includes visibility, Issues, Pages, Actions allowlists, pinning, fork approvals, and retention. Leave CodeQL, Code Quality, vulnerability reporting, deployments, and releases to the project.

## Part 3: Merge, and read back

If part 1 opened a pull request, the user merges it after the agreed check passes. If that pull request adds or changes `check`, apply the approved gate switch after the workflow reaches the default branch. Then update the main folder as step 4 of the skill says.

Read every changed setting from GitHub. Compare the result with the approved changes. For the ruleset, read its full definition and the rules in effect on the default branch. The definition gives the bypass list. The branch rules show what GitHub enforces. Ignore timestamps. Check that only the approved settings changed.

## Part 4: The lines for the settings file

Use the merge methods that GitHub allows and the user approved. For the squash-only baseline, set both `merge_with_tickets` and `merge_without_tickets` to `"Squash and merge"`.

- `push`: `git push origin COMMIT:refs/heads/BRANCH`. Put the name of the remote in place of `origin`, if it is another. `references/HAND-OVER.md` says what to put in for `COMMIT` and `BRANCH`.
- `agents_get`: `GH_TOKEN=none`. GitHub refuses that token, so `gh` fails and does not use the user's login. On a company's own GitHub server, the variable is `GH_ENTERPRISE_TOKEN`.
- `hear_of_merge`, where `URL` stands for the pull request's address:

      gh event listen --resource URL --event com.github.pull_request.review.submitted.v1,com.github.pull_request.comment.created.v1,com.github.pull_request.state.changed.v1

  This is a preview that GitHub switches on for one account at a time, and `gh` has it since 2.105. Try it as the user, with `--timeout 10s`, on the setup pull request or another pull request in this repository. If it prints that it is listening, write the line. If you cannot test it, or the test fails, write `none`. The user then says when they merged.

## What to report

Fill in this table for step 6. List the baseline settings that already matched, the changes you checked, and the settings you left alone. Give a reason for each gap. Do not report a rule as enforced if GitHub does not enforce it.

| Promise | Held by |
| --- | --- |
| Only the user merges, after they approved the change | Agents' instructions only |
| The agreed check passed | The required check in the ruleset, if active. Report separately whether strict mode requires the branch to be up to date. The project's files decide what the check covers |
| Somebody sees a change that makes the checks require less | The reviewer's `STOP:` line and the user's own review |
| A build starts only on a spec that the user approved | The state `ready-for-agent` in the workflow folder, which is no lock |
| Agents cannot act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

Be direct about this. An agent in a pane on the user's machine can reach the user's own `gh` login. A program that the agent runs can reach it too, such as a dependency's install script. `agents_get` stops accidents only. Only a container or a separate operating-system user stops an agent that ignores its instructions.

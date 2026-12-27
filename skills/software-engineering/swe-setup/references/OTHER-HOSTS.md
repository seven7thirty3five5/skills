# Setting up another git host

Read this when the project's git host isn't GitHub. It is step 4 of the skill. What has to be true at the end is the same, and each host has its own way there, which its documentation gives. Read that first, for the plan this project is on: what a free plan can hold differs from host to host. Nothing here has been applied to a real repository yet: when something turns out otherwise, tell the user so that this file gets corrected.

Do the parts of `references/GITHUB.md` in order, with these in place of what it says about GitHub:

1. **The agent account.** A second account of the user's, whose password and token are theirs to handle, with access to this repository alone and no more than it needs: push a branch, open a pull request and change it. If the host lets a role push branches and not merge into the default branch, that is the role. If it can hold neither that nor a required approval, the account gains little: say so, and leave it out if the user agrees.
2. **The files, in one pull request.** The CI workflow in the host's own form, with one job named `check` that can't be skipped. The host's file for code owners, if the plan reads it. The same lines in `AGENTS.md`.
3. **The merge rules.** On the default branch: changes arrive only by pull request, nobody pushes or force-pushes to it, `check` has passed, and either the user's approval is required, which a new commit takes away, or only the user can merge. A finished spec keeps one commit per ticket, and a single issue becomes one.
4. **Merge, and read back,** as there.
5. **The lines for the settings file.** Work out the same three with the host's tool, and try them once as there: one that runs a single command with the agent account's token and leaves the user's sign-in alone, one that pushes a named commit to a named branch at the repository's HTTPS address with that token and no other login, and the setting that makes the tool fail for every other agent. Put no token into any of them: they fetch it from where the user stored it. The line "Hear of a review or a merge" is `none`, unless the host's tool has a command that ends by itself when a pull request is reviewed or merged. If a line can't be made and tried, stop and tell the user what is missing. Working without the account means that agents push and open pull requests as the user, who may merge: that is theirs to choose, and never a quiet way out.

**GitLab.** The tool is `glab`, and a pull request is a merge request. On the free plan approvals are optional, and required ones and code owners' approval need a paid plan. A protected branch can limit who merges to a role on every plan, so give the user Maintainer and the agent account Developer, and let only Maintainers merge into the default branch. That holds more than GitHub's rule does: the agent account can't press merge at all.

**Any other host, such as Bitbucket.** Look first whether an official tool can open a pull request. If there is none, its web API does it, with the agent account's token.

## What to report

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The rule that part 3 set, or agents' instructions only |
| The checks passed | The host's rule, or the orchestrator, which runs the check command on the finished branch before it hands over |
| Only the user presses merge | The role that may merge, or agents' instructions only |
| A build starts only on a spec or issue the user approved | The state `ready-for-agent` in the record, which is no lock |
| Agents can't act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

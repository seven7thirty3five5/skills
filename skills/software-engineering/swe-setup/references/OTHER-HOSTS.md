# Setting up another git host

Read this when the project's git host is not GitHub. It is step 4 of the skill. The result must be the same as on GitHub, but each host has its own way to get there. The host's documentation gives that way. Read it first, for the plan that this project is on, because what a free plan can enforce differs from host to host.

Nobody applied anything in this file to a real repository yet. If something turns out to be different, tell the user, so that somebody can fix this file.

Do the parts of `references/GITHUB.md` in order. Use these in place of what it says about GitHub:

1. **The agent account.** This is a second account of the user's. Only the user handles its password and token. It has access to this repository alone, and no more than it needs: push a branch, open a pull request, and change that pull request.
   - If the host has a role that can push branches and cannot merge into the default branch, use that role.
   - If the host can enforce neither that nor a required approval, the account gains little. Say so, and leave it out if the user agrees.
2. **The files, in one pull request:**
   - the CI workflow in the host's own form, with one job named `check` that cannot be skipped
   - the host's file for code owners, if the plan reads it
   - the same lines in `AGENTS.md`.
3. **The merge rules.** On the default branch, all of this is true:
   - Changes arrive only by pull request. Nobody pushes or force-pushes to the branch.
   - `check` passed.
   - Either the user's approval is required, and a new commit removes that approval, or only the user can merge.
   - A finished spec keeps one commit per ticket, and a single issue becomes one commit.
4. **Merge, and read back,** as in that file.
5. **The lines for the settings file.** Work out the same three lines with the host's tool, and try them once, as in that file:
   - One line runs a single command with the agent account's token, and does not change the user's sign-in.
   - One line pushes a named commit to a named branch at the repository's HTTPS address, with that token and no other login.
   - One setting makes the tool fail for every other agent.

   Put no token into any of these lines. They read it from where the user stored it.

   The line "Hear of a review or a merge" needs a command that ends by itself when somebody reviews or merges a pull request. If the host's tool has no such command, write `none`.

   If you cannot make and try a line, stop, and tell the user what is missing. To work without the account means that agents push and open pull requests as the user, who may merge. Only the user can choose that. Never do it without telling them.

**GitLab.** The tool is `glab`, and a pull request is called a merge request. On the free plan, approvals are optional. Required approvals and code owners' approval need a paid plan. On every plan, a protected branch can limit who merges to a role. So give the user Maintainer and the agent account Developer, and let only Maintainers merge into the default branch. That enforces more than GitHub's rule does, because the agent account cannot merge at all.

**Any other host, such as Bitbucket.** First look whether an official tool can open a pull request. If there is none, use the host's web API with the agent account's token.

## What to report

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user approved the change | The rule that part 3 set, or agents' instructions only |
| The checks passed | The host's rule. Or the main agent, which runs the check command on the finished branch before it hands the branch over |
| Only the user presses merge | The role that may merge, or agents' instructions only |
| A build starts only on a spec or issue that the user approved | The state `ready-for-agent` in the workflow folder, which is no lock |
| Agents cannot act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

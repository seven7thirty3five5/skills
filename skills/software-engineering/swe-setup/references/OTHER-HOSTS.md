# Setting up another git host

Read this when the project's git host is not GitHub. It is step 4 of the skill. The result must be the same as on GitHub, but each host has its own way to get there. The host's documentation gives that way. Read it first, for the plan that this project is on, because what a free plan can enforce differs from host to host.

Nobody applied anything in this file to a real repository yet. If something turns out to be different, tell the user, so that somebody can fix this file.

Do the parts of `references/GITHUB.md` in order. Use these in place of what it says about GitHub:

1. **The files, in one pull request:**
   - the CI workflow in the host's own form, with one job named `check` that cannot be skipped
   - the same lines in `AGENTS.md`.
2. **The merge rules,** as far as the plan has them. On the default branch, all of this is true:
   - Changes arrive only by pull request. Nobody pushes or force-pushes to the branch.
   - `check` passed.
   - A finished spec with tickets keeps one commit per ticket, and a spec without tickets becomes one commit.
3. **Merge, and read back,** as in that file.
4. **The lines for the settings file.**
   - `push` is the same as on GitHub.
   - `agents_get` is one setting that makes the host's tool fail for every other agent. Try it once.

   `hear_of_merge` needs a command that ends by itself when somebody reviews or merges a pull request. If the host's tool has no such command, write `none`.

**GitLab.** The tool is `glab`, and a pull request is called a merge request.

**Any other host, such as Bitbucket.** First look whether an official tool can open a pull request. If there is none, use the host's web API.

Only if the user asks for a second account for the agents, read `references/AGENT-ACCOUNT.md`.

## What to report

| Promise | Held by |
| --- | --- |
| Only the user merges, after they approved the change | Agents' instructions only |
| The checks passed | The host's rule. Or the main agent, which runs the check command on the finished branch before it hands the branch over |
| A build starts only on a spec that the user approved | The state `ready-for-agent` in the workflow folder, which is no lock |
| Agents cannot act as the user | Nothing, while agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only |

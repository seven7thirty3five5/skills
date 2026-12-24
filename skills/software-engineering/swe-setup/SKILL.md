---
name: swe-setup
description: "Produces a project set up for the software-engineering workflow, with its specs and tickets kept on GitHub or in local files, and a report of what is enforced there and what is not. Use for /swe-setup."
compatibility: "Requires git. Keeping specs and tickets on GitHub also requires the gh CLI signed in with admin rights on the repository."
disable-model-invocation: true
---

# Prepare a repository

A run produces what every other command of this workflow reads:

- the tracker notes, `docs/agents/issue-tracker.md`, which say where specs, tickets, pull requests and reviews are kept in this project, whose writing counts, and what each state means. `AGENTS.md` points to them, and both are committed, because every worktree that an agent works in has to hold them;
- the settings file, `.scratch/workflow.md` in the project's main folder, which holds what belongs to this machine: the one command that checks a change, and which agent does which job. It stays out of git.

With specs and tickets on GitHub, a run also sets up an account for the agents and a rule that only the user merges. It ends with a report of what holds each promise. Run it as the user.

The text that came with the invocation names a step to redo, gives the user's answers ahead of time, or is empty. With no step named, go through every step: one whose "Done when" already holds is reported and skipped, so running this again is safe. An answer given ahead of time counts as the user's answer to that step's question.

**Prerequisites.** Check these first, and stop and say which is missing:

- You are in the main folder of a git repository, not in a worktree of it.
- To keep specs and tickets on GitHub: the repository's remote is on GitHub, and `gh` is signed in as the user with admin rights on it.

**Done.** The tracker notes and the block in `AGENTS.md` are in the default branch, `.scratch/workflow.md` is written, and the user has the report from step 7. With specs and tickets on GitHub, the pull request from step 5 is merged too.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met
- [ ] 1. Look: the user has the report of what is there
- [ ] 2. Where specs and tickets are kept: chosen by the user
- [ ] 3. Check command: one command agreed, and it passes in a fresh worktree
- [ ] 4. Agents: the list agreed, and every program in it is installed
- [ ] 5. GitHub setup: done and read back, or skipped because everything is local
- [ ] 6. Tracker notes and settings file: the notes and the block in `AGENTS.md` are committed, and the settings file is written and kept out of git
- [ ] 7. Report: the user has the table, and the list of what to do before the first build

## Rules

1. **Show each change before you make it, and wait for a yes.** Settings outlast this session.
2. **Read back what you changed.** A step is finished when the change shows, not when the command returned.
3. **Nothing of the workflow is committed here without the user's say.** The settings file and every local spec live under `.scratch/`, which git is told to ignore. The tracker notes and the block in `AGENTS.md` are committed on the user's yes. With specs and tickets on GitHub, they go with a CI workflow and `CODEOWNERS` into step 5's one pull request, which the user merges.

## Step 1: Look

Report before proposing anything: the default branch, whether there is a remote and whether it is on GitHub, an existing `.scratch/workflow.md` and what it says, the commands the project already has for formatting, lint, types and tests, whether `AGENTS.md` exists, whether `docs/agents/issue-tracker.md` or an `## Agent skills` block in `AGENTS.md` or `CLAUDE.md` is already there, and whether a tool that keeps every agent's sessions in one place is set up on this machine. The template's notes name one and how to tell.

Done when: the user has that report.

## Step 2: Where specs and tickets are kept

Ask, and recommend one:

- **GitHub.** A spec is an issue and its tickets are sub-issues. Each ticket's work is a pull request. The user reviews and merges on GitHub, where a rule can require their approval. Recommend it when the repository is on GitHub and the work should be seen there.
- **Local.** A spec and its tickets are files under `.scratch/` in the project. Nothing touches GitHub: no issue, no pull request, no push. Agents still work on branches in worktrees, reviews are kept in pull request files under `.scratch/`, and the user merges the finished branch themselves. Recommend it for trying the workflow, for a repository with no GitHub remote, and when planning tickets shouldn't fill a public repository.

Done when: the user has chosen one.

## Step 3: One check command

Agree the one command that runs everything a change must pass: formatting, lint, types, tests. Agents and people all run it, so that "it passes" means one thing. If the project has several commands, wrap them in one. If it has none, propose the smallest honest one.

Agents run it in worktrees: fresh checkouts that hold only what is committed. So the command can't lean on anything untracked in the main folder, such as installed dependencies or a virtual environment. Either it installs what it needs, or it names what it uses by a full path that every worktree can reach.

It has to pass on the default branch as it is, because a builder can't make a branch pass that failed before it started. If it fails there, settle that with the user before going on: fix the cause, or narrow the command and write down what it leaves out. Files it needs that aren't committed yet are the user's to commit: say which, and wait.

Done when: one command is agreed, and it passed in a throwaway worktree of the default branch's last commit, which you then removed. If running it leaves files that `git status` shows, such as a cache folder, say so: the project should ignore them before a build starts.

## Step 4: The agents

Show the user the list in step 6's template: which agent does which job, and the command that starts each. Its last column says whether the orchestrator may answer five questions on that agent's screen by pressing Enter: whether to trust the worktree it was just started in, whether it may read a file inside that worktree, whether it may run the command that reports back, whether it may run the project's own checks or tests, and whether to switch to another model, which it declines. Every other question waits for the user. They keep the list or change it. Then check that the program each start command names is installed, with `command -v`, and say which are missing.

The list has to give the reviewer and the final checker a different vendor than the builder. A build checks this and starts nothing when it can't hold, because an agent that reviews its own vendor's work misses the same things. Give the reviewer a model at least as strong as the builder's.

Some agents ask once per repository whether to trust it, as the template's notes say. A build's orchestrator may not answer that: it may trust only the one worktree it starts an agent in. So the first build would stop there and wait. Offer to open each such agent once now, in a tab in the project's main folder, for the user to answer there, and close the tab after. If this session can't open a tab, tell them to start each one there themselves.

Done when: the user has agreed the list, every program in it is installed, and each agent that asks once per repository has been answered by the user, or they said to leave it.

## Step 5: GitHub setup

With local specs and tickets, skip this step and say so.

With specs and tickets on GitHub, read `references/GITHUB.md` now and do its steps: the agent account, the files in one pull request, the merge rule, and the user's merge of that pull request.

Done when: every step in that file is done and read back from GitHub or skipped for a reason that file gives, or everything is local.

## Step 6: The tracker notes and the settings file

**The tracker notes and the block.** With specs and tickets on GitHub, step 5's pull request carried what this list says: check that it is in the default branch, and go on to the settings file. With local files, write it now:

1. `docs/agents/issue-tracker.md`, from `assets/ISSUE-TRACKER-LOCAL.md` or `assets/ISSUE-TRACKER-GITHUB.md`, whichever matches step 2. In the GitHub one, fill in `@MAINTAINER` and `@AGENT` with the two logins, and write in any label that step 5 agreed in place of another: for a state in its "States" table, and for `spec` wherever the notes name that label. Leave every other word in capitals as it is: whoever acts on that line fills it in then.
2. This block in `AGENTS.md`, with its line in capitals filled in. Create the file if the project has none. If it has a block with the same heading, replace that one instead of adding a second, and keep anything in it about other subjects.

       ## Agent skills

       ### Issue tracker

       ONE LINE SAYING WHERE SPECS, TICKETS AND PULL REQUESTS ARE KEPT. See `docs/agents/issue-tracker.md`.

If a file at that path was written by something else, show it to the user and replace it only on their yes.

With local files, show the user both, and on their yes commit them, and nothing else, to the default branch in one commit titled `docs: say how this project tracks its work`.

**The settings file.** Tell git to ignore `.scratch/` without changing any file in the repository: add the line `.scratch/` to the repository's own exclude file, `info/exclude` in its common git folder, which every worktree shares, unless the line is there already. `.gitignore` is a committed file, so it is not the place. Then write `.scratch/workflow.md` from this template, filled in. This template is the one place in the workflow that names an agent, its command or its model.

```markdown
# Workflow settings

Written by /swe-setup on YYYY-MM-DD. Edit it by hand: every command of the workflow reads it when it starts.

- Default branch: main
- Check command: `COMMAND`
- Agent account: none
- Session history: none

## Agents

| Job | Agent | Vendor | Start command | Orchestrator may answer its questions |
| --- | --- | --- | --- | --- |
| Main agent and orchestrator | Pi | OpenAI, for its model | `pi --model openai-codex/gpt-6.2-sol --thinking high` | |
| Builder | Claude Code | Anthropic | `claude --model claude-opus-5-6 --effort high --permission-mode auto --settings '{"promptSuggestionEnabled":false}'` | no |
| Reviewer | Antigravity | Google | `agy --settings "{\"trustedWorkspaces\":[\"$PWD\"],\"permissions\":{\"allow\":[\"read_file($PWD)\"]}}" --model gemini-4-neon-high --mode auto -i` | yes |
| Final checker | Codex | OpenAI | `codex --no-daemon -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |
| Stand-in | Codex | OpenAI | `codex --no-daemon -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |

- A start command takes the agent's first prompt as its last argument and stays open as a live session. Leave out any flag that prints one answer and exits.
- A start command is run by `sh` in the agent's worktree, so `$PWD` in it is that worktree.
- Antigravity gets no report command, because it asks before it runs one. A build sees its turn end instead.
- Codex runs with `--no-daemon`, so that the commands it runs stay inside its own tab.
- A command of this workflow is typed to the main agent as `/skill:NAME TEXT`. The skills write `/NAME TEXT`: give the user the form on this line.
- The stand-in takes a job when that job's agent is out of usage or can't start. When the stand-in is the one that is out, another agent from this table takes it, the main agent aside, as long as no vendor checks its own work.
- A helper that an exploration starts, which is a researcher, a debugger or a prototyper, is the builder's agent. To give one of the three to another agent, add a row for it to the table.
- Session history is a command that lists and shows every agent's sessions in one place, or `none`. The retro takes each agent's time and tokens from it. atuin is one: when `atuin threads list --limit 1` answers with a session, the line reads `atuin threads`.
- The last column goes with the agent, not with the job: move it along when another agent takes a job.

## What each agent asks when it starts

- Claude Code: whether to trust the repository, once. Its worktrees are covered. Its `--settings` hold for that one session and turn off the next prompt it suggests in its empty input box, which an orchestrator reading the screen took for a line somebody had typed.
- Codex: whether to trust the folder, once for the repository, and its worktrees are covered. It asks to review hooks on every start until the user saves an answer. It takes its approval and sandbox settings from its own `config.toml`.
- Antigravity: nothing, with the start command above. Its `--settings` hold for that one session and are never saved: they trust the worktree it is started in and let it read files there. Without them it asks whether to trust every new folder, a worktree included, and then whether it may read the worktree's `.git` file. It also asks before it runs a command that types into another tab, which is why it gets no report command.
- Pi: nothing, unless the repository has its own `.pi` folder.
```

The session history line names the tool that step 1 found, or `none`. With specs and tickets on GitHub, the agent account line reads `LOGIN, commits as NAME <EMAIL>`, with the values from step 5. Under it goes a line `- Maintainer: LOGIN`, with the user's own login.

Done when: the tracker notes and the block are in the default branch's last commit, the settings file is written, its text is in your reply to the user, and `git status` doesn't show `.scratch/`.

## Step 7: Report

End with a table of what holds each promise, filled in for this repository. With specs and tickets on GitHub, use the table in `references/GITHUB.md`. With everything local, use this one:

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user merged it | Agents' instructions only. They never commit to, merge into or push the default branch, but nothing on this machine stops one that ignores them |
| The checks passed | The orchestrator, which runs the check command on the spec's branch after every ticket and before handing over. Nothing forces it |
| A build starts only on a spec or issue the user approved | The state `ready-for-agent`, which is a record and not a lock |
| Agents can't act as the user | Nothing. Agents run on the user's machine as the user |

Be direct about what "only instructions" means: local tracking is for trying the workflow and for work the user will read before merging. A rule that a machine enforces needs GitHub.

Then list what the user has to do before the first build, so that it doesn't stop a minute after it starts:

- Commit what is uncommitted and belongs in the project. A build starts from the default branch's last commit.
- Answer, once, each question that an agent asks for the whole repository and saves, which the orchestrator never answers, unless they answered it in step 4. From "What each agent asks when it starts", name each agent that is still to be answered and tell the user to start it once in this folder and answer it there.

Done when: the user has the table and that list.

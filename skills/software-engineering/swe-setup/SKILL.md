---
name: swe-setup
description: "Produces a project set up for the software-engineering workflow: a .workflow folder that git ignores, which holds its settings, specs and tickets, and a report of what is enforced there and what is not. Use for /swe-setup."
compatibility: "Requires git. Handing finished work over as a pull request on GitHub also requires the gh CLI signed in with admin rights on the repository."
disable-model-invocation: true
---

# Prepare a repository

A run produces the folder that every other command of this workflow reads, `.workflow/` in the project's main folder. Git ignores it in the project, and it is a small git repository of its own. It holds:

- `settings.md`, the settings file: the one command that checks a change, and which agent does which job;
- `tracker.md`, the tracker notes: where each spec, ticket, review and note is kept, what each state means, and how finished work is handed over;
- `for-agents.md`, the part of that which an agent in a worktree reads.

Where finished work is handed over as a pull request on GitHub, a run also sets up an account for the agents and a rule that only the user merges. It ends with a report of what holds each promise. Run it as the user.

The text that came with the invocation names a step to redo, gives the user's answers ahead of time, or is empty. With no step named, go through every step: one whose "Done when" already holds is reported and skipped, so running this again is safe. It also brings `tracker.md` and `for-agents.md` up to date with this skill's templates. An answer given ahead of time counts as the user's answer to that step's question.

**Prerequisites.** Check these first, and stop and say which is missing:

- You are in the main folder of a git repository, not in a worktree of it, and it has at least one commit: a worktree can't be made without one. In a new repository, offer to make a first commit with a README, on the user's yes.
- To hand over on GitHub: the repository's remote is on GitHub, and `gh` is signed in as the user with admin rights on it.

**Done.** `.workflow/` holds the three files and is committed in its own repository, `git status` in the project doesn't show it, and the user has the report from step 7. With a hand-over on GitHub, the pull request from step 5 is merged too.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met
- [ ] 1. Look: the user has the report of what is there
- [ ] 2. Hand-over: the user chose GitHub or their own terminal
- [ ] 3. Check command: agreed, with what prepares a worktree, and it passes in a fresh one
- [ ] 4. Agents: the list agreed, and every program in it is installed
- [ ] 5. GitHub setup: done and read back, or skipped because nothing goes there
- [ ] 6. The folder: its three files are written and committed in its own repository
- [ ] 7. Report: the user has the table, and the list of what to do before the first build

## Rules

1. **Show each change before you make it, and wait for a yes.** Settings outlast this session.
2. **Read back what you changed.** A step is finished when the change shows, not when the command returned.
3. **Nothing of the workflow goes into the project.** All of it lives in `.workflow/`, which git is told to ignore. What a hand-over on GitHub needs, a CI workflow, `CODEOWNERS` and a block in `AGENTS.md`, goes in by step 5's one pull request, which the user merges.

## Step 1: Look

Report before proposing anything: the default branch, whether there is a remote and whether it is on GitHub, an existing `.workflow/` and what is in it, the commands the project already has for formatting, lint, types and tests, whether `AGENTS.md` exists, and whether a tool that keeps every agent's sessions in one place is set up on this machine. The template's notes name one and how to tell. If there is a `.workflow/` that this skill didn't write, stop and ask: another tool may use that name.

Done when: the user has that report.

## Step 2: Where finished work goes

Specs, tickets and reviews are files in `.workflow/`, whatever is chosen here. Ask how the user wants to get a finished branch, and recommend one. Work can start from an issue on GitHub either way.

- **As a pull request on GitHub.** The branch goes to GitHub once it is built, reviewed and checked, and the user reviews and merges it there, where a rule can require their approval. Recommend it when the repository is on GitHub.
- **In their own terminal.** Nothing is written to GitHub: no pull request and no push. The user gets the commands that show the branch and merge it. Recommend it for a repository with no GitHub remote, and for trying the workflow.

Done when: the user has chosen one.

## Step 3: One check command

Agree the one command that runs everything a change must pass: formatting, lint, types, tests. Agents and people all run it, so that "it passes" means one thing. If the project has several commands, wrap them in one. If it has none, propose the smallest honest one. In a project with no code yet, that may only check that the files are there: say so, and write `(provisional: the first ticket brings the real checks)` after it in the settings file. If the command is more than one the project already has, make it a script that is committed, such as `scripts/check`, so that agents, people and CI all call the same thing and a ticket can extend it.

Agents run it in worktrees: fresh checkouts that hold only what is committed, without installed dependencies, a virtual environment or an `.env` file. An agent may also have no network there and no way to read outside its worktree. So agree two more things:

- **What prepares a new worktree:** one command, which the orchestrator runs in each one before anything else and again when its commit changes, such as an install, or a copy of a file with test values. The check command then needs nothing from outside the worktree. Never put real secrets in what it copies. `none` if a fresh checkout is enough.
- **What worktrees would share:** a database, a port, a service with one account. Give each worktree its own where the project allows it, such as a name taken from the folder. What is left is written down, and builds then let one agent work at a time.

With a hand-over on GitHub, neither command may name a path of this machine: CI runs them too.

It has to pass on the default branch as it is, because a builder can't make a branch pass that failed before it started. If it fails there, settle that with the user before going on: fix the cause, or narrow the command and write down what it leaves out. Files it needs that aren't committed yet are the user's to commit: say which, and wait.

Done when: the check command, what prepares a worktree and what worktrees share are agreed, and in a throwaway worktree of the default branch's last commit, which you then removed, the one ran and the other passed. Do item 1 of step 6 now, and put a `.workflow/` folder with an untidy Markdown file into that worktree first, because every agent's worktree will hold such files, and some formatters and linters don't know that git ignores them. If the check trips over it, the project's own settings for that tool have to leave the folder out: propose that change. If running it leaves files that `git status` shows, such as a cache folder, say so: the project should ignore them before a build starts.

## Step 4: The agents

Show the user the list in step 6's template: which agent does which job, and the command that starts each. Its last column says whether the orchestrator may answer four questions on that agent's screen by pressing Enter: whether to trust the worktree it was just started in, whether it may read a file inside that worktree, whether it may run the project's own checks or tests, and whether to switch to another model, which it declines. Every other question waits for the user. They keep the list or change it. Then check that the program each start command names is installed, with `command -v`, and say which are missing.

The list has to give the reviewer and the final checker a different vendor than the builder. A build checks this and starts nothing when it can't hold, because an agent that reviews its own vendor's work misses the same things. Give the reviewer a model at least as strong as the builder's.

Some agents ask once per repository whether to trust it, as the template's notes say. A build's orchestrator may not answer that: it may trust only the one worktree it starts an agent in. So the first build would stop there and wait. Offer to open each such agent once now, in a tab in the project's main folder, for the user to answer there, and close the tab after. If this session can't open a tab, tell them to start each one there themselves.

Done when: the user has agreed the list, every program in it is installed, and each agent that asks once per repository has been answered by the user, or they said to leave it.

## Step 5: GitHub setup

If finished work goes to the user's own terminal, skip this step and say so.

Otherwise read `references/GITHUB.md` now and do its parts: the agent account, the files in one pull request, the merge rules, the user's merge of that pull request, and a trial of the agent account.

Done when: every part in that file is done and read back from GitHub or skipped for a reason that file gives, or nothing goes to GitHub.

## Step 6: The folder

1. Tell git to ignore `.workflow/` without changing any file in the repository: add the line `.workflow/` to the repository's own exclude file, `info/exclude` in its common git folder, which every worktree shares, unless the line is there already. `.gitignore` is a committed file, so it is not the place.
2. Make `.workflow/` in the project's main folder, and a git repository in it. Its history is what brings back a file that was overwritten, and `git clean -fdx` in the project spares a folder that is a repository. Turn commit signing off in that repository, because a question for a passphrase would stop a build, and give it the project's `user.name` and `user.email`.
3. Write `tracker.md`: the text of `assets/TRACKER.md`, then that of `assets/HAND-OVER-GITHUB.md` or `assets/HAND-OVER-LOCAL.md`, as step 2 was answered. Write `for-agents.md` from `assets/FOR-AGENTS.md`. Leave every word in capitals as it is: whoever acts on that line fills it in then.
4. Write `settings.md` from the template below, filled in. An existing one keeps what the user changed in it: show them what would be different. This template is the one place in the workflow that names an agent, its command or its model.
5. Commit the three in `.workflow/`'s own repository.

```markdown
# Workflow settings

Written by /swe-setup on YYYY-MM-DD. Edit it by hand: every command of the workflow reads it when it starts.

- Default branch: main
- Check command: `COMMAND`
- Prepare a new worktree: none
- Shared by all worktrees: nothing
- Finished work goes to: the user's terminal
- Agent account: none
- Session history: none
- Backup of this folder: none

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
- Codex runs with `--no-daemon`, so that the commands it runs stay inside its own tab.
- A command of this workflow is typed to the main agent as `/skill:NAME TEXT`. The skills write `/NAME TEXT`: give the user the form on this line.
- The stand-in takes a job when that job's agent is out of usage or can't start. When the stand-in is the one that is out, another agent from this table takes it, the main agent aside, as long as no vendor checks its own work.
- A helper that an exploration starts, which is a researcher, a debugger or a prototyper, is the builder's agent. To give one of the three to another agent, add a row for it to the table.
- Session history is a command that lists and shows every agent's sessions in one place, or `none`. The retro takes each agent's time and tokens from it. atuin is one: when `atuin threads list --limit 1` answers with a session, the line reads `atuin threads`.
- The last column goes with the agent, not with the job: move it along when another agent takes a job.

## What each agent asks when it starts

- Claude Code: whether to trust the repository, once. Its worktrees are covered. Its `--settings` hold for that one session and turn off the next prompt it suggests in its empty input box, which an orchestrator reading the screen took for a line somebody had typed.
- Codex: whether to trust the folder, once for the repository, and its worktrees are covered. It asks to review hooks on every start until the user saves an answer. It takes its approval and sandbox settings from its own `config.toml`.
- Antigravity: nothing, with the start command above. Its `--settings` hold for that one session and are never saved: they trust the worktree it is started in and let it read files there. Without them it asks whether to trust every new folder, a worktree included, and then whether it may read the worktree's `.git` file. Its commands run in a sandbox with no network and no access outside the worktree, so it can't use `gh`, and a check command that reaches outside makes it ask.
- Pi: nothing, unless the repository has its own `.pi` folder.
```

The session history line names the tool that step 1 found, or `none`. With a hand-over on GitHub, the line for finished work reads `- Finished work goes to: a pull request on GitHub, OWNER/REPO`, and the agent account line reads `LOGIN, commits as NAME <EMAIL>`, with the values from step 5. Under it go a line `- Maintainer: LOGIN`, with the user's own login, and a line `- Agent account's token expires: DATE`, or `never`.

Done when: the three files are in the last commit of `.workflow/`'s repository, the text of `settings.md` is in your reply to the user, `git status` in the project doesn't show `.workflow/`, and with a hand-over on GitHub step 5's pull request is merged.

## Step 7: Report

End with a table of what holds each promise, filled in for this repository. With a hand-over on GitHub, use the table in `references/GITHUB.md`. Otherwise use this one:

| Promise | Held by |
| --- | --- |
| Nothing reaches the default branch unless the user merged it | Agents' instructions only. They never commit to, merge into or push the default branch, but nothing on this machine stops one that ignores them |
| The checks passed | The orchestrator, which runs the check command on the spec's branch after every ticket and before handing over. Nothing forces it |
| A build starts only on a spec or issue the user approved | The state `ready-for-agent`, which is a record and not a lock |
| Agents can't act as the user | Nothing. Agents run on the user's machine as the user |
| Agents leave live data and services alone | Agents' instructions only. Whatever this machine is logged in to, they can reach |

Be direct about what "only instructions" means: the user has to read the work before they merge it. A rule that a machine enforces needs GitHub.

Say too that the specs, tickets and notes are on this machine alone. A private repository of theirs can be its backup. If they name one, see that it is private, add it as a remote of `.workflow/` and name it on the backup line of `settings.md`: every command then pushes there. It must stay private, because the notes hold what a public page shouldn't.

Then list what the user has to do before the first build, so that it doesn't stop a minute after it starts:

- Commit what is uncommitted and belongs in the project. A build starts from the default branch's last commit.
- Answer, once, each question that an agent asks for the whole repository and saves, which the orchestrator never answers, unless they answered it in step 4. From "What each agent asks when it starts", name each agent that is still to be answered and tell the user to start it once in this folder and answer it there.

Done when: the user has the table and that list.

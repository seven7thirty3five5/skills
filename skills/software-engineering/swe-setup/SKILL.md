---
name: swe-setup
description: "Produces a project set up for the software-engineering workflow: a .workflow folder that git ignores, which holds its settings, specs and tickets, the merge rules on its git host, and a report of what is enforced there and what is not. Use for /swe-setup."
compatibility: "Requires git and python3, a remote on a git host such as GitHub or GitLab, and the host's command line tool signed in with admin rights on the repository. Going on to the next command also needs the handoff skill."
disable-model-invocation: true
---

# Prepare a repository

A run produces the folder that every other command of this workflow reads, `.workflow/` in the project's main folder. Git ignores it in the project, and it is a small git repository of its own. It holds:

- `settings.md`, the settings file: the one command that checks a change, which agent does which job, and the git host;
- `tracker.md`, the tracker notes: where each spec, ticket, review and note is kept, what each state means, and how finished work is handed over;
- `for-agents.md`, the part of that which an agent in a worktree reads;
- `record.py` and `templates/`, which make each piece of work with its own number and the same files, and find what doesn't belong.

Finished work reaches the user as one pull request on the project's git host. So a run also sets up an account for the agents there, and rules under which only the user merges, as far as the host can hold them. It ends with a report of what holds each promise. Run it as the user.

The text that came with the invocation names a step to redo, gives the user's answers ahead of time, or is empty. With no step named, go through every step: one whose "Done when" already holds is reported and skipped, so running this again is safe. It also brings every file in `.workflow/` that comes from `assets/workflow/` up to date. An answer given ahead of time counts as the user's answer to that step's question. Below the words `Next, once the setup is done:` stands the command that the user was on the way to, with its text. Keep it word for word for step 6, and do nothing of it here. What stands below a line `To keep as a draft:` is no part of that command: step 6 writes it down.

**Prerequisites.** Check these first, and stop and say which is missing:

- You are in the main folder of a git repository, not in a worktree of it, and it has at least one commit: a worktree can't be made without one. In a new repository, offer to make a first commit with a README, on the user's yes.
- The repository's remote is on a git host, and the host's command line tool, such as `gh` or `glab`, is installed and signed in as the user with admin rights on it. Without a remote, give the user the whole command that makes the repository on their host, private unless they want it public, and pushes to it, and go on when they say that it is there.

**Done.** `.workflow/` holds these files and is committed in its own repository, `python3 .workflow/record.py check` finds nothing wrong, `git status` in the project doesn't show the folder, the pull request from step 4 is merged, the user has the report from step 6, and the next command is started or in their hands.

**Progress.** Keep this list in your replies, and tick an item only when it holds:

- [ ] Prerequisites met
- [ ] 1. Look: the user has the report of what is there
- [ ] 2. Check command: agreed, with what prepares a worktree, and it passes in a fresh one
- [ ] 3. Agents: the list agreed, and every program in it is installed
- [ ] 4. Git host: the account, the files and the rules are done and read back, and the pull request is merged
- [ ] 5. The folder: its files are written and committed in its own repository
- [ ] 6. Report: the user has the table and the list of what to do before the first build, and has said yes or no to the next command

## Rules

1. **Show each change before you make it, and wait for a yes.** Settings outlast this session. When the user asked for the update itself, a file from `assets/workflow/` that nobody has edited, by the history and `git status` of `.workflow/`, needs no second yes: replace it, and say what changed in it.
2. **Read back what you changed.** A step is finished when the change shows, not when the command returned.
3. **Nothing of the workflow goes into the project.** All of it lives in `.workflow/`, which git is told to ignore. The project gets only what serves everyone who works on it: a CI workflow, the file that names who approves changes, and a few lines in `AGENTS.md` that name nothing of this workflow, because others may work here another way. They go in by step 4's one pull request, which the user merges.

## Step 1: Look

Report before proposing anything: the default branch, the remote and its git host, an existing `.workflow/` and what is in it, the commands the project already has for formatting, lint, types and tests, whether `AGENTS.md`, `GLOSSARY.md` and `docs/adr/` exist, and whether a tool that keeps every agent's sessions in one place is set up on this machine. The template's notes name one and how to tell. If there is a `.workflow/` that this skill didn't write, stop and ask: another tool may use that name.

Done when: the user has that report.

## Step 2: One check command

Agree the one command that runs everything a change must pass: formatting, lint, types, tests. Agents and people all run it, so that "it passes" means one thing. If the project has several commands, wrap them in one. If it has none, propose the smallest honest one. In a project with no code yet, that may only check that the files are there: say so, and write `(provisional: the first ticket brings the real checks)` after it in the settings file. If the command is more than one the project already has, make it a script that is committed, such as `scripts/check`, so that agents, people and CI all call the same thing and a ticket can extend it.

Agents run it in worktrees: fresh checkouts that hold only what is committed, without installed dependencies, a virtual environment or an `.env` file. An agent may also have no network there and no way to read outside its worktree. So agree two more things:

- **What prepares a new worktree:** one command, which the orchestrator runs in each one before anything else and again when its commit changes, such as an install, or a copy of a file with test values. The check command then needs nothing from outside the worktree. Never put real secrets in what it copies. `none` if a fresh checkout is enough.
- **What worktrees would share:** a database, a port, a service with one account. Give each worktree its own where the project allows it, such as a name taken from the folder. What is left is written down, and builds then let one agent work at a time.

Neither command may name a path of this machine: CI runs them too.

It has to pass on the default branch as it is, because a builder can't make a branch pass that failed before it started. If it fails there, settle that with the user before going on: fix the cause, or narrow the command and write down what it leaves out. Files it needs that aren't committed yet are the user's to commit: say which, and wait.

Done when: the check command, what prepares a worktree and what worktrees share are agreed, and in a throwaway worktree of the default branch's last commit, which you then removed, the one ran and the other passed. Do item 1 of step 5 now, and put a `.workflow/` folder with an untidy Markdown file into that worktree first, because every agent's worktree will hold such files, and some formatters and linters don't know that git ignores them. If the check trips over it, the project's own settings for that tool have to leave the folder out: propose that change. If running it leaves files that `git status` shows, such as a cache folder, say so: the project should ignore them before a build starts.

## Step 3: The agents

Show the user the list in step 5's template: which agent does which job, and the command that starts each. Its last column says whether the orchestrator may answer four questions on that agent's screen by pressing Enter: whether to trust the worktree it was just started in, whether it may read a file inside that worktree, whether it may run the project's own checks or tests, and whether to switch to another model, which it declines. Every other question waits for the user. They keep the list or change it. Then check that the program each start command names is installed, with `command -v`, and say which are missing.

The list has to give the reviewer and the final checker a different vendor than the builder. A build checks this and starts nothing when it can't hold, because an agent that reviews its own vendor's work misses the same things. Give the reviewer a model at least as strong as the builder's. With only two vendors, the reviewer is the final checker too and nobody can stand in: write `none` for the stand-in, and tell the user that a build waits when either one is out of usage.

Some agents ask once per repository whether to trust it, as the template's notes say. A build's orchestrator may not answer that: it may trust only the one worktree it starts an agent in. So the first build would stop there and wait. Offer to open each such agent once now, in a tab in the project's main folder, for the user to answer there, and close the tab after. If this session can't open a tab, tell them to start each one there themselves.

Done when: the user has agreed the list, every program in it is installed, and each agent that asks once per repository has been answered by the user, or they said to leave it.

## Step 4: The git host

On GitHub, read `references/GITHUB.md` now and do its parts: the agent account, the files in one pull request, the merge rules, the user's merge of that pull request, and a trial of the agent account. On any other host, read `references/OTHER-HOSTS.md`, which says what to do in place of each part.

Done when: every part is done and read back from the host, or skipped for a reason that the file gives, and the pull request is merged.

## Step 5: The folder

1. Tell git to ignore `.workflow/` without changing any file in the repository: add the line `.workflow/` to the repository's own exclude file, `info/exclude` in its common git folder, which every worktree shares, unless the line is there already. `.gitignore` is a committed file, so it is not the place.
2. Make `.workflow/` in the project's main folder, and a git repository in it. Its history is what brings back a file that was overwritten, and `git clean -fdx` in the project spares a folder that is a repository. Turn commit signing off in that repository, because a question for a passphrase would stop a build, and give it the project's `user.name` and `user.email`.
3. Copy everything in `assets/workflow/` into it, as it is, templates included. Leave every word in capitals: whoever acts on that line fills it in then.
4. Write `settings.md` from the template below, filled in. Show the user the lines above the table and the table, and only say that the notes below it are the template's. An existing one keeps what the user changed in it: show them what would be different. This template is the one place in the workflow that names an agent, its command or its model.
5. Commit it all with `python3 .workflow/record.py save setup "written by /swe-setup"`.

```markdown
# Workflow settings

Written by /swe-setup on YYYY-MM-DD. Edit it by hand: every command of the workflow reads it when it starts.

- Default branch: main
- Check command: `COMMAND`
- Prepare a new worktree: none
- Shared by all worktrees: nothing
- Git host: GitHub, OWNER/REPO, public, with `gh`
- Merge a spec with: "Rebase and merge"
- Merge a single issue with: "Squash and merge"
- Agent account: LOGIN, commits as NAME <EMAIL>
- Agent account's token expires: YYYY-MM-DD
- As the agent account: `COMMAND LINE`
- Push: `COMMAND LINE`
- Agents get: `GH_TOKEN=none`
- Maintainer: LOGIN
- Session history: none
- Backup of this folder: none

## How a command is typed

    /skill:NAME TEXT

This is the main agent's own form, such as `/skill:swe-implement 7`, with a space after the name. The skills write `/NAME TEXT`. Pi doesn't run that, nor a command that a line break follows: it takes both for plain text, and the agent does whatever it reads into them. If another agent becomes the main agent below, write its form here.

## Agents

| Job | Agent | Vendor | Start command | Orchestrator may answer its questions |
| --- | --- | --- | --- | --- |
| Main agent and orchestrator | Pi | OpenAI, for its model | `pi --model openai-codex/gpt-6.2-sol --thinking high` | |
| Builder | Claude Code | Anthropic | `claude --model claude-opus-5-6 --effort high --permission-mode auto --settings '{"promptSuggestionEnabled":false}'` | no |
| Reviewer | Antigravity | Google | `agy --settings "{\"trustedWorkspaces\":[\"$PWD\"],\"permissions\":{\"allow\":[\"read_file($PWD)\"]}}" --model gemini-4-neon-high --mode auto -i` | yes |
| Final checker | Codex | OpenAI | `codex --no-daemon -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |
| Stand-in | Codex | OpenAI | `codex --no-daemon -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |

- A start command is complete: copy it character for character, and add nothing but the agent's first prompt as its last argument. It stays open as a live session, so it has no flag that prints one answer and exits.
- A start command is run by `sh` in the agent's worktree, so `$PWD` in it is that worktree.
- The `--no-daemon` in Codex's line keeps the commands it runs inside its own tab. No other agent knows that flag.
- The stand-in takes a job when that job's agent is out of usage or can't start. When the stand-in is the one that is out, another agent from this table takes it, the main agent aside, as long as no vendor checks its own work.
- A helper that an exploration starts, which is a researcher, a debugger or a prototyper, is the builder's agent. To give one of the three to another agent, add a row for it to the table.
- Session history is a command that lists and shows every agent's sessions in one place, or `none`. The retro takes each agent's time and tokens from it. atuin is one: when `atuin threads list --limit 1` answers with a session, the line reads `atuin threads`.
- The last column goes with the agent, not with the job: move it along when another agent takes a job.

## What each agent asks when it starts

- Claude Code: whether to trust the repository, once. Its worktrees are covered. Its `--settings` hold for that one session and turn off the next prompt it suggests in its empty input box, which an orchestrator reading the screen took for a line somebody had typed.
- Codex: whether to trust the folder, once for the repository, and its worktrees are covered. It asks to review hooks on every start until the user saves an answer. It takes its approval and sandbox settings from its own `config.toml`.
- Antigravity: nothing, with the start command above. Its `--settings` hold for that one session and are never saved: they trust the worktree it is started in and let it read files there. Without them it asks whether to trust every new folder, a worktree included, and then whether it may read the worktree's `.git` file. Its commands start in a sandbox with no network and no access outside the worktree. One that fails there it may run again outside, and with `--mode auto` it asks nobody, so the sandbox doesn't hold it in.
- Pi: nothing, unless the repository has its own `.pi` folder.
```

The lines about the git host and its accounts take their values from step 4, and its file gives the command lines for them. With no agent account, that line reads `none`, and the lines for its token and for acting as it are left out: the push line stays. The session history line names the tool that step 1 found, or `none`.

Done when: the files are in the last commit of `.workflow/`'s repository, `python3 .workflow/record.py check` finds nothing wrong, the user has seen those parts of `settings.md`, and `git status` in the project doesn't show `.workflow/`.

## Step 6: Report, and go on

End with a table of what holds each promise, filled in for this repository, from the file you used in step 4. Be direct about what "only instructions" means: nothing on this machine stops an agent that ignores them, and the user has to read the work before they merge it.

Say too that the specs, tickets and notes are on this machine alone. A private repository of theirs can be its backup. If they name one, see that it is private, add it as a remote of `.workflow/` and write the remote's name on the backup line of `settings.md`: every command then pushes there. It must stay private, because the notes hold what a public page shouldn't.

Then list what the user has to do before the first build, so that it doesn't stop a minute after it starts:

- Commit what is uncommitted and belongs in the project. A build starts from the default branch's last commit.
- Answer, once, each question that an agent asks for the whole repository and saves, which the orchestrator never answers, unless they answered it in step 3. From "What each agent asks when it starts", name each agent that is still to be answered and tell the user to start it once in this folder and answer it there.

Then write down what came along to be kept, as an issue in `draft` with the user's words in it, and tell them its number. Last, go on, as the tracker notes that you wrote say under "The next command". Hand over the command that came with the invocation, with its text. After a first setup without one, hand `/swe` over alone, which asks the user what they want done. After a step that was only redone, nothing follows.

Done when: the user has the table and that list, and has said yes or no to the next command where there is one.

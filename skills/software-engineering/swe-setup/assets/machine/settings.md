# Workflow settings of this machine

Written by /swe-setup on YYYY-MM-DD, for every project here whose own `settings.md` in `~/agents/workflow/` names this file. Edit it by hand: every command of the workflow reads it when it starts.

- Sessions: atuin
- The workflow's skills: OWNER/REPO, the user's own, developed in FOLDER

## How a command is typed

    /skill:NAME TEXT

This is the main agent's own form, such as `/skill:swe-implement 7`, with a space after the name. The skills write `/NAME TEXT`. Pi doesn't run that, nor a command that a line break follows: it takes both for plain text, and the agent does whatever it reads into them. If another agent becomes the main agent below, write its form here.

## Agents

| Job | Agent | Vendor | Start command | Orchestrator may answer its questions |
| --- | --- | --- | --- | --- |
| Main agent and orchestrator | Pi | OpenAI, for its model | `pi --model openai-codex/gpt-6.2-sol --thinking high` | |
| Builder | Claude Code | Anthropic | `claude --model claude-opus-5-6 --effort high --permission-mode auto --settings '{"promptSuggestionEnabled":false}'` | no |
| Reviewer | Codex | OpenAI | `codex --no-daemon --disable plugins -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |
| Second reviewer | none | | | |
| Final checker | Antigravity | Google | `agy --settings "{\"trustedWorkspaces\":[\"$PWD\"],\"permissions\":{\"allow\":[\"read_file($PWD)\"]}}" --model gemini-4-neon-high --mode auto -i` | yes |
| Stand-in | Codex | OpenAI | `codex --no-daemon --disable plugins -m gpt-6.2-sol -c model_reasoning_effort=high` | yes |

- A start command is complete: copy it character for character, and add nothing but the agent's first prompt as its last argument. It stays open as a live session, so it has no flag that prints one answer and exits.
- A start command is run by `sh` in the agent's worktree, so `$PWD` in it is that worktree.
- The `--no-daemon` in Codex's line keeps the commands it runs inside its own pane. Its `--disable plugins` takes away the plugin that drives the user's own browser and screen: a reviewer that was to look at a page asked to use that, and stood still. No other agent knows these two.
- The stand-in takes a job when that job's agent is out of usage or can't start. When the stand-in is the one that is out, another agent from this table takes it, the main agent aside, as long as no vendor checks its own work.
- With a second reviewer, both do the first review of everything that gets one, at the same time and each alone. It comes from a vendor that is neither the builder's nor the reviewer's: here that is the final checker's agent, with the same start command.
- A helper that an exploration starts, which is a researcher, a debugger, a prototyper or a porter, is the builder's agent. To give one of them to another agent, add a row for it to the table.
- The last column goes with the agent, not with the job: move it along when another agent takes a job.

## What each agent asks when it starts

- Claude Code: whether to trust the repository, once. Its worktrees are covered. Its `--settings` hold for that one session and turn off the next prompt it suggests in its empty input box, which an orchestrator reading the screen took for a line somebody had typed.
- Codex: whether to trust the folder, once for the repository, and its worktrees are covered. It asks to review hooks on every start until the user saves an answer. It takes its approval and sandbox settings from its own `config.toml`.
- Antigravity: nothing, with the start command above. Its `--settings` hold for that one session and are never saved: they trust the worktree it is started in and let it read files there. Without them it asks whether to trust every new folder, a worktree included, and then whether it may read the worktree's `.git` file. Its commands start in a sandbox with no network and no access outside the worktree. One that fails there it may run again outside, and with `--mode auto` it asks nobody, so the sandbox doesn't hold it in.
- Pi: nothing, unless the repository has its own `.pi` folder.

## Where sessions are found

**With `atuin` on the line above,** in one place for every agent. `atuin threads list --workspace FOLDER --style ndjson` lists the sessions that ran at or under a folder, with the agent, the model, the start, the end and the tokens, and `atuin threads show ID --style json` shows one. atuin keeps them when `atuin threads list --limit 1` answers with a session.

**With `each agent's own files` there,** in these. In the first three, every line is JSON with a `timestamp`: the first and the last are the session's start and end.

| Agent | Session files | Folder it ran in | Tokens |
| --- | --- | --- | --- |
| Pi | `~/.pi/agent/sessions/*/*.jsonl` | `cwd` in the first line | the sum of `message.usage` |
| Claude Code | `~/.claude/projects/*/*.jsonl` | `cwd` in its lines | the sum of `message.usage`, with each `message.id` once: one answer stands in several lines |
| Codex | `~/.codex/sessions/*/*/*/rollout-*.jsonl` | `payload.cwd` in the first line | the last `token_count` line, which holds the running total |
| Antigravity | `~/.gemini/antigravity-cli/conversations/*.db` | a path inside the file | not readable: `unknown` |

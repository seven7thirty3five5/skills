# What is known about each agent

For steps 1, 3, 4 and 6: how the main agent loads the skills under test, what each agent asks when it starts, and where it keeps records of a session. Seen on 2026-12-23 on macOS, with the versions named. An agent's own help and folders are the authority: check a path here before you rely on it, and correct this file when one has moved.

Two things hold for all of them:

- **A record is yours if its session ran in one of your projects or their worktrees.** Every agent stores the folder a session ran in. Never pick records by date alone: the user's own sessions are in the same places.
- **A history or index file is shared.** Change one only while no agent of that kind is running, and put a copy of it in the trash folder first.

## Pi 1.10.0, the main agent

- **Loading the skills under test:** `pi -e FOLDER` loads them for one run from the repository that holds them, ahead of an installed copy. Add the model and thinking options from the settings template in `prepare-repo`, and the command as the first prompt: `/skill:NAME TEXT`. Type the same line into a running Pi to give it a command. The settings file that `prepare-repo` writes holds Pi's start command without `-e FOLDER`: add it there, because `to-spec` and `implement` open their tabs from that line, the retro's among them.
- **Asks at start:** nothing.
- **Records:** `~/.pi/agent/sessions`, one folder for each folder it ran in, named from that path. It can leave an empty `~/.pi/agent/web-search-cache`, or files in it after a web search. It writes long command output to `pi-bash-ID.log` files in the system's temporary folder, which name no session and can only be told by when they were made.

## Claude Code 2.1

- **Asks at start:** whether to trust the repository, once. The answer covers the repository's worktrees. If your own rules keep that question for a person, use Claude Code only in a project folder where the user has already answered.
- **Shows by itself:** a suggested next prompt, in grey, in its empty input box when a turn ends. A text read of the tab gives it back like typed text, and an orchestrator took it for the user's unsent draft. Its documentation gives `--settings '{"promptSuggestionEnabled":false}'` to turn it off for one session: in three sessions of one turn each, the one without it showed a suggestion and the two with it or with the variable `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` showed none.
- **Records:** `~/.claude/projects`, one folder for each folder it ran in, named from that path. Files named with a session's id in `~/.claude/file-history` and `~/.claude/session-env`. Folders in the system's temporary folder for Claude Code, one for each folder it ran in and one scratch folder a session.
- **Leave alone:** `~/.claude.json`, which holds the trust answers, and `~/.claude/history.jsonl`, which a running session may be writing. List both as not put back.

## Codex 0.179

- **Asks at start:** whether to trust the folder, on its first start in a repository. From a worktree it may ask about the whole repository. The answer is saved as a `[projects."PATH"]` block in `~/.codex/config.toml`: remove the blocks your run added, and compare the checksum.
- **Near its limit** it asks whether to switch to a cheaper model, with switching as the first choice.
- **Records:** `~/.codex/sessions`, by date, one `rollout-…-ID.jsonl` file a session, with the folder it ran in near the top as `cwd`. Lines that hold that id in `~/.codex/history.jsonl` and `~/.codex/session_index.jsonl`. Files named with that id in `shell_snapshots`, `tui-thread-reference-capabilities` and `thread-writer-locks`.
- **Can't be put back:** its sqlite files.

## Antigravity 1.6

- **Asks at start:** whether to trust the folder, for every exact folder, since a trusted parent folder covers nothing below it. Then whether it may read the worktree's `.git`, and now and then before a command it can't judge. Started with the settings in `prepare-repo`'s template, which hold for one session, it asks none of this in a new worktree and saves nothing. Started without them, it saves each folder under `trustedWorkspaces` in `~/.gemini/antigravity-cli/settings.json`: take those out again, and compare the checksum.
- **Its screen shows the user's account name.** Keep it out of everything you write.
- **At its limit** it asks before every command, then shows a menu that begins with an upgrade.
- **Records,** all under `~/.gemini/antigravity-cli`: `conversations/ID.db` with its `-wal` and `-shm` files, `annotations/ID.pbtxt`, `presence/ID.lock` and `brain/ID`. The folder a conversation ran in is a path inside its `.db` file. Lines in `history.jsonl` carry `workspace` and `timestamp`. Rows in `conversation_summaries.db`, in the tables `conversation_summaries` and `conversations_fts`, carry `conversation_id`. A file in `log` names the folder its session ran in. A file in `implicit` can't be read: it is made in the second before a conversation starts or while one runs, so tell it by those times.
- **Can't be put back:** its caches and `cli.log`.

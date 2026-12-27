# What is known about each agent

For steps 1, 3, 4 and 6: how the main agent loads the skills under test, and what each agent leaves behind. What each one asks when it starts and where its session files are stands in the template of the machine's settings, `assets/machine-settings.md` of the `swe-setup` skill: read its last two sections first. Seen on 2026-12-23 on macOS, with the versions named. An agent's own help and folders are the authority: check a path here before you rely on it, and correct this file when one has moved.

Three things hold for all of them:

- **A record is yours if its session ran in one of your projects or their worktrees.** Every agent stores the folder a session ran in. Never pick records by date alone: the user's own sessions are in the same places.
- **A history or index file is shared.** Change one only while no agent of that kind is running, and put a copy of it in the trash folder first.
- **An agent's list of sessions outlives their files.** After the records are moved, search every file in the agent's folder for your projects' names. A database, an index or a cache there can still list a session, and the agent's picker then offers one that is gone. Remove the entry with the agent's own command where it has one.

## atuin 18.29, where the user has it

It records the sessions of all four agents below as they run, in one shape. It is the user's own tool: read it, and change nothing in it.

- **For the report's usage table,** the template has the command that lists a folder's sessions. A build's agents ran under its folder in the worktrees folder, and the main agent in the project's main folder. It answers for a folder that is gone, too.
- **It keeps the run's sessions,** and has no command that removes one. Count them for the starting record with `atuin threads list --style ndjson | wc -l`, and report how many the run added.

## Pi 1.11.0, the main agent

- **Loading the skills under test:** `pi -e FOLDER` loads them for one run from the repository that holds them, ahead of an installed copy. Add the model and thinking options, and the command as the first prompt: `/skill:NAME TEXT`. Type the same line into a running Pi to give it a command. The machine's settings, as `swe-setup` writes them for the case, hold Pi's start command without `-e FOLDER`: add it there, because every hand-over opens the next main agent from that line, the retro's among them.
- **Model:** the one in the template of the machine's settings in `swe-setup`, or the one that the user named for cases that run side by side. It goes into the first command and into the case's own file, with `--model` and `--thinking`. Several orchestrators on one vendor's strongest model have emptied its five-hour window in under an hour. Before a skill gets a line against a slip that only a cheaper model made, see whether the template's model makes it too.
- **Leaves besides its session files,** in `~/.pi/agent`: `crashes.json`, which lists the sessions whose terminal was closed under them, five at most, and an empty `web-search-cache`, or files in it after a web search. The first start after an update changes `lastChangelogVersion` in `settings.json`. It writes long command output to `pi-bash-ID.log` files in the system's temporary folder, which name no session and can only be told by when they were made.

## Claude Code 2.1

- **Its question at the start** is about trust. If your own rules keep that one for a person, use Claude Code only in a project folder where the user has already answered.
- **Leaves besides its session files:** files named with a session's id in `~/.claude/file-history` and `~/.claude/session-env`. Folders in the system's temporary folder for Claude Code, one for each folder it ran in and one scratch folder a session: a scratch folder's files name the project inside them, not in their names. A folder for each folder it ran in under `~/Library/Caches/claude-cli-nodejs`, named from that path. Lines in `~/.claude/history.jsonl` carry the folder as `project`: a running session appends to that file, so write it back only if it hasn't grown since you read it.
- **Leave alone:** `~/.claude.json`, which holds the trust answers. List it as not put back.

## Codex 0.179

- **Saves the answer about trust** as a `[projects."PATH"]` block in `~/.codex/config.toml`: remove the blocks your run added, and compare the checksum.
- **Near its limit** it asks whether to switch to a cheaper model, with switching as the first choice.
- **Leaves besides its session files,** whose names end in the session's id: lines that hold that id in `~/.codex/history.jsonl` and `~/.codex/session_index.jsonl`. Files named with that id in `shell_snapshots`, `tui-thread-reference-capabilities` and `thread-writer-locks`. One log for each start in `~/.codex/log/tui`, named with an id of its own, and most of them don't name the folder: tell them by when they were made.
- **Its list of sessions** is in sqlite files beside the records, and `codex resume` offers a session whose file is gone. `codex delete --force ID`, once for each session, takes it out of them and out of `session_index.jsonl`, also after its file was moved. Sessions an agent archived are in `archived_sessions`.
- **Its log,** `logs_2.sqlite`, keeps about a thousand rows a session, with what the session read and changed, and few of them name the folder. A session's rows share one `process_uuid`. Their `thread_id` is not the session's id, but both begin with the time and were made in the same second: match them by that.

## Antigravity 1.6

- **Started without the `--settings` of the template's line,** it saves each folder that it was told to trust under `trustedWorkspaces` in `~/.gemini/antigravity-cli/settings.json`: take those out again, and compare the checksum.
- **Its screen shows the user's account name.** Keep it out of everything you write.
- **At its limit** it asks before every command, then shows a menu that begins with an upgrade.
- **Leaves besides its session files,** which are `conversations/ID.db`, all under `~/.gemini/antigravity-cli`: the `-wal` and `-shm` files beside them, `annotations/ID.pbtxt`, `presence/ID.lock` and `brain/ID`. The folder a conversation ran in is a path inside its `.db` file. Lines in `history.jsonl` carry `workspace` and `timestamp`. Rows in `conversation_summaries.db`, in the tables `conversation_summaries` and `conversations_fts`, carry `conversation_id`. A file in `log` names the folder its session ran in. A file in `implicit` can't be read: it is made in the second before a conversation starts or while one runs, so tell it by those times. Two files in `cache`, `conversation_metadata.json` and `last_conversations.json`, list every conversation with its folder.
- **Can't be put back:** `cli.log`.

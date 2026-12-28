# What to find out about each agent

Read this for steps 1, 3, 4 and 6: how the main agent loads the skills under test. Read it also for what each agent leaves on the machine. This page names no agent, because the places where agents keep files change between versions. For each agent that the run starts, find these places before the agent starts, and write them into the log. The `settings.toml` of a project of the user's says at `notes` what each agent asks when it starts. At `[sessions]` it says where its sessions are. Read these first, if there is such a file. For the rest, use the agent's own help and its folders.

## How the main agent loads the skills under test

- **From the folder, for one run.** Find the agent's option that loads skills from a folder for one session. Find out if an installed copy of the same skill has priority over it. If it has, the installed copy must not be active, and only the user can allow that. In a new session, ask for a line that only the version under test has.
- **In every later session too.** The practice project's `settings.toml`, as `swe-setup` writes it, holds the main agent's start command without that option. Add the option there, because each start of a next session uses that line, also the start of the retro.
- **Model:** use the model in the user's own settings, or the model that the user named for cases that run side by side. Put it into the first command and into the practice project's `settings.toml`. Several main agents on a vendor's strongest model used all of its five-hour window in less than an hour. If only a cheaper model made a mistake, first check whether the user's model also makes it. Do this before you add a line to a skill against it.

## What each agent leaves

Before the starting record of step 1 is final, start each agent once in a temporary folder. Let it run one command and end. Then look at what changed in its folder in the home folder, in the cache folders and in the temporary folders. Expect more than the session file:

- **Files that are named with the session's ID:** beside the session file, and in folders for file history, shell snapshots, locks and scratch files. Some files have their own ID or time, and name neither the session nor the folder. Identify those by the time when they were made.
- **Lines in history files and index files** that all sessions share.
- **Databases** that list the sessions, or log what each session read and changed. The rows of the log may have an ID that is not the session's ID.
- **Settings:** a saved answer about trust in a folder, or the version that the agent last started in.
- **A crash list,** if the agent's pane was closed while it ran.

These rules apply to all of them:

- **A record of a session is yours if the session ran in one of your projects or their worktrees.** Every agent saves the folder where a session ran. Never select records by date alone: the user's own sessions are in the same places.
- **A history file or index file is shared.** Change it only while no agent of that kind runs. First put a copy of it in the trash folder.
- **An agent's list of sessions can stay after the records are gone.** After you move the records, search every file in the agent's folder for the names of your projects. A database, an index or a cache there can still list a session. The agent's session list then offers a session that does not exist. Remove the entry with the agent's own command, if it has one.
- **To restore a settings file,** remove what your run added, and compare the checksum. If a settings file holds answers about trust and running sessions write to it, do not change it. List it as not restored.
- **A question about trust or permission** may be one that your own rules keep for a person. In that case, use that agent only in a folder where the user already answered.
- **A screen can show the user's account name.** Do not write it in anything.
- **Near its usage limit,** an agent may offer a cheaper model or an upgrade as the first choice. Take neither.

A tool of the user's that saves the sessions of every agent belongs to the user. Read it for the usage table of the report, and change nothing in it. Count what it holds before and after the run.

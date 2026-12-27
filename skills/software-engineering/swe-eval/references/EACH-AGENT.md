# What to find out about each agent

For steps 1, 3, 4 and 6: how the main agent loads the skills under test, and what each agent leaves behind. This page names no agent, because where they keep things moves from version to version: find it out for each one that the run starts, before it starts, and write it into the log. What each one asks when it starts and where its session files are stands in the machine's settings, or in their template, `assets/machine-settings.md` of the `swe-setup` skill: read the last two sections there first. The agent's own help and its folders say the rest.

## How the main agent loads the skills under test

- **From the folder, for one run.** Find its option that loads skills from a folder for one session, and see whether an installed copy of the same skill wins over it: then that copy has to be out of the way, which is the user's to allow. Ask a new session for a line that only the version under test has.
- **In every later session too.** The machine's settings, as `swe-setup` writes them for the case, hold the main agent's start command without that option. Add it there, because every hand-over opens the next main agent from that line, the retro's among them.
- **Model:** the one in the template of the machine's settings, or the one that the user named for cases that run side by side. It goes into the first command and into the case's own file. Several orchestrators on one vendor's strongest model have emptied its five-hour window in under an hour. Before a skill gets a line against a slip that only a cheaper model made, see whether the template's model makes it too.

## What each agent leaves

Start each agent once in a throwaway folder before step 1's record is final, let it run one command and end, and look at what changed in its folder in the home folder, in the cache folders and in the temporary folders. Expect more than the session file:

- **Files named with the session's ID:** beside the session file, and in folders for file history, shell snapshots, locks and scratch files. Some have an ID or a time of their own instead, and name neither the session nor the folder: tell those by when they were made.
- **Lines in history and index files** that all sessions share.
- **Databases** that list the sessions, or log what each one read and changed. The log's rows may carry another ID than the session's.
- **Settings:** a saved answer about trusting a folder, or the version it was last started in.
- **A crash list,** when its pane was closed under it.

What holds for all of them:

- **A record is yours if its session ran in one of your projects or their worktrees.** Every agent stores the folder a session ran in. Never pick records by date alone: the user's own sessions are in the same places.
- **A history or index file is shared.** Change one only while no agent of that kind is running, and put a copy of it in the trash folder first.
- **An agent's list of sessions outlives their files.** After the records are moved, search every file in the agent's folder for your projects' names. A database, an index or a cache there can still list a session, and the agent's picker then offers one that is gone. Remove the entry with the agent's own command where it has one.
- **Put a settings file back** by taking out what your run added, and compare its checksum. One that holds answers about trust and that running sessions write to is left alone, and listed as not put back.
- **A question about trust or permission** may be one that your own rules keep for a person: then use that agent only in a folder where the user has already answered.
- **A screen can show the user's account name.** Keep it out of everything you write.
- **Near its limit** an agent may offer a cheaper model or an upgrade, with that as the first choice. Take neither.

A tool of the user's that records every agent's sessions is theirs: read it for the report's usage table, change nothing in it, and count what it holds before and after.

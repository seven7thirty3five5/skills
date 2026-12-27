# A record that is there already

For step 1 of `SKILL.md`. A record names its main folder in its `settings.md`.

**It has this project's name:**

- Its main folder is this one. The project was set up before, perhaps in an earlier clone: go on from what is there. Only if the record is about something else, which had this name before, propose to rename its folder.
- Its main folder is another one that still exists. Stop: records, worktrees and panes go by the folder's name, so the user has to rename one of the two.

**It has another name, and names this repository on the git host.** If its main folder is still there, this is a second clone: ask in which of the two they work, and the record goes with that one.

**In both cases, when the main folder was moved or renamed,** propose to correct the line and the paths in the notes of open builds, to give the project's folders in `~/agents/workflow/`, `~/agents/worktrees/` and `~/agents/references/` its new name, and then to run `git worktree repair` with the path of each worktree.

# When a workflow folder exists already

For step 1 of `SKILL.md`. The `settings.md` of a workflow folder names the main folder that it belongs to.

**The workflow folder has this project's name:**

- **Its main folder is this one.** The project was set up before, perhaps in an earlier clone. Continue from what is there. Only if the workflow folder is about something else, which had this name before, propose to rename the workflow folder.
- **Its main folder is another one that still exists.** Stop. Workflow folders, worktrees and panes are named after the main folder, so the user has to rename one of the two.

**The workflow folder has another name, and names this repository on the git host.** If its main folder still exists, this is a second clone. Ask the user in which of the two they work. The workflow folder belongs to that one.

**In both cases, if the main folder was moved or renamed,** propose these steps:

1. Fix the main folder's line in `settings.md`, and the paths in the build notes of open builds.
2. Give the project's folders in `~/agents/workflow/`, `~/agents/worktrees/` and `~/agents/references/` its new name.
3. Then run `git worktree repair` with the path of each worktree.

# Several sessions at once

Read this for a run whose assignment names other sessions that run this skill at the same time. The sessions share one machine, one set of agents and one set of skills. Thus each session needs its own things, and only one session does some of the work.

## What the one who starts the sessions does

- Makes the starting record once, before any session starts, as step 1 says. Tells each session where it is.
- Gives each session, in its assignment:
  - a letter
  - its own project names
  - its own cases
  - its own log file
  - the shared findings file
  - the number of builds that it may run at once
  - the name of the editor of the skills.

  All sessions share one usage window for each vendor. Divide the window between the sessions. Count the vendor's reviewers and final checkers and also its main agents.
- Is the only editor of the skills, or names the one session that edits them. Two editors in one folder overwrite each other's changes.
- Restores the agents' settings, history files and session records at the end, after every session finished. Those files are shared. If you restore one while the agents of another session run, those agents break.
- Then runs the search and the comparison of step 6 once, with the names of every session.
- Writes one report for the whole run from the reports of the sessions, with the same template. Cases and findings keep their letters.

## What each session does differently

**Step 1.** Do not make a starting record: read the one that you were told about. Start your own log file.

**Steps 2 to 4.** Use only your own project names, for projects, worktrees and pane names. Run only your own cases. If you see a pane, project or workflow folder of another session, leave it. Keep to the number of builds at once that you got: the sessions share the usage of each vendor.

**Step 5.**

- Number your findings with your letter: `B1`, `B2`.
- Read the shared findings file before you write to it. If your finding is already there, add one line of your evidence below it, not a new finding. Then two sessions do not do the same work.
- Write to the shared file only with one command that adds to its end. If you open, change and save the file, you lose what another session added in that time.
- If you are not the editor of the skills, change none of their files. Write the wording that you propose with the finding.
- Read the shared file again before each new case. It says which fixes are in the skills, and a main agent that starts after a fix loads the new text. If the case that found a fault is yours and still fits, run it again.

**Step 6.** Close your panes and stop your processes. Move your projects and their worktree folders to your own folder in the trash. Leave the agents' settings, history files and session records where they are. Run no search and no comparison. In your log, list the agents that you started, the folders where you started them, and every name that your projects used. The one who started you needs this to find them.

**Step 7.** Still write your report from the template, as `REPORT-LETTER.md` in the log folder. Send it to the one who started you, and end your turn.

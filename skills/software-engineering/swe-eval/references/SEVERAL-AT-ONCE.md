# Several sessions at once

For a run whose assignment names other sessions that run this skill at the same time. They share one machine, one set of agents and one set of skills, so each needs things of its own, and a few things are done by one of them only.

## What the one who starts the sessions does

- Takes the starting record once, before any session starts, with the script as step 1 says, and tells each session where it is.
- Gives each session, in its assignment: a letter, project names that are its own, cases that are its own, its log file, the shared findings file, how many builds it may run at once, and who edits the skills. A vendor's usage window is one for all the sessions: divide what it holds among them, and count the vendor's reviewers and final checkers as well as its main agent.
- Is the only one who edits the skills, or names the one session that does. Two editors in one folder overwrite each other.
- Puts the agents' settings, history files and session records back at the end, once every session has finished. Those files are shared, and putting one back while another session's agents are running breaks them. Then runs step 6's search and comparison once, with every session's names.
- Writes one report for the whole run from the sessions' reports, with the same template. Cases and findings keep their letters.

## What each session does differently

**Step 1.** Take no starting record: read the one you were told about. Start your own log file.

**Steps 2 to 4.** Use only your own project names, for projects, worktrees and pane names. Run only your own cases. If you see another session's pane, project or record, leave it. Keep to the number of builds at once that you were given: the sessions share each vendor's usage.

**Step 5.**

- Number your findings with your letter: `B1`, `B2`.
- Read the shared findings file before you write to it. If your finding is already there, add one line of your evidence under it instead of a new finding. That is what keeps two sessions from doing the same work.
- Write to the shared file only by adding to its end in one command. Opening it, changing it and saving it loses whatever another session added meanwhile.
- If you are not the one who edits the skills, change no file of theirs. Write the wording you propose with the finding.
- Read the shared file again before each new case. It says which fixes are in, and a main agent started after a fix loads the new text. Run the case that found it again if it is yours and still fits.

**Step 6.** Close your panes and stop your processes. Move your projects and their worktree folders to your own folder in the trash. Leave the agents' settings, history files and session records where they are, and run no search or comparison. List in your log which agents you started and in which folders, and every name your projects used, so that the one who started you can find them.

**Step 7.** Write your report from the template all the same, as `REPORT-LETTER.md` in the log folder. It goes to the one who started you, and ends your turn.

# What agents write, and worktrees

For the main agent. Use this page:

- when an agent's turn ended
- before you remove a worktree.

A worktree holds the project's code and nothing of this workflow. Agents read their files in the spec folder and write their own files there, as `agents/FILES.md` says.

## When an agent's turn ended

1. **Look at what changed** in the spec folder: `git status --short --untracked-files=all` and `git diff` there. You saved before you started the agent, so what is new comes from an agent or from you.
   - An agent writes only what `agents/FILES.md` gives to its job. If it changed another file, restore that file from the last save. If it added another file, take it out.
   - In a review file, it only adds its own section. The builder also changes its own notes, and the `Status:` and `Head:` lines of its rebase. If the diff takes away or changes any other line, put that line back as it was. Keep the new section.
   - Write both into the progress file.
   - If `writes_workflow_folder` is `false` in the agent's entry, it cannot write there. Then read its text from its pane, and save it word for word in its place.
2. **Check that the section is finished.** A review or a final check is unfinished if one of these is true:
   - its first line, the verdict, is missing
   - its agent stopped before the end of its turn, whatever the first line says.

   An unfinished one counts as nothing. If its agent is gone, delete the section before you start another agent for the job. The next agent uses the same number.
3. **Save,** as `tracker.md` says.

## Removing a worktree

1. **Remove it with `git worktree remove`, never by force.** Git refuses when something in the worktree is not committed, and offers `--force`, which would delete that too.
   - A check or a tool may have left a file there, such as a coverage file. Delete it yourself, and try again.
   - Anything else may be somebody's work. Leave the worktree, and tell the user what it holds.
2. **Delete its branch** only when the work on it is merged or dropped. A merge can give the work new commit IDs, as a squash does. Then git does not see the branch as merged. First check that its work is in the branch that it was merged into, or that its pull request is merged. Then delete it with `git branch -D`.

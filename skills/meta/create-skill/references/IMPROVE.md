# Improving an existing skill

Read this when the request names one of the owner's skills, or step 1 finds that one already covers the task. The five steps stay the same, with these differences. The plan file, `skills/in-progress/<name>.plan.md` in the skills repository, has Mode `edit`.

- **Step 1** keeps the skill's type, name and place unless the request is to change them, and searches only if the change adds a new capability.
- **Step 3.**
  1. Read the whole skill first, every file, and change nothing you have not read.
  2. Record its last commit in the plan file as the baseline: `git log -1 --format=%h -- <folder>`. If the folder has uncommitted changes, ask whether to commit them first, so that the diff shows only this run.
  3. Edit in place and keep the name: a rename strands every installed copy.
  4. Replace, narrow or delete a line before adding one, and fix the line that is wrong instead of appending a correction. Update notes and incident stories go in the commit message.
  5. If the invocation changes, change both switches (see "The one exception" in `references/STANDARD.md`).
  6. Show the change as a diff that includes new files: `git add -N -- <folder>`, then `git diff -- <folder>`.
- **Step 4** also runs the previous version on the same example, and compares the two; `references/REFINE.md` says how.
- **Step 5** moves the skill only if it is in `skills/in-progress/`, and touches the README only if the name, place or description changed.

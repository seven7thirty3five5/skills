# Step 5, edit mode: change an existing skill

Use this in place of `references/draft.md` when the change is to one of the owner's skills: the request names one, the gate chose a change to an existing skill, or the search chose "extend own". Steps 6 to 8 still apply, with the differences at the end.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first.

1. **Read the whole skill**: SKILL.md and every reference file, script and asset. Change nothing you have not read.
2. **Snapshot.** Record in the plan file the skill's folder and its last commit (`git log -1 --format=%h -- <folder>`). If the folder has uncommitted changes, ask the owner whether to commit them first, so the diff shows only this run.
3. **Edit in place**, in the skill's current folder. Keep the name: a rename strands every installed copy. Rename only if the owner asks, and then update the README and say that installed copies must be reinstalled.
4. **Subtract first.** Replace, narrow, move or delete a line before adding one. Fix the line that is wrong instead of appending a correction. Update notes, dates and incident stories go in the commit message, not the skill.
5. **Keep the two invocation switches together.** If invocation changes, change both `disable-model-invocation` in SKILL.md and `agents/openai.yaml`.
6. **Show the change** as a diff that includes new files: `git add -N -- <folder>`, then `git diff -- <folder>`.

Differences in later steps: step 7 also runs the previous version on the same request and compares the two. Step 8 moves the skill only if it is in `skills/in-progress/`, updates the README only if the name, location or description changed, and records the previous commit as the baseline for `evaluate-skill`.

Done when: the change matches the approved plan, the owner has seen the diff, and the plan's Status reads `6 Check`.

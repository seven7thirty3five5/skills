# Step 8: Promote

Goal: the repository is consistent, and the owner knows what to run next.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first. In edit mode, skip steps 1 and 2 unless the skill is in `skills/in-progress/` or its name, location or description changed. For a project skill, skip steps 1 to 3, and offer the commit in the project's repository.

1. **Move it** to `skills/<domain>/<name>`: with `git mv` if the draft is tracked (`git ls-files skills/in-progress/<name>` prints its files), otherwise with `mv`. Delete `internal: "true"` from the frontmatter, and the `metadata` key if nothing is left under it.
2. **README.** Move the skill's link from the in-progress row of the "My skills" table to its domain's row, in the format of the existing entries.
3. **Leave the material for `evaluate-skill`** in `evals/<name>.md` at the repository root, outside the skill folder so that it is not installed with the skill: the realistic requests from the plan, what a good result looks like for each, what the real run in step 7 showed, and, for an edit, the previous commit as the baseline.
4. **Check** with `node scripts/skill.mjs check <skill folder>`. It must report no errors.
5. **Delete the plan file.** Carry its essentials into the commit message: what the skill is for, the gate and search decisions, what was borrowed from where (source, commit, licence), and what the real run showed.
6. **Offer to commit**, showing the message. Do not push unless the owner asks.
7. **Hand over.** Tell the owner where the skill is and how to install it. Until it is pushed, install it from the local repository for every project: `npx skills add <repository path> -g --skill <name>`, and run that again after later edits. Once it is pushed, the README's command with `-g` and `--skill <name>` works too, and `npx skills update` picks up later changes. A project skill needs no install. Then give the next command: `evaluate-skill` with this skill's name, in the invocation syntax of the harness in use; while `evaluate-skill` is only a stub, say so instead.

Done when: the check reports no errors, the README matches the folders, the plan file is gone, and the owner has the next command.

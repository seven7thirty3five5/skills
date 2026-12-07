# Step 8: Promote

Goal: the repository is consistent, and the owner knows what to run next.

Re-read the plan file first. If the skill is interactive and has not yet had the owner's first real use, ask whether to promote it now or leave it in `skills/in-progress/` until then. In edit mode, skip steps 1 and 2 except for any change to the name, location or description.

1. **Move it.** `git mv skills/in-progress/<name> skills/<domain>/<name>`. Delete `internal: "true"` from the frontmatter, and the `metadata` key if nothing is left under it.
2. **README.** Move the skill's link from the in-progress row of the "My skills" table to its domain's row, in the format of the existing entries.
3. **Leave the material for `evaluate-skill`** in `evals/<name>.md` at the repository root, outside the skill folder so that it is not installed with the skill: the realistic requests from the plan, what a good result looks like for each, what the real run in step 7 showed, and, for an edit, the previous commit as the baseline.
4. **Check** with `node scripts/skill.mjs check skills/<domain>/<name>`. It must report no errors.
5. **Delete the plan file.** Carry its essentials into the commit message: what the skill is for, the gate and search decisions, what was borrowed from where (source, commit, licence), and what the real run showed.
6. **Offer to commit**, showing the message. Do not push unless the owner asks.
7. **Hand over.** Tell the owner where the skill is, how to install it (the install command from the README, with `--skill <name>`; `npx skills update` if it is already installed), and the next command: `evaluate-skill` with this skill's name, in the invocation syntax of the harness in use.

Done when: the check reports no errors, the README matches the folders, the plan file is gone, and the owner has the next command.

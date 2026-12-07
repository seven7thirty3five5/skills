# Step 5: Draft

Goal: a complete first draft in `skills/in-progress/<name>/`, or in the project's `.agents/skills/<name>/` for a project skill, written from the approved plan. To change an existing skill, follow `references/edit.md` instead.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first. If you have not fetched the specification this run, do it now: `references/standard.md` has the links.

## Files

- **Templates.** Start SKILL.md from `assets/SKILL.template.md` and each step file from `assets/step.template.md`; for a fork, start from a copy of the candidate instead, with its licence notice if the licence requires one. For a single-file skill, keep the whole workflow in SKILL.md and drop the step table.
- **Frontmatter.** `name` equal to the folder name; `description` in double quotes, on one line; `disable-model-invocation: true` for a manual-only skill. While the skill is in `skills/in-progress/`, add `metadata:` with `internal: "true"` under it, which keeps `npx skills add` from offering the draft to everyone who installs the repository. Add other keys only when the plan needs them. Keys outside the specification, such as `argument-hint`, `context` or `model`, work in Claude Code alone.
- **Codex switch.** A manual-only skill also needs `agents/openai.yaml`, because Codex ignores the frontmatter flag:

  ```yaml
  policy:
    allow_implicit_invocation: false
  ```

- **Description.** Manual-only: one line for the owner's menu, saying what the workflow produces, with no trigger phrases. Model-invoked: what it does, then "Use when" and the situations and words that should load it; a "Not for" clause only if a neighbouring skill could be confused with it. Never summarise the steps there: a model that reads a summary follows the summary and skips the body. At most 1,024 characters.
- **Scripts** for anything deterministic or fragile: validation, parsing, a command sequence that must not vary. Use Node or bash, no dependencies the owner lacks, a `help` subcommand and clear error messages.
- **Nothing else in the skill folder.** No README, changelog, notes on how the skill was made, or dot files: installers copy everything. Notes go in the commit message. The one exception is a licence file that a forked skill's licence requires.
- **README.** Add the draft to the in-progress row of the README's "My skills" table, as the owner does for drafts. A project skill gets no README entry.

## Body

- **Write what the agent would miss.** The owner's corrections, conventions and quirks, fragile sequences, facts it cannot look up, and the dead ends from the capture. Test each line by asking whether the agent would get its step wrong without it, and cut the line if not.
- **Most important first.** Rules that hold in every step come first, then the step table. Claude Code keeps only the first 5,000 tokens of a skill after compaction and does not re-read the file, so write rules as standing rules.
- **Every step** says what to do, ends with "Done when:" and a state that can be checked, and says whether the owner approves it. Put approval gates between analysis and action. Give every loop a cap.
- **Rules** are imperative, with one clause of reason and a stated scope. No capitals for emphasis.
- **Defaults, not menus.** Name the one way to do it; mention an alternative only for when the default fails.
- **Concrete over general.** Exact commands, paths and formats. Include a short example only where the output format matters.
- **Paths** are relative to the skill folder and written in backticks. Point to each file with when to read it. Link every reference file from SKILL.md itself, one level deep: Codex prefers files linked directly from SKILL.md, and a step file may be read after a compaction with nothing else in view, so each one names its own inputs and the state file to re-read.
- **Portable body.** In every harness, the text after the invocation reaches the skill as plain text, so refer to it as the text that came with the invocation. `$ARGUMENTS`, `${CLAUDE_SKILL_DIR}`, shell injection and `context: fork` work only in Claude Code. Claude Code also replaces `$0` to `$9` in SKILL.md with words of the request, code blocks included, so write a literal one as `\$1`.
- **No runtime dependence on another skill.** A skill cannot start a manual-only one, and a skill named in prose may not load. Inline what every path needs, and keep sub-procedures in this skill's reference files. To hand work to a subagent, make a reference file its brief and say so in as many words ("spawn a subagent whose prompt is the brief file plus the ticket path"), since Codex otherwise discourages delegating skill instructions.
- **State on disk** for any workflow that runs across many turns: a plan or progress file, re-read at the start of each step.
- **An ability skill for a CLI or API** takes its commands from the tool's own help, schema or documentation, not from memory; states the authentication or permissions it needs; and confirms before writes, using the tool's dry run where it has one.
- **"Common rationalisations" or "Red flags" sections** belong only in a skill that enforces a discipline agents have been seen to skip, such as test-first development or review, and only for failures actually seen.

Done when: every planned file exists, every step has a done condition, every reference file is linked from SKILL.md with when to read it, and the plan's Status reads `6 Check`.

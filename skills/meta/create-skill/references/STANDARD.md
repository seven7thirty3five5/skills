# The standard and the house rules

The owner's skills follow the Agent Skills specification exactly, with one exception, described below. Fetch the live specification once per run, before drafting. Where the live text and the summary below disagree, the live text wins: follow it, tell the owner, and propose updating this file. If nothing can be fetched, use the summary and say so.

## Where the standard lives

- Agent Skills specification: https://agentskills.io/specification.md
- Index of every agentskills.io page: https://agentskills.io/llms.txt
- Sitemap: https://agentskills.io/sitemap.xml
- The whole site in one file of about 90,000 characters, for when several pages are needed: https://agentskills.io/llms-full.txt
- Best practices: https://agentskills.io/skill-creation/best-practices.md
- Descriptions for model-invoked skills: https://agentskills.io/skill-creation/optimizing-descriptions.md
- The specification's source, if agentskills.io is unreachable: https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx
- Claude Code skills: https://code.claude.com/docs/en/skills.md
- Claude Code documentation index: https://code.claude.com/docs/llms.txt
- Codex skills: https://learn.chatgpt.com/docs/build-skills.md
- Codex documentation index: https://learn.chatgpt.com/docs/llms.txt
- Pi skills: https://raw.githubusercontent.com/badlogic/pi-mono/main/packages/coding-agent/docs/skills.md
- The installer, `npx skills`: https://raw.githubusercontent.com/vercel-labs/skills/main/README.md
- The installer's commands in full: https://raw.githubusercontent.com/vercel-labs/skills/main/docs/commands.md

## The one exception

A skill the owner starts by hand carries `disable-model-invocation: true` in its frontmatter. The key is not in the specification, and the specification's own validator, `skills-ref validate`, rejects it. It stays because the harnesses honour it: Claude Code blocks the model from starting the skill, and Pi leaves the skill out of its listing. Codex ignores the key and reads the same setting from `agents/openai.yaml`, a file the specification allows as an extra. So a manual-only skill has both, and they must agree:

```yaml
policy:
  allow_implicit_invocation: false
```

Use no other key from outside the specification. `argument-hint`, `context`, `model`, `when_to_use` and the like work in Claude Code alone; add one only if the owner asks for it.

## Summary, checked on 2026-12-07

**Specification.**

- A skill is a folder holding `SKILL.md`: YAML frontmatter, then Markdown instructions. `scripts/`, `references/` and `assets/` are optional conventions, and other files are allowed.
- `name` (required): 1 to 64 characters of lowercase letters, digits and hyphens; no hyphen at the start or end and no two in a row; equal to the folder name.
- `description` (required): 1 to 1,024 characters, saying what the skill does and when to use it.
- Optional: `license`; `compatibility`, 1 to 500 characters of environment needs; `metadata`, a map of strings to strings; `allowed-tools`, a space-separated string, experimental.
- Body: under 5,000 tokens is recommended, and SKILL.md under 500 lines. Reference files one level deep, with paths relative to the skill folder.

**Harnesses.** The owner uses all three.

| | Claude Code | Codex | Pi |
|---|---|---|---|
| Reads skills from | `~/.claude/skills`, the project's `.claude/skills` | `~/.agents/skills`; `.agents/skills` from the working folder up to the repository root; `/etc/codex/skills` | `~/.agents/skills`, `.agents/skills`, `~/.pi/agent/skills`, `.pi/skills` |
| Starting a skill by hand | `/name` at the start of a message | `$name` anywhere in the message | `/skill:name` |
| Text after the name | appended to the skill as `ARGUMENTS:` | the rest of the message | appended to the skill as the request |
| Description in the listing | cut at 1,536 characters | cut at 1,024 characters | not cut |
| After compaction | re-attaches the first 5,000 tokens of each skill, 25,000 in all, newest first | not documented; its prompt says not to carry a skill across turns unless it is named again | not documented; the skill is an ordinary message, so presumably summarised with the rest |

Claude Code alone supports `$ARGUMENTS`, `${CLAUDE_SKILL_DIR}`, shell injection in SKILL.md and `context: fork`. It also replaces `$0` to `$9` in SKILL.md with words of the request, code blocks included; write a literal one as `\$1`. It does not load a skill named `synced`, `anthropic-skills`, `ship`, `ship-local` or `steward`. All three harnesses follow symlinked skill folders. Codex scans skill folders recursively, so a second SKILL.md inside a skill loads as a separate skill, and it ignores an `agents/openai.yaml` it cannot parse, policy included.

**Installer.**

- `npx skills add <owner>/<repo> [--skill <name>]` finds every SKILL.md under the repository's `skills/` folder, drafts in `skills/in-progress/` included. It installs each skill flat in the project's `.agents/skills/<name>`, or in `~/.agents/skills/<name>` with `-g`, and links it into the skill folders of the agents chosen. Domain folders are dropped, so links between skills written as repository paths break. It copies everything in the skill folder, dot files included.
- It skips a skill whose frontmatter does not parse as YAML, with only a warning. Of two skills with the same name in one repository, the first found wins.
- `metadata.internal` set to `"true"` hides a skill unless it is asked for by name.
- `npx skills add <path>` also installs from a local folder, such as this repository before a push.
- `npx skills update` reinstalls changed skills over the installed copies, local edits included.
- `npx skills find <query>` searches the registry at skills.sh.

## House rules, for every skill

- **Place.** `skills/<domain>/<name>/SKILL.md`, with the folder named after the skill. Draft in `skills/in-progress/<name>/`; while a skill is there, add `metadata:` with `internal: "true"` under it, so that `npx skills add` does not offer the draft to everyone, and list it in the in-progress row of the README's "My skills" table.
- **Frontmatter.** `name`, then `description` in double quotes on one line: an unquoted description that later gains a ": " stops parsing, and the installer then skips the skill. Nothing else unless the plan needs it.
- **Description.** In the third person, never "I" or "you". It says what the skill does and, for a model-invoked skill, when to use it: there it is the only text the model sees when it decides whether to load the skill. Never summarise the steps: a model that reads a summary follows the summary and skips the body.
- **Folders by job.** `references/` holds documentation read on demand, `assets/` holds templates for output, and `scripts/` holds code, under the next rule.
- **Plain language before scripts.** A bundled script drifts and has to be maintained; an instruction mostly does not. Describe what has to happen and let the agent write whatever code it needs when it runs. Bundle a script only when the same code must be exactly right every time and the agent could not reliably rewrite it from a description, such as a fragile command sequence or a parser for an awkward format, and say in the plan why prose would not do.
- **Nothing else in the skill folder.** No README, changelog, notes on how the skill was made, or dot files. Notes go in the commit message. The one exception is a licence file that a forked skill's licence requires.
- **Write what the agent would miss.** The owner's corrections, conventions and quirks, fragile sequences, facts it cannot look up, and dead ends. Test each line by asking whether the agent would get its task wrong without it, and cut the line if not.
- **Small and to the point.** SKILL.md holds what every run needs, most important first, and stays far under the 500-line limit; detail that only some runs or steps need goes in reference files.
- **Rules** are imperative, with one clause of reason. No capitals for emphasis.
- **Match prescriptiveness to fragility.** Give exact commands, order and formats for a brittle operation, where one deviation breaks things. Give the goal and the criteria, and leave the method to the agent, where judgement is the point.
- **Defaults, not menus.** Name the one way to do it; mention an alternative only for when the default fails.
- **Paths** are relative to the skill folder and written in backticks. Link every reference file from SKILL.md itself, with when to read it: Codex prefers files linked directly from SKILL.md.
- **Portable body.** In every harness the text after the invocation reaches the skill as plain text, so refer to it as "the text that came with the invocation".
- **No dependence on another skill at run time.** A skill cannot start a manual-only one, and a skill named in prose may not load. Inline what every path needs.

## Check

Go through this list before showing a draft and again before finishing. Fix what fails; do not report a draft as checked without doing it. Do items 1 and 2 mechanically, with commands, not by eye: count the characters, test the pattern, run the installer.

1. `name` is 1 to 64 characters, matches `^[a-z0-9]+(-[a-z0-9]+)*$`, equals the folder name, and is used by no other skill in the repository. `description` is 1 to 1,024 characters.
2. The installer reads the frontmatter. Run `npx skills add <skill folder> --list --skill <name>` and look for the skill in the output: a "Skipped" warning means the YAML is broken. With no network, read the frontmatter for an unquoted value that holds ": " or " #".
3. The frontmatter holds only specification keys, plus `disable-model-invocation` for a manual-only skill.
4. A manual-only skill has both switches, and they agree. A model-invoked skill has no `disable-model-invocation: true` and no `allow_implicit_invocation: false`.
5. Every file the skill mentions exists, at the path given from the skill folder. Every file in the folder is mentioned, and every reference file is linked from SKILL.md itself.
6. No placeholder or unfinished line is left.
7. No secret, token, email address or path inside one person's home folder, in any file, dot files included.
8. Nothing is in the folder but SKILL.md, `references/`, `scripts/`, `assets/`, `agents/` and a required licence, and there is no second SKILL.md.
9. The body uses nothing that only Claude Code supports, unless the plan says so.
10. A draft in `skills/in-progress/` has `internal: "true"`; a skill in a domain does not. The README's table links the skill in the right row.

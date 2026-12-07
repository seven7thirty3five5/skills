# The standard and the harnesses

Fetch the live specification once per run, before drafting. Where the live text and the summary below disagree, the live text wins: follow it, tell the owner, and propose updating this file and `scripts/skill.mjs`. If nothing can be fetched, use the summary and say so.

## Where the standard lives

- Agent Skills specification: https://agentskills.io/specification.md
- Index of every agentskills.io page: https://agentskills.io/llms.txt
- Sitemap: https://agentskills.io/sitemap.xml
- The whole site in one file of about 90,000 characters, for when several pages are needed: https://agentskills.io/llms-full.txt
- Best practices: https://agentskills.io/skill-creation/best-practices.md
- Descriptions for model-invoked skills: https://agentskills.io/skill-creation/optimizing-descriptions.md
- Bundled scripts: https://agentskills.io/skill-creation/using-scripts.md
- The specification's source, if agentskills.io is unreachable: https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx
- Claude Code skills: https://code.claude.com/docs/en/skills.md
- Claude Code documentation index: https://code.claude.com/docs/llms.txt
- Codex skills: https://learn.chatgpt.com/docs/build-skills.md
- Codex documentation index: https://learn.chatgpt.com/docs/llms.txt
- Pi skills: https://raw.githubusercontent.com/badlogic/pi-mono/main/packages/coding-agent/docs/skills.md
- The installer, `npx skills`: https://raw.githubusercontent.com/vercel-labs/skills/main/README.md
- The installer's commands in full: https://raw.githubusercontent.com/vercel-labs/skills/main/docs/commands.md

## Summary, checked on 2026-12-07

**Specification.**

- A skill is a folder holding `SKILL.md`: YAML frontmatter, then Markdown instructions. `scripts/`, `references/` and `assets/` are optional conventions, and other files are allowed.
- `name` (required): 1 to 64 characters of lowercase letters, digits and hyphens; no hyphen at the start or end and no two in a row; equal to the folder name.
- `description` (required): 1 to 1,024 characters, saying what the skill does and when to use it.
- Optional: `license`; `compatibility`, 1 to 500 characters of environment needs; `metadata`, a map of strings to strings; `allowed-tools`, a space-separated string, experimental.
- Body: under 5,000 tokens is recommended, and SKILL.md under 500 lines. Reference files one level deep, with paths relative to the skill folder.
- The reference validator, `skills-ref validate`, accepts only those six keys, so it rejects `disable-model-invocation`. Use `node scripts/skill.mjs check` instead.

**Harnesses.** The owner uses all three.

| | Claude Code | Codex | Pi |
|---|---|---|---|
| Reads skills from | `~/.claude/skills`, the project's `.claude/skills` | `~/.agents/skills`; `.agents/skills` from the working folder up to the repository root; `/etc/codex/skills` | `~/.agents/skills`, `.agents/skills`, `~/.pi/agent/skills`, `.pi/skills` |
| Starting a skill by hand | `/name` at the start of a message | `$name` anywhere in the message | `/skill:name` |
| Text after the name | appended to the skill as `ARGUMENTS:` | the rest of the message | appended to the skill as the request |
| Manual-only switch | `disable-model-invocation: true`; the model's calls are blocked | `allow_implicit_invocation: false` under `policy:` in `agents/openai.yaml`; the frontmatter key is ignored | `disable-model-invocation: true`; the skill is unlisted, but its file can still be read |
| Description in the listing | cut at 1,536 characters, with `when_to_use` | cut at 1,024 characters | not cut |
| After compaction | re-attaches the first 5,000 tokens of each skill, 25,000 in all, newest first | not documented; its prompt says not to carry a skill across turns unless it is named again | not documented; the skill is an ordinary message, so presumably summarised with the rest |

Claude Code alone supports `$ARGUMENTS`, `${CLAUDE_SKILL_DIR}`, shell injection in SKILL.md, `context: fork`, `allowed-tools`, `model` and hooks. All three follow symlinked skill folders.

**Installer.**

- `npx skills add <owner>/<repo> [--skill <name>]` finds every SKILL.md under the repository's `skills/` folder, drafts in `skills/in-progress/` included. It installs each skill flat in the project's `.agents/skills/<name>`, or in `~/.agents/skills/<name>` with `-g`, and links it into the skill folders of the agents chosen. Domain folders are dropped, so links between skills written as repository paths break.
- It parses frontmatter with the `yaml` package and skips a skill whose frontmatter does not parse. Of two skills with the same name in one repository, the first found wins.
- `metadata.internal` set to `"true"` hides a skill unless it is asked for by name.
- `npx skills add <path>` also installs from a local folder, such as this repository before a push.
- `npx skills update` reinstalls changed skills over the installed copies, local edits included. `npx skills check` reports local edits to project installs without changing anything.
- `npx skills find <query>` searches the registry at skills.sh, and `npx skills list` shows what is installed.

# Harness mechanics and portability of Agent Skills (WORK IN PROGRESS - raw notes, rewritten at end)

Sources (local, read-only): Claude Code docs fetched 2026-12-06 (claude_docs/skills.md, sub-agents.md, context-window.md; Last-Modified 2026-12-06 00:53 GMT); Codex repo commit 4a7cc49 (2026-12-06); vercel-labs/skills 71e158f (2026-12-04).
Scratch root: /tmp/claude-0/s/926844472233/scratchpad/harness_mechanics/

## Raw: Claude Code (docs skills.md)
- 1,536-char cap on description+when_to_use per listing entry; configurable `skillListingMaxDescChars`; total budget 1% of context window (`skillListingBudgetFraction`, env SLASH_COMMAND_TOOL_CHAR_BUDGET); overflow drops descriptions of least-used skills first; names always listed.
- disable-model-invocation: true => "Description not in context" (table in "Control who invokes a skill"); also blocks preload into subagents; "If Claude tries when your message doesn't include /deploy as a separate word with no punctuation attached, Claude Code blocks the call."
- `/name` mid-message: "After plain text ... Nothing runs directly. The name counts as your permission for that message".
- Compaction: re-attach most recent invocation of each skill, first 5,000 tokens each, 25,000 total, most recent first (skills.md "Skill content lifecycle"; context-window.md line 72 says "oldest dropped first").
- Unknown frontmatter ignored w/o error in Claude Code; claude.ai/API upload hard-errors on keys outside name, description, license, compatibility, metadata, allowed-tools.
- No mention of `.agents/skills` anywhere in the fetched Claude docs (grep of claude_docs/*.md).
- Subagents: `skills:` frontmatter preloads full content (max 32 names), cannot preload disable-model-invocation skills; without it subagent CAN still discover/invoke project/user/plugin skills via Skill tool (sub-agents.md l.660). Built-in agents don't preload.
## Raw: Codex (codex-rs)
- skills/src/parser.rs: serde struct only has name, description, metadata.short-description => other keys silently ignored; description required non-empty; name defaults to dir name, max 64 chars; frontmatter must start at line 1 with `---`.
- policy in `agents/openai.yaml` (skills/src/metadata.rs): interface, dependencies, policy.allow_implicit_invocation, policy.products. `disable-model-invocation` string occurs nowhere in repo (grep).
- allow_implicit_invocation=false => entry.hidden_from_prompt() (ext/skills/src/provider/host.rs:170); explicit `$name` plain-name mention still selects (selection.rs matches entry.enabled && name==name).
- Roots (ext/skills/src/host_roots.rs): per config layer: project `<.codex>/skills`, user `$CODEX_HOME/skills` (comment: deprecated), `~/.agents/skills`, system cache, `/etc/codex`-layer skills (Admin); repo `.agents/skills` for every dir from cwd up to project root (markers). Discovery depth: loader/mod.rs MAX_SCAN_DEPTH=6, MAX_SKILLS_DIRS_PER_ROOT=2000, 20,000 entries; modes Recursive vs DirectChildren (discovery.rs).
- Budget (render.rs): 2% of context window in tokens (SKILL_METADATA_CONTEXT_WINDOW_PERCENT=2), fallback 8,000 chars; configured max 10,000 tokens; per-description cap 1,024 chars; overflow => descriptions shortened, then removed, warning "Exceeded skills context budget...".
- Prompt text (catalog_prompt.rs): "If the user names a skill (with `$SkillName` or plain text) OR the task clearly matches ... you must use that skill for that turn... Do not carry skills across turns unless re-mentioned." Relative paths resolve against dir of SKILL.md. Selected skill injected as user-role `<skill><name>..</name><path>..</path>contents</skill>` (fragments.rs).

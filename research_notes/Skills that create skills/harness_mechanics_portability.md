# Runtime mechanics of Agent Skills across harnesses (Claude Code, Codex, Pi, `skills` CLI) and portability

State as of 2026-12-06. Where docs and source disagree, source was preferred and is marked.

Sources used (all local, read only, nothing executed):
- CC docs = Claude Code docs fetched 2026-12-06 (`Last-Modified: Sun, 06 Dec 2026 00:53:44 GMT`): `/tmp/claude-0/s/926844472233/scratchpad/harness_mechanics/claude_docs/{skills,sub-agents,context-window,hooks}.md`. Docs only; Claude Code source is not available, so CC claims are documented behaviour, not code-verified.
- Codex = `harness_mechanics/openai_codex` (openai/codex, commit 4a7cc49, 2026-12-06), Rust: `codex-rs/skills/src/*` and `codex-rs/ext/skills/src/*`. Source.
- Pi = `other_coding_agents/pi-mono/repo` (commit 0cee95f, 2026-12-06; coding-agent package 1.8.0): `packages/coding-agent/docs/skills.md`, `src/core/skills.ts`, `src/core/agent-session.ts`, `src/core/package-manager.ts`. Source.
- skills CLI = `harness_mechanics/vercel_skills` (vercel-labs/skills, commit 71e158f, 2026-12-04, package version 1.10.1): `docs/*.md`, `src/skills/discovery.ts`, `src/agents/installer.ts`. Source.
- Gemini CLI = `google_and_microsoft_github/gemini-cli/repo` (8ba1fdb29, 2026-12-04) docs/cli/skills.md. VS Code = `vscode-docs/repo` (9635b8f, 2026-12-04). Cursor and OpenCode = WebSearch summaries only (not opened pages).

---

## 1. Claims from the owner's notes

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | CC truncates description + `when_to_use` at 1,536 chars per listing entry | CONFIRMED (docs). Extra: cap is configurable via `skillListingMaxDescChars`; separate total budget = 1% of context window (`skillListingBudgetFraction`, or `SLASH_COMMAND_TOOL_CHAR_BUDGET`). Names are always listed; on overflow, descriptions of least-used skills are dropped first. | CC skills.md "Frontmatter reference" (description row) and "Skill descriptions are cut short" |
| 2 | CC: `disable-model-invocation: true` skills are not in the model's context at all | CONFIRMED (docs): table says "Description not in context, full skill loads when invoked"; "removes the skill from Claude's context entirely". Caveat: it still costs a `/` menu entry, not model tokens. | CC skills.md "Control who invokes a skill", "Restrict Claude's skill access" |
| 3 | After compaction CC re-attaches the most recent invocation of each skill, first 5,000 tokens each, 25,000 total, newest first | CONFIRMED (docs). Truncation keeps the start of the file. Older skills can be dropped entirely. context-window.md phrases it "oldest dropped first". Also: skill *descriptions* are rebuilt and re-injected after compaction (v2.1.304+). | CC skills.md "Skill content lifecycle"; context-window.md lines 66-81 |
| 4 | `/name` mid-message does not invoke the skill directly in CC | CONFIRMED with nuance: only at the start of the message does CC run it. After plain text, as a separate word, "Nothing runs directly. The name counts as your permission for that message": the model may then run it, judging from wording. For a disable-model-invocation skill the model is blocked unless that permission token is present. | CC skills.md "Where you write the skill's name" |
| 5 | Model cannot invoke a manual-only skill, including from inside another skill | CONFIRMED for CC, as a hard block: "If Claude tries when your message doesn't include `/deploy` as a separate word with no punctuation attached, Claude Code blocks the call." No exception for a call made from within a skill body is documented, so a skill body cannot make the model load a manual-only skill (inference from the rule; not tested). Also blocks preload into subagents and scheduled-task prompts. Not true for Codex/Pi (see section 2): there the flag is either ignored (Codex) or only hides the listing (Pi). | CC skills.md; sub-agents.md l.662 |
| 6 | Subagents start without loaded skills unless preloaded or passed in prompt | PARTLY WRONG. A subagent never sees the parent's invoked skill bodies, and built-in agents preload nothing. But without a `skills:` field a subagent "can still discover and invoke project, user, and plugin skills through the Skill tool" (omit `Skill` from `tools` to stop that). `skills:` preload injects full content (first 32 names), and cannot preload `disable-model-invocation` skills. | sub-agents.md l.306, 660-662, 1136-1144 |
| 7 | Codex and Pi read `.agents/skills`; CC reads `.claude/skills` only | CONFIRMED. Codex: `~/.agents/skills` and `.agents/skills` from cwd up to project root (`host_roots.rs`). Pi: `~/.agents/skills` and ancestor `.agents/skills` up to the git root (`package-manager.ts`, `collectAncestorAgentsSkillDirs`; project dirs require project trust). CC docs list only `.claude/skills` (+ plugins, managed, `--add-dir`, `.claude/commands`); the string `.agents` appears nowhere in the fetched CC docs. | as cited |
| 8 | CC discovers one directory level deep; Pi searches recursively | PARTLY UNVERIFIABLE. Pi CONFIRMED recursive with no depth cap (stops descending below a dir that has `SKILL.md`; skips dot-dirs and `node_modules`; honours .gitignore/.ignore/.fdignore) (`skills.ts` `loadSkillsFromDirInternal`). CC docs only describe `<skills-dir>/<skill-name>/SKILL.md`; they give no depth rule and no recursion statement, so "one level" is consistent with the docs but not stated. Add: Codex recurses to MAX_SCAN_DEPTH=6, 2,000 dirs/root (`loader/mod.rs`); skills CLI walks 3 levels under container dirs. | |
| 9 | Non-spec keys ignored by other harnesses but rejected by claude.ai/API uploads | CONFIRMED for CC, claude.ai/API and Codex/Pi. Upload/`package_skill.py` hard-fails on keys outside `name, description, license, compatibility, metadata, allowed-tools` (error text quoted in CC docs). CC itself ignores unknown keys silently. Codex's serde struct has only `name, description, metadata` so others are ignored. Pi's frontmatter type has an index signature; extras ignored. Exception: a malformed YAML block can matter (see traps). | CC skills.md "Using skill frontmatter outside Claude Code"; `codex-rs/skills/src/parser.rs`; Pi `skills.ts` |
| 10 | Is `disable-model-invocation` honoured by Codex and Pi? | Pi: YES (read in `skills.ts`; skill is filtered out of the system-prompt list; `/skill:name` still works). Codex: NO. The string occurs nowhere in the repo; Codex uses `agents/openai.yaml` `policy.allow_implicit_invocation: false` instead. | Pi `formatSkillsForPrompt`; Codex grep + `metadata.rs` |
| 11 | How a skill tells the agent to load another skill | See section 2.7. Short form: CC: name it and say to invoke it with the Skill tool (impossible if target is manual-only); Codex: mention `$name` (works from user text; for model it is "read the SKILL.md at path"); Pi: read the SKILL.md by path (model has no skill tool). Portable: refer to the skill by name and by relative path to its `SKILL.md`. | |

---

## 2. Matrix

### 2.1 Discovery, locations, precedence

| | Claude Code | Codex | Pi |
|---|---|---|---|
| Project dirs | `.claude/skills/<n>/SKILL.md` in cwd and every parent to repo root; nested `.claude/skills` below cwd load lazily when a file there is read/edited | `.agents/skills` for each dir from cwd up to project root (markers); `.codex/skills` per config layer | `.pi/skills` (project trust required) and `.agents/skills` from cwd up to git root (trust required) |
| User dirs | `~/.claude/skills`, claude.ai-synced `~/.claude/skills/synced/` | `~/.agents/skills`; `$CODEX_HOME/skills` (source comment: "Deprecated"); admin/system layers | `~/.pi/agent/skills`, `~/.agents/skills` |
| Plugin / package | `<plugin>/skills/`, namespaced `/plugin:skill` | plugin roots, namespaced `plugin:name` | Pi packages (npm/git) |
| Other | managed settings, `--add-dir`, `.claude/commands/*.md` (legacy), MCP-server skills | extra roots | `skills` setting paths, `--skill` paths |
| Depth | `<dir>/<name>/SKILL.md`; no depth rule documented | recursive, depth 6, 2,000 dirs, 20,000 entries per root (some roots "DirectChildren") | recursive, unlimited; dir with `SKILL.md` is a leaf |
| Name collision | enterprise > personal > project; project vs nested: both load (`/apps/web:deploy`); plugins namespaced | merged catalog; `$name` plain mention picks the first enabled entry with that name (`selection.rs`) | first discovered wins, warning (`collision` diagnostic); order: user, project, then explicit paths |
| Name vs directory | `name` field optional, defaults to dir; the typed command is `name` (and dir name also works) | name defaults to dir; max 64; **not** required to match | not required to match, no warning |
| Live reload | file watcher on `.claude/skills`; `/reload-skills` | filesystem watch on roots | `/reload` |
| `.agents/skills` | not read | read | read |

Sources: CC skills.md "Choose where skills load", "Resolve skills that share a name"; Codex `host_roots.rs`, `loader/discovery.rs`, `loader/mod.rs`; Pi `skills.ts`, `package-manager.ts`, docs/skills.md.

### 2.2 Listing, budgets, truncation

| | Claude Code | Codex | Pi |
|---|---|---|---|
| In context at start | names + descriptions (+`when_to_use`) of model-invocable skills | name + description + path for skills with `prompt_visible` | XML `<available_skills>` with name, description, location per non-disabled skill, in the system prompt |
| Manual-only skill | not listed at all | `policy.allow_implicit_invocation:false` => `hidden_from_prompt()` (not listed) | `disable-model-invocation: true` => excluded from list |
| Per-entry cap | 1,536 chars (desc + when_to_use) | 1,024 chars per description in the catalog (`MAX_CATALOG_SKILL_DESCRIPTION_CHARS`) | spec limit 1,024 -> only a warning; skill still loads |
| Total budget | 1% of context window (chars), raisable | 2% of context window in tokens, fallback 8,000 chars, configured max 10,000 tokens | none found: every visible skill is listed |
| Overflow | least-used skills lose descriptions first; names kept; debug-log warning | descriptions shortened then dropped; warning "Exceeded skills context budget..." | no truncation (so cost grows linearly) |

Sources: CC skills.md; Codex `ext/skills/src/render.rs` consts, `provider/host.rs:170`; Pi `skills.ts` `formatSkillsForPrompt`.

### 2.3 Invocation

| | Claude Code | Codex | Pi |
|---|---|---|---|
| Model activates | Skill tool | model reads `SKILL.md` at listed path; prompt says "must use that skill" when name mentioned or task matches (`catalog_prompt.rs`) | model reads `SKILL.md` with `read` (no skill tool) |
| User explicit | `/name args` at message start (also stack up to 6 at the terminal prompt); `/name` elsewhere = permission only | `$name` anywhere in the text (also `[$name](path)` links; `UserInput::Skill`) | `/skill:name args`, only when text starts with `/skill:` |
| Manual-only field | `disable-model-invocation: true` | `agents/openai.yaml`: `policy: {allow_implicit_invocation: false}` | `disable-model-invocation: true` |
| Hidden from user instead | `user-invocable: false` (hides from `/`, model only) | none found | none; `enableSkillCommands` setting only toggles menu |
| Explicit call of a "hidden" skill | works at message start | works; `$name` selects any enabled entry, hidden or not (`selection.rs`) | works (lookup over all skills) |
| What enters context on explicit call | rendered body as one message | user-role `<skill><name>..</name><path>..</path>contents</skill>` (`fragments.rs`) | `<skill name=.. location=..>References are relative to <baseDir>.\n\n<body without frontmatter></skill>` then args appended after (`agent-session.ts` `_expandSkillCommand`) |
| Hard enforcement | Yes: model call blocked | No: only de-listing. Model can still read the file if it knows the path | No: only de-listing; same |

**What a skill needs to be manual-only in all three:** `disable-model-invocation: true` in `SKILL.md` frontmatter (CC, Pi) PLUS `agents/openai.yaml` containing `policy:\n  allow_implicit_invocation: false` (Codex). Neither file replaces the other. Unknown keys are ignored in all three, so both can coexist. Without the yaml file Codex lists the skill and tells the model to use it when the description matches. Note `agents/openai.yaml` is a per-skill file; it is ignored by CC and Pi.

Unknown frontmatter: CC ignores silently (docs); Codex ignores (serde, no `deny_unknown_fields`); Pi ignores. Rejection happens only in claude.ai/API uploads and `package_skill.py`.

### 2.4 Arguments and body-level features

| Feature | Claude Code | Codex | Pi |
|---|---|---|---|
| Text after the name | `$ARGUMENTS`, `$ARGUMENTS[N]`, `$N`, named `$name` via `arguments:`; if no placeholder, appended as `ARGUMENTS: <value>`; shell-style quoting | no argument mechanism found; text is the rest of the user message, skill body is injected separately | appended after the `</skill>` block as plain text; no placeholders |
| `argument-hint` | autocomplete hint | not read | not read |
| Dir variable | `${CLAUDE_SKILL_DIR}` (also `${CLAUDE_PROJECT_DIR}`, `${CLAUDE_SESSION_ID}`, `${CLAUDE_EFFORT}`, plugin vars) substituted in body and in `allowed-tools` | none; body path tells model the SKILL.md path; relative paths resolve against that dir (prompt text) | none; wrapper says "References are relative to <baseDir>" |
| Shell injection | `` !`cmd` `` and ```` ```! ```` blocks run before the model sees the body; failed command aborts the invocation; `disableSkillShellExecution` setting | none | none |
| No-argument detection | Indexed `$1` stays literal; named `$x` becomes empty; `$ARGUMENTS` expands empty; the "ARGUMENTS:" suffix is only appended when args exist. So a body cannot branch in code, but can say "if no argument was given" and the model sees either no argument text or a literal `$1`. | model sees only whether text follows | model sees only whether text follows the block |

Sources: CC skills.md "Available string substitutions", "Pass arguments", "Inject dynamic context"; Codex `fragments.rs`, `selection.rs`; Pi `agent-session.ts`.

### 2.5 Bundled files, scripts, tools

| | Claude Code | Codex | Pi |
|---|---|---|---|
| How model learns the skill dir | `${CLAUDE_SKILL_DIR}` substitution; docs do not state a "base directory" line (no hit in fetched docs) | path in catalog entry; prompt: relative paths resolve against dir containing SKILL.md | location in list + "Resolve relative paths against the skill's directory" |
| Script cwd | session shell cwd (moves with `cd`); injected commands run there too: use `${CLAUDE_SKILL_DIR}` | session cwd (not specified in source read) | session cwd |
| `allowed-tools` | honoured: pre-approves listed tools for the turn; Bash rules support `${CLAUDE_SKILL_DIR}`; also `disallowed-tools` | ignored (not in parser). skills CLI compat table says Codex "Yes": contradicted by source | "parsed but ignored by Pi" (Pi docs) |
| Other deps | - | `agents/openai.yaml` `dependencies.tools` (MCP), `interface` | - |

### 2.6 Execution context, retention

| | Claude Code | Codex | Pi |
|---|---|---|---|
| Fork/subagent | `context: fork`, `agent:`, `background:` (forked skill gets only its body as task, no history) | none | none |
| `model`, `effort`, `hooks`, `paths`, `shell`, `disallowed-tools` | CC-only (hooks may be locked by managed settings; MCP-sourced skills ignore them) | none | none |
| Retention over turns | rendered body stays as one message; identical re-invoke adds a "already loaded" note; no re-read | body is a normal user-role fragment; prompt says "Do not carry skills across turns unless re-mentioned" | normal user message |
| After compaction | re-attached: 5,000 tokens/skill, 25,000 total, newest first | catalog "starts a fresh listing and budget" (`catalog_delta.rs`); no code found that re-attaches selected bodies: UNVERIFIED | no skill-specific handling found in `src/core/compaction`: body is summarised like any message (inference) |

Implication: with a long orchestrating body, CC keeps at most the first 5,000 tokens after compaction, so put the load-bearing steps first; in Codex and Pi nothing guarantees survival. A thin `SKILL.md` that says "read `steps/NN.md` now" at each stage is the only pattern that works everywhere, because the model re-reads files on demand (judgement, based on the retention facts above).

### 2.7 Loading another skill from a skill body

- CC: say "invoke the `<name>` skill" (Skill tool). Blocked if the target has `disable-model-invocation: true` and the user did not type it. `/name` text in a skill body is not a user message, so it does not count (inference).
- Codex: `$name` is extracted from user input (`extract_tool_mentions` over `UserInput::Text`), not from skill bodies; so a body should say "read `<relative path>/SKILL.md`" or ask the user. Inference.
- Pi: no skill tool; `/skill:` only expands at the start of user input. Body must say to read the file.
- Portable form: reference by name for humans plus a relative path to `SKILL.md`. Relative paths across sibling skills (`../other/SKILL.md`) work only if the installer keeps the same sibling layout (see 3.3: installed flat under `.agents/skills/<name>`, so `../<name>/SKILL.md` holds for installed copies; the domain folder is dropped).

### 2.8 Other harnesses (lighter evidence)

| Harness | Evidence | Finding |
|---|---|---|
| Gemini CLI | docs/cli/skills.md @8ba1fdb29 | Name+description injected in system prompt; model calls `activate_skill`, user sees a consent prompt, body + folder tree added to history, skill dir added to allowed paths. Dirs: `~/.gemini/skills` or `~/.agents/skills` (user), `.gemini/skills` or `.agents/skills` (workspace); precedence workspace > user > extension > built-in, `.agents` beats `.gemini` within tier. `/skills enable/disable/reload`. No `disable-model-invocation` in core source (grep). |
| VS Code Copilot | vscode-docs `agent-skills-reference.md` @9635b8f | Honours `disable-model-invocation`, `user-invocable`, `argument-hint` (slash command in chat). Reads `.github/skills`, `.claude/skills`, `.agents/skills` (local sessions) and personal `~/.copilot/skills`, `~/.claude/skills`, `~/.agents/skills`. |
| Cursor | WebSearch summary of cursor.com/docs/skills and a forum thread (pages not opened) | Docs say `disable-model-invocation: true` makes a skill a slash-command only; `.agents/skills/` listed. Forum bug report (Cursor 3.12.17) says the flag was ignored under `.agents/skills/`; status unconfirmed. |
| OpenCode | WebSearch summary of opencode.ai/docs/skills (pages not opened) | Native `skill` tool; `.opencode/skills`, `~/.config/opencode/skills`, also `.claude/skills` and `.agents/skills`; control through `permission.skill` patterns (deny hides skill) rather than frontmatter. Doc versions disagree on `name` vs `id`. |

---

## 3. The `skills` installer CLI (vercel-labs/skills 1.10.1, 71e158f)

### 3.1 Finding skills in a repo
- Yes it finds `skills/<domain>/<name>/SKILL.md`: `skills/` is a priority container walked 3 levels deep (`DEFAULT_SKILL_CONTAINER_DEPTH = 3`), so category/category/name also works. A `SKILL.md` at a shallower level shadows deeper ones; descent stops below a found skill. Other containers: repo root (depth 1), `skills/.curated|.experimental|.system`, every agent's project dir (`.claude/skills`, `.agents/skills`, ...), `skills.sh.json` `paths`, `.claude-plugin/marketplace.json` / `plugin.json` declared paths. If nothing is found, recursive search to depth 5 (skips node_modules, .git, dist, build, __pycache__); `--full-depth` forces it. Source: `src/skills/discovery.ts`, `docs/creating-skills.md`.
- Frontmatter required: `name` and `description`, both strings, non-empty after sanitising; otherwise the skill is skipped with a warning. Nothing else is required or read except `metadata`. YAML parse errors skip the skill. The directory name is not compared with `name`.
- Duplicate names: first found wins and later ones are silently skipped (`seenNames`), so names must be unique across domains (owner's rule is right).
- `metadata.internal: true` (also `"true"`/`"1"`) hides the skill from discovery unless `INSTALL_INTERNAL_SKILLS=1`, or the user names it explicitly (`includeInternal`); globs do not opt in.
- The CLI does not read `disable-model-invocation` or any harness-specific key; it copies the whole skill directory.

### 3.2 Installing
- Default mode "symlink": copy to canonical `.agents/skills/<sanitised name>` (project) or a global equivalent, then symlink each selected agent's dir to it; `--copy` copies per agent; internal `link` mode symlinks to the source. Folder name = `sanitizeName(frontmatter name)` (lowercase; non-`[a-z0-9._]` runs become `-`). So domain folders are flattened away. (`installer.ts` `resolveInstallTarget`.)
- Agent dirs (docs/agents.md): Claude Code `.claude/skills/` (global `~/.claude/skills/`); Codex, Pi, Cline, Warp, Zed, Kimi and others `.agents/skills/` (global `~/.agents/skills/`); Cursor, Gemini CLI, Copilot, OpenCode, Amp project `.agents/skills/` with their own global dirs. 70+ agents listed ("75 more" in README). "Universal" agents use the canonical dir directly, so no extra symlink.
- Consequence for the owner: `npx skills add owner/repo -a claude-code -a codex -a pi` yields one real copy in `.agents/skills/<name>` and a symlink `.claude/skills/<name>` for CC; Codex and Pi read the canonical directly.
- Lock: project `skills-lock.json` (version 2, per-skill `computedHash` SHA-256 over installed files, git `commit`); global `~/.agents/.skill-lock.json`. `npx skills install` restores, `check` and `update [names]` refresh (`--discover` adds new skills, `--prune` removes deleted ones). `--rename` handles collisions. Installs do not preserve edits made locally (update overwrites).
- A security audit via skills.sh runs unless `--bypass-audit`; telemetry off with `DISABLE_TELEMETRY=1`.
- Discrepancy: `docs/agents.md` compatibility table says Codex supports `allowed-tools`; Codex source does not read it. Table also says `context: fork` and hooks are CC-only (consistent with the docs read).

---

## 4. Portable subset (behaves the same in CC, Codex, Pi)

Frontmatter: `name` (equal to directory name, lowercase letters/digits/hyphens, 64 max, no consecutive hyphens), `description` (non-empty, at most 1,024 chars, no `<` `>`, single line preferably; Codex requires it, Pi skips the skill without it, CC falls back to first body line), optional `license`, `compatibility`, `metadata` (string values; Codex reads `metadata.short-description`). For manual-only: `disable-model-invocation: true` plus `agents/openai.yaml` with `policy.allow_implicit_invocation: false`.
Body: plain Markdown instructions; relative file references written as `references/x.md` relative to the skill dir (all three tell the model the base); scripts invoked as "relative to this skill's directory"; file-read-on-demand step files; important instructions at the top (CC truncates to 5,000 tokens after compaction); treat typed text after the name as free-form user request that the model must read from the conversation, not from a placeholder.
User entry: differs by harness: `/name`, `$name`, `/skill:name`. Document all three in the README, not in the skill.

## 5. Traps (silent no-ops or divergences)

1. `disable-model-invocation` is a no-op in Codex (needs `agents/openai.yaml`) and only de-lists in Pi; only CC hard-blocks. In Codex and Pi a model that knows the path can still read the file.
2. `$ARGUMENTS`, `$0`, `argument-hint`, `${CLAUDE_SKILL_DIR}`, `` !`cmd` `` are CC only. In Codex/Pi they reach the model as literal text (inference: no substitution code found in either). A body using `$ARGUMENTS` must not depend on it elsewhere. Also CC appends `ARGUMENTS: ...` only when no placeholder exists.
3. `allowed-tools` works only in CC (Pi parses and ignores; Codex ignores); the skills CLI table claiming Codex support is contradicted by source. `context: fork`, `agent`, `model`, `effort`, `hooks`, `paths`, `shell`, `disallowed-tools`, `user-invocable` do nothing outside CC (and `user-invocable` has no Codex/Pi equivalent).
4. CC unknown keys are ignored silently, but uploading to claude.ai/API with any key outside the six spec keys fails hard.
5. CC `/name` mid-sentence does not run the skill; Pi requires text to begin with `/skill:`; Codex `$name` works anywhere. In CC a manual-only skill named mid-sentence is only permitted, not run.
6. Pi accepts over-long names/descriptions with a warning; Codex rejects name >64 and empty description; skills CLI requires both fields as strings (YAML numbers/booleans skip the skill). Codex has a repair step for unquoted `: ` in values, CC and Pi do not document one: quote descriptions that contain colons. CC with malformed YAML loads the body with no metadata (the skill still runs via `/name` but cannot be matched).
7. CC reads only `.claude/skills/<name>/SKILL.md`, so the repo layout `skills/<domain>/<name>/` is never read in place by any harness except Pi/Codex if pointed at it; it only works via `npx skills add`, which flattens it. Relative links from one skill to a sibling by domain path break after install.
8. Names must be unique across domains: skills CLI keeps the first and silently skips the rest; Pi keeps first with a warning; CC resolves by scope.
9. Budgets: CC 1% / 1,536 chars, Codex 2% tokens / 1,024-char descriptions; Pi none. Manual-only skills cost nothing in the model's context in all three.
10. Codex "Do not carry skills across turns unless re-mentioned": a long orchestrating body is not guaranteed to survive; in CC it survives compaction only for its first 5,000 tokens.
11. CC subagents can still discover skills via the Skill tool unless `Skill` is removed from tools; they cannot preload manual-only skills.
12. A skill-level `.claude-plugin` or plugin namespacing changes names (`/plugin:skill`, Codex `plugin:name`).

---

## Not found / unverified
- Claude Code source: all CC behaviour is from docs. Discovery depth in `.claude/skills` is not documented. Whether CC tells the model the skill's directory (a "base directory" line) is not documented in the fetched pages.
- Codex: how arguments after `$name` are handled beyond "the full text stays the user message" (no argument parsing found); the script working directory; whether selected skill bodies survive compaction; Codex user-facing docs (developers.openai.com/codex/skills) were not fetched (host blocked).
- Pi: compaction treatment of skill blocks inferred from absence of skill-specific code.
- Cursor and OpenCode rows come from search summaries only.
- Gemini CLI user-invocation syntax for skills not checked.

# Coordinator checks and merged coverage matrix (2026-12-06)

This file was written by the research coordinator, not by a researcher. It holds: (1) checks the coordinator ran itself against the local source clones; (2) GitHub star counts read on 2026-12-06; (3) two claims from the owner's notes that no researcher covered; (4) a short profile of one widely installed skill that no researcher opened; (5) the feature coverage tables from all the notes files merged into one table, with counts per origin group; and (6) known weaknesses of the notes. Where this file and a researcher's notes disagree, the item is flagged here.

## 1. Source-level spot checks (run by the coordinator)

These re-test the claims in `harness_mechanics_portability.md` that the owner's design depends on most. All held.

| Claim | Where checked | Result |
|---|---|---|
| Codex does not read `disable-model-invocation` from SKILL.md | `grep -rIl` for `disable-model-invocation` and `disable_model_invocation` over every `.rs`, `.md`, `.toml` and `.yaml` file in openai/codex at `4a7cc49` (2026-12-06) | Confirmed: zero hits |
| Codex's switch for model invocation is `policy.allow_implicit_invocation` in `agents/openai.yaml`, default on | `codex-rs/skills/src/model.rs`: `allows_implicit_invocation()` returns `policy.allow_implicit_invocation` or `true` when unset. `codex-rs/skills/src/metadata.rs:26`: "Parses `agents/openai.yaml`". `codex-rs/ext/skills/src/loader/mod.rs:23`: `SKILLS_METADATA_FILENAME = "openai.yaml"` | Confirmed |
| Pi honours `disable-model-invocation` by leaving the skill out of the prompt's skill list | pi-mono at `0cee95f` (2026-12-06), `packages/coding-agent/src/core/skills.ts:341`: `disableModelInvocation: frontmatter["disable-model-invocation"] === true`; line 365: `const visibleSkills = skills.filter((s) => !s.disableModelInvocation);`; a test asserts "should exclude skills with disableModelInvocation from prompt" | Confirmed |
| The spec's reference validator rejects any frontmatter key outside the six spec fields | agentskills/agentskills at `83021e2` (2026-11-04), `skills-ref/src/skills_ref/validator.py`: `ALLOWED_FIELDS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}`; error text "Unexpected fields in frontmatter: … Only [...] are allowed." | Confirmed. Consequence: every skill in the owner's repository that sets `disable-model-invocation: true` fails `skills-ref validate` as shipped, although the owner's notes say to validate with that tool |
| Claude Code truncates `description` plus `when_to_use` at 1,536 characters in the listing | Claude Code docs fetched 2026-12-06, `skills.md` lines 427 to 428 | Confirmed |
| After compaction Claude Code re-attaches each invoked skill up to its first 5,000 tokens, 25,000 tokens in total, newest first | `skills.md` line 640; `context-window.md` line 72 ("oldest dropped first"). Line 77 of `context-window.md`: only up to five recently modified files are re-read after compaction, and a file over 5,000 tokens returns as a path reference only | Confirmed |
| A manual-only skill is not given to the model in Claude Code | `skills.md` line 77: "If you've stopped Claude from invoking it, for example with `disable-model-invocation: true`, Claude doesn't get the instruction"; line 588: "Claude can't invoke the skill on its own" | Confirmed |
| Claude Code's docs never mention `.agents/skills` | `grep` for `.agents/` in `skills.md` and `claude-directory.md` | Confirmed: zero hits |
| The `skills` installer walks nested folders, drops later skills that repeat a name, and hides skills marked internal | vercel-labs/skills at `71e158f` (2026-12-04), `src/skills/discovery.ts`: `findSkillDirs(dir, depth = 0, maxDepth = 5)`; a `seenNames` set skips repeated names unless `includeDuplicateNames` is set; `metadata.internal` is hidden unless `INSTALL_INTERNAL_SKILLS=1` | Confirmed at the level of these lines; the full control flow was not traced |

Checks added while verifying the report (same clones, same day):

| Claim | Where checked | Result |
|---|---|---|
| Codex tells the model not to keep a skill active across turns | openai/codex at `4a7cc49`, `codex-rs/ext/skills/src/catalog_prompt.rs`, the "Trigger rules" line of the skills usage prompt: "If the user names a skill (with `$SkillName` or plain text) OR the task clearly matches a skill's description shown above, you must use that skill for that turn. Multiple mentions mean use them all. Do not carry skills across turns unless re-mentioned." | Confirmed as prompt text. How the model behaves over a multi-turn workflow was not observed |
| Codex discourages following reference files that `SKILL.md` does not link directly | Same file, "Context hygiene": "Avoid deep reference-chasing: prefer opening only files directly linked from `SKILL.md` unless you're blocked." Also: "Progressive disclosure applies to selecting relevant files, not partially reading a selected instruction file." | Confirmed as prompt text. No researcher's notes carry these two lines |
| Codex tells the main agent to read skill instructions itself | Same file, step 3 of "How to use a skill": "The main agent must read each required instruction or reference file itself before acting on it. Do not delegate reading, summarizing, or interpreting skill instructions to a subagent. Subagents may still perform task work when the selected skill allows it." | Confirmed as prompt text. No researcher's notes carry it |
| A subagent in Claude Code can still reach skills it was not preloaded with | Claude Code docs fetched 2026-12-06, `sub-agents.md` line 660: "This field controls which skills are preloaded, not which skills the subagent can access: without it, the subagent can still discover and invoke project, user, and plugin skills through the Skill tool during execution." | Confirmed. The owner's note on subagents is right about what a subagent starts with and incomplete about what it can reach |
| The installer accepts a string for the internal flag | vercel-labs/skills at `71e158f`, `src/skills/discovery.ts`, `isInternalSkill`: `internal === true \|\| internal === 'true' \|\| internal === '1'`, with the comment "the Agent Skills spec types metadata values as strings, so spec-compliant skills spell the flag as a string". An internal skill is skipped unless `INSTALL_INTERNAL_SKILLS=1` is set or the caller passes `includeInternal` ("e.g., when user explicitly requests a skill") | Confirmed |
| The rationalisations pattern predates addyosmani/agent-skills | obra/superpowers, first version of `skills/writing-skills/SKILL.md` (`9c9547c`, 2025-10-16) already has the headings "Common Rationalizations for Skipping Testing" and "Bulletproofing Skills Against Rationalization", and the sentence "Skills that enforce discipline (like TDD) need to resist rationalization." | Confirmed |

One further item from the same docs page that the notes may not carry: `skills.md` line 363 says a skill can also be made manual-only from settings, without editing its file, by setting `"user-invocable-only"` for it under `skillOverrides`. That gives the owner a way to make an installed third-party skill manual-only in Claude Code without forking it.

## 2. GitHub stars and forks, as displayed on each repository page on 2026-12-06

Fetched by the coordinator through the page-fetch tool. All nine pages returned normally with no redirect.

| Repository | Stars | Forks | Note |
|---|---|---|---|
| mattpocock/skills | 341.1k | 29.0k | |
| obra/superpowers | 333.8k | 29.9k | |
| anthropics/skills | 205.1k | 24.0k | |
| addyosmani/agent-skills | 123.0k | 12.8k | |
| vercel-labs/skills | 42.6k | 3.8k | |
| openai/skills | 29.3k | 2.1k | README says the repository is deprecated in favour of openai/plugins |
| agentskills/agentskills | 27.9k | 2.1k | |
| EveryInc/compound-engineering-plugin | 26.4k | 2.1k | |
| getsentry/skills | 1.2k | 75 | |

Stars measure the repository, not the skill-creating skill inside it. Install counts for individual skills are in `community_long_tail.md` and come from a third-party snapshot of skills.sh, which could not be read directly.

## 3. Two claims from the owner's notes that no researcher covered

- **Skill∞ (arXiv 2610.35434).** A web search (summary only; arxiv.org is blocked here) confirms the title "Skill∞: Recursive Self-Improvement for Agent Skill Optimization" and the headline result: 60.7% on 83 SkillsBench tasks, against 56.4% for human-curated skills and 54.5% for SkillEvolver, scored as the pass rate over five trials per task. The owner's notes give 84 tasks (that is SkillsBench's full size; this paper reports 83) and add 45.5% for no skill and 42.9% for self-generated skills. Those two figures did not appear in any search result and remain unverified. This agrees with `evidence_and_critiques.md`.
- **TOON.** The owner's notes link `github.com/chaindead/toon`. A web search (summary only) shows the canonical project lives in the `toon-format` organisation: the specification at `toon-format/spec` (a working draft, version 3.x) and the reference implementation at `toon-format/toon`. `chaindead/toon` exists but is one of several third-party repositories of the same name. The claim in the notes about when TOON saves tokens was not tested.

## 4. One specimen no researcher profiled: `lark-skill-maker`

The long-tail notes rank `lark-skill-maker` second among skill-creating skills by skills.sh installs (964k, of which 496k under `larksuite/cli`; figures from a third-party snapshot, not read from skills.sh) but did not open it. The coordinator fetched it on 2026-12-06 from `https://raw.githubusercontent.com/larksuite/cli/main/skills/lark-skill-maker/SKILL.md` (HTTP 200).

- **Identity:** `lark-skill-maker`, in `larksuite/cli` (the command-line tool for Lark/Feishu), path `skills/lark-skill-maker/SKILL.md`. Written in Chinese. Licence and commit history not checked.
- **Lineage:** independent; none of Anthropic's marker phrases.
- **Frontmatter (verbatim):** `name: lark-skill-maker`; `version: 1.0.0`; `description: "创建 lark-cli 的自定义 Skill。当用户需要把飞书 API 操作封装成可复用的 Skill（包装原子 API 或编排多步流程）时使用。"` (in English: "Create a custom Skill for lark-cli. Use when the user needs to wrap Feishu API operations into a reusable Skill, either wrapping a single API or orchestrating a multi-step flow."); `metadata: requires: bins: ["lark-cli"]`. Note that `version` is not a spec field and `metadata.requires` is a nested map, so the spec's reference validator would reject this frontmatter.
- **Size:** 85 lines, one file.
- **Outline:** Skill Maker; CLI core capabilities; Research the API; SKILL.md template; Key principles.
- **What it is:** a narrow generator for one kind of skill: a SKILL.md that teaches an agent to drive the vendor's CLI. Its one-line definition (translated): "Skill = one `SKILL.md` that teaches the AI to complete a task with CLI commands."
- **Process:** (1) research which API calls, parameters and permission scopes are needed, using the CLI's own help and schema commands, in a stated order of preference (shortcut, then registered API, then raw API call); (2) fill in a fixed template (frontmatter; a prerequisite line that says to read a shared skill first; a Commands section; a Permissions table of operation and required scope); (3) save to `skills/lark-<name>/SKILL.md`.
- **Key principles (translated, complete):** "description decides triggering: include functional keywords plus 'use when the user needs…'"; "authentication: state the required scopes"; "safety: confirm the user's intent before write operations and suggest `--dry-run` to preview"; "orchestration: state how data passes between steps, how to roll back on failure, and which steps can run in parallel".
- **What it lacks:** no interview, no testing, no validation, no size or style rules, no search for existing skills, no creation from the conversation.
- **Why the install count is high (coordinator's inference, unverified):** it ships inside the vendor CLI's skill bundle, so its installs likely track installs of the bundle and not people choosing a skill creator.

| Code | LARK |
|---|---|
| F01 | P |
| F02 | N |
| F03 | Y |
| F04 | P |
| F05 | N |
| F06 | N |
| F07 | N |
| F08 | N |
| F09 | N |
| F10 | N |
| F11 | N |
| F12 | N |
| F13 | N |
| F14 | P |
| F15 | Y |
| F16 | N |
| F17 | P |
| F18 | N |
| F19 | N |
| F20 | N |
| F21 | P |
| F22 | N |
| F23 | N |
| F24 | N |
| F25 | N |
| F26 | N |
| F27 | N |
| F28 | N |
| F29 | N |
| F30 | N |
| F31 | P |
| F32 | N |
| F33 | N |
| F34 | N |
| F35 | P |
| F36 | N |
| F37 | N |

## 5. Merged coverage matrix

Each researcher coded the skills they profiled against the same 37 features (Y yes, P partial, N no). The coordinator merged those tables with a script and assigned every specimen an origin group and a status from the lineage statement in its card. The groups:

- **anthropic**: Anthropic's own `skill-creator`.
- **copy**: a verbatim or near-verbatim copy or port of one version of it.
- **derived**: built on Anthropic's text with substantial changes.
- **independent**: text not derived from Anthropic's `skill-creator` (some reuse its scripts, and most draw on the same spec and official docs).
- **non-creator**: a reviewer, scanner, rules file, documentation page or plugin scaffolder that was profiled for comparison.
- **duplicate**: a second card for a specimen already counted.

Status is **current** or **historical** (deleted, retired, deprecated or superseded). The group and status assignments are the coordinator's reading of the cards and can be checked against them.

### 5.1 Specimens and how each was classified

| # | Notes file | Column | Specimen | Group | Status |
|---|---|---|---|---|---|
| 1 | agent_platforms_and_self_authoring | OC | OpenClaw skill-creator (own 42-line text; reuses Anthropic's scripts) | independent | current |
| 2 | agent_platforms_and_self_authoring | LC | Letta Code creating-skills (close adaptation of Anthropic's Oct 2025 text) | derived | current |
| 3 | agent_platforms_and_self_authoring | LD | letta-ai/skills skill-development (own text; reuses Anthropic's scripts) | independent | current |
| 4 | agent_platforms_and_self_authoring | DA | LangChain Deep Agents skill-creator (Anthropic-derived) | derived | current |
| 5 | agent_platforms_and_self_authoring | RM | LangChain Deep Agents remember (conversation to memory or skill) | independent | current |
| 6 | anthropic_skill_creator | ORIG | Anthropic skill-creator, first version (2025-10-15) | anthropic | historical |
| 7 | anthropic_skill_creator | CURR | Anthropic skill-creator, current (text of 2026-03-06) | anthropic | current |
| 8 | anthropic_skill_creator | PD | Anthropic plugin-dev skill-development (fork of the first version) | derived | current |
| 9 | anthropic_skill_creator | SR | Anthropic plugin-dev skill-reviewer agent (a reviewer) | non-creator | current |
| 10 | community_flagships | PW | mattpocock write-a-skill (deleted 2026-06-17) | independent | historical |
| 11 | community_flagships | PF | mattpocock writing-for-agents (current) | independent | current |
| 12 | community_flagships | SP | superpowers writing-skills | independent | current |
| 13 | community_flagships | TC | TACHES create-agent-skills (untouched since 2025-11-23) | independent | current |
| 14 | community_flagships | EV | Every create-agent-skills, last version (Anthropic-aligned rewrite; deleted 2026-03-21) | derived | historical |
| 15 | community_flagships | ES | Every ce-skill-work (repo-local, 2026-08-15) | independent | current |
| 16 | community_flagships | SW | Sentry skill-writer (adapted from Anthropic's and OpenAI's creators, heavily extended) | derived | current |
| 17 | community_flagships | SS | Sentry skill-scanner (security audit) | non-creator | current |
| 18 | community_flagships | AD | addyosmani skill-anatomy doc and CONTRIBUTING (docs, not a skill) | non-creator | current |
| 19 | community_long_tail | A | FrancyJGLisboa agent-skill-creator | independent | current |
| 20 | community_long_tail | B | daymade skill-creator (substantial extension of Anthropic's) | derived | current |
| 21 | community_long_tail | C | tripleyak SkillForge v6 | independent | current |
| 22 | community_long_tail | D | tech-leads-club skill-architect | independent | current |
| 23 | community_long_tail | E | metaskills skill-builder (untouched since 2025-12-22) | independent | current |
| 24 | community_long_tail | F | alirezarezvani claude-code-skill-factory (untouched since 2025-11-12) | independent | current |
| 25 | community_long_tail | G | Skill_Seekers wrapper skills (documentation-to-skill generator) | independent | current |
| 26 | community_long_tail | H | antfu/skills AGENTS.md convention (not a skill) | non-creator | current |
| 27 | google_and_microsoft_github | GEM | Gemini CLI skill-creator (near-verbatim port of Anthropic's 2025-12-01 text) | copy | current |
| 28 | google_and_microsoft_github | EXT | Gemini CLI skill-extraction agent (autonomous; prompt) | independent | current |
| 29 | google_and_microsoft_github | VSC | VS Code /create-skill prompt plus agent-customization skill | independent | current |
| 30 | google_and_microsoft_github | MSC | awesome-copilot microsoft-skill-creator | independent | current |
| 31 | google_and_microsoft_github | MKT | awesome-copilot make-skill-template (removed 2026-05-19) | independent | historical |
| 32 | google_and_microsoft_github | GSC | awesome-copilot gem-skill-creator (subagent; principles paraphrase Anthropic's) | independent | current |
| 33 | google_and_microsoft_github | AGR | awesome-copilot agent-skills.instructions.md (rules file) | non-creator | current |
| 34 | google_and_microsoft_github | MSS | microsoft/skills skill-creator (Anthropic-derived, heavily extended) | derived | current |
| 35 | openai_and_cursor | OpenAI skill-creator, current (codex 93f105d) | OpenAI Codex skill-creator, current (rewritten 2026-08-13 from an Anthropic copy) | derived | current |
| 36 | openai_and_cursor | OpenAI skill-creator, openai/skills (4ab6e0f) | OpenAI skill-creator in openai/skills (Anthropic copy; repository deprecated 2026-06-22) | copy | historical |
| 37 | openai_and_cursor | OpenAI plugin-creator | OpenAI plugin-creator (scaffolds plugins, not skills) | non-creator | current |
| 38 | openai_and_cursor | Cursor create-skill (copy) | Cursor create-skill (unofficial copy of the built-in; follows Anthropic's best-practices page) | independent | current |
| 39 | other_coding_agents | KimiCLI | Moonshot Kimi CLI skill-creator (Anthropic's Nov 2025 text with Claude replaced by Kimi) | copy | current |
| 40 | other_coding_agents | Vibe | Mistral Vibe skill-creator | independent | current |
| 41 | other_coding_agents | Qwen | Qwen Code skill-creator (Anthropic-derived, trimmed) | derived | current |
| 42 | other_coding_agents | Zed | Zed create-skill (built-in; rules from the open spec) | independent | current |
| 43 | other_coding_agents | Factory | Factory Droid skill-creation | independent | current |
| 44 | other_coding_agents | Kiro | Kiro power-builder create-plugin (builds plugins that contain skills) | independent | current |
| 45 | workflow_skill_builders | DWS | Trail of Bits designing-workflow-skills (removed 2026-07-31) | independent | historical |
| 46 | workflow_skill_builders | BWB | BMAD bmad-workflow-builder v2.2.2 (retired 2026-11-17) | independent | historical |
| 47 | workflow_skill_builders | TOOL | BMAD bmad-toolsmith (2026-12-03) | independent | current |
| 48 | workflow_skill_builders | CAS | TACHES create-agent-skills (same skill as the flagships column TC) | duplicate | current |
| 49 | workflow_skill_builders | PDC | Anthropic plugin-dev command-development (legacy since 2026-03-17) | independent | historical |
| 50 | lark_card | LARK | Lark lark-skill-maker (vendor generator for CLI-wrapping skills; profiled by the coordinator) | independent | current |

### 5.2 Set sizes

- **all** (50 specimens): All columns as profiled.
- **creators** (43 specimens): All creators (reviewers, scanners, finders, rules files and duplicates removed).
- **current** (35 specimens): Current creators only (historical, removed, retired and legacy ones also removed).
- **family** (11 specimens): Current creators that are Anthropic's own text, a copy of it, or derived from it.
- **independent** (24 specimens): Current creators written independently of Anthropic's text.

### 5.3 Counts per feature (Y = yes, P = partial; the rest are N)

| Code | Feature | all Y / P | creators Y / P | current Y / P | family Y / P | independent Y / P | independent Y+P share |
|---|---|---|---|---|---|---|---|
| F01 | explains the anatomy of a skill | 35 / 10 | 32 / 8 | 25 / 7 | 11 / 0 | 14 / 7 | 88% |
| F02 | hard frontmatter rules (name and description limits) | 23 / 16 | 21 / 14 | 16 / 11 | 6 / 5 | 10 / 6 | 67% |
| F03 | description must say what the skill does and when to use it | 37 / 8 | 32 / 8 | 24 / 8 | 11 / 0 | 13 / 8 | 88% |
| F04 | trigger words in the description, or advice against under-triggering | 30 / 13 | 28 / 11 | 21 / 10 | 9 / 2 | 12 / 8 | 83% |
| F05 | negative triggers (when not to use) | 8 / 5 | 7 / 5 | 6 / 5 | 1 / 3 | 5 / 2 | 29% |
| F06 | progressive disclosure or staged loading | 34 / 8 | 29 / 7 | 23 / 6 | 11 / 0 | 12 / 6 | 75% |
| F07 | conciseness or context-budget principle | 27 / 12 | 24 / 10 | 21 / 7 | 9 / 2 | 12 / 5 | 71% |
| F08 | explicit size limit for SKILL.md | 27 / 6 | 23 / 6 | 17 / 5 | 8 / 2 | 9 / 3 | 50% |
| F09 | degrees of freedom (match specificity to fragility) | 14 / 6 | 13 / 5 | 11 / 4 | 8 / 1 | 3 / 3 | 25% |
| F10 | taxonomy of bundled resources (scripts, references, assets) | 37 / 7 | 33 / 5 | 26 / 5 | 11 / 0 | 15 / 5 | 83% |
| F11 | list of what not to include | 21 / 6 | 19 / 5 | 17 / 2 | 9 / 0 | 8 / 2 | 42% |
| F12 | requirements gathering by interview or concrete usage examples | 25 / 6 | 24 / 6 | 20 / 5 | 9 / 2 | 11 / 3 | 58% |
| F13 | extracting a skill from the current conversation or past work | 12 / 4 | 12 / 3 | 11 / 3 | 3 / 1 | 8 / 2 | 42% |
| F14 | planning reusable contents before writing | 19 / 13 | 19 / 12 | 15 / 11 | 9 / 2 | 6 / 9 | 62% |
| F15 | scaffold script or template | 21 / 9 | 19 / 8 | 15 / 6 | 7 / 1 | 8 / 5 | 54% |
| F16 | writing-style rules for instructions | 27 / 10 | 22 / 10 | 18 / 8 | 9 / 2 | 9 / 6 | 62% |
| F17 | named body-structure patterns | 16 / 13 | 13 / 13 | 12 / 9 | 5 / 4 | 7 / 5 | 50% |
| F18 | good-versus-bad examples | 23 / 7 | 21 / 6 | 16 / 4 | 7 / 1 | 9 / 3 | 50% |
| F19 | anti-patterns or common-mistakes list | 20 / 8 | 18 / 6 | 15 / 6 | 3 / 3 | 12 / 3 | 62% |
| F20 | validation script or checklist | 28 / 12 | 25 / 10 | 20 / 8 | 9 / 2 | 11 / 6 | 71% |
| F21 | packaging, distribution or install-location guidance | 26 / 13 | 24 / 12 | 23 / 9 | 9 / 2 | 14 / 7 | 88% |
| F22 | functional testing on realistic tasks | 13 / 15 | 12 / 14 | 11 / 11 | 5 / 5 | 6 / 6 | 50% |
| F23 | baseline comparison with and without the skill | 8 / 2 | 8 / 1 | 7 / 1 | 2 / 1 | 5 / 0 | 21% |
| F24 | trigger or description evaluation or optimisation | 9 / 5 | 8 / 5 | 7 / 5 | 3 / 0 | 4 / 5 | 38% |
| F25 | subagents used for testing, grading or review | 9 / 5 | 8 / 5 | 6 / 5 | 3 / 1 | 3 / 4 | 29% |
| F26 | iteration from real-usage feedback | 25 / 4 | 23 / 2 | 20 / 0 | 11 / 0 | 9 / 0 | 38% |
| F27 | improving existing skills, not only creating | 30 / 8 | 27 / 6 | 24 / 4 | 9 / 2 | 15 / 2 | 71% |
| F28 | invocation control (user-only versus model-invoked) | 12 / 9 | 12 / 9 | 9 / 6 | 1 / 3 | 8 / 3 | 46% |
| F29 | tool permissions (allowed-tools or equivalent) | 7 / 12 | 6 / 11 | 2 / 11 | 0 / 6 | 2 / 5 | 29% |
| F30 | cross-agent portability | 10 / 15 | 9 / 13 | 9 / 10 | 2 / 4 | 7 / 6 | 54% |
| F31 | security guidance | 9 / 7 | 7 / 7 | 7 / 5 | 3 / 1 | 4 / 4 | 33% |
| F32 | script quality rules | 9 / 10 | 7 / 9 | 6 / 7 | 3 / 3 | 3 / 4 | 29% |
| F33 | recommends a gotchas or pitfalls section in generated skills | 13 / 6 | 12 / 6 | 11 / 5 | 2 / 2 | 9 / 3 | 50% |
| F34 | human approval checkpoints during creation | 14 / 10 | 13 / 9 | 11 / 9 | 4 / 4 | 7 / 5 | 50% |
| F35 | maintenance or versioning guidance | 8 / 13 | 7 / 12 | 7 / 10 | 3 / 3 | 4 / 7 | 46% |
| F36 | multi-model testing or model-specific guidance | 3 / 4 | 2 / 4 | 2 / 4 | 0 / 2 | 2 / 2 | 17% |
| F37 | find before create (search for an existing skill first) | 5 / 8 | 4 / 8 | 4 / 7 | 1 / 2 | 3 / 5 | 33% |

### 5.4 Full merged matrix (first letter of each cell: Y, P or N)

| Specimen | Group | Status | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OpenClaw skill-creator (own 42-line text; reuses Anthropic's scripts) | independent | current | P | P | P | P | N | P | P | N | N | Y | N | P | N | Y | N | P | N | N | N | Y | P | P | N | N | N | N | Y | Y | P | N | N | N | N | N | N | N | N |
| Letta Code creating-skills (close adaptation of Anthropic's Oct 2025 text) | derived | current | Y | Y | Y | Y | N | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | P | Y | Y | P | N | N | N | Y | Y | N | P | P | N | P | N | P | P | N | N |
| letta-ai/skills skill-development (own text; reuses Anthropic's scripts) | independent | current | Y | P | Y | Y | N | Y | P | P | N | Y | N | N | P | N | Y | Y | N | Y | P | Y | Y | N | N | N | N | N | Y | N | N | N | N | N | N | N | P | N | P |
| LangChain Deep Agents skill-creator (Anthropic-derived) | derived | current | Y | Y | Y | Y | N | Y | Y | P | Y | Y | Y | Y | P | Y | Y | Y | Y | Y | P | Y | P | P | N | N | N | Y | Y | N | P | P | N | N | N | P | N | N | N |
| LangChain Deep Agents remember (conversation to memory or skill) | independent | current | Y | N | Y | Y | N | N | Y | N | N | Y | N | N | Y | N | N | Y | P | N | P | N | P | N | N | N | N | N | N | N | N | N | N | N | Y | N | N | N | N |
| Anthropic skill-creator, first version (2025-10-15) | anthropic | historical | Y | P | Y | P | N | Y | P | Y | N | Y | N | Y | N | Y | Y | Y | N | N | N | P | Y | P | N | N | N | Y | P | N | N | N | N | N | N | N | N | N | N |
| Anthropic skill-creator, current (text of 2026-03-06) | anthropic | current | Y | P | Y | Y | P | Y | P | Y | N | Y | N | Y | Y | P | N | Y | P | Y | N | P | Y | Y | Y | Y | Y | Y | Y | N | N | P | Y | N | N | Y | P | P | P |
| Anthropic plugin-dev skill-development (fork of the first version) | derived | current | Y | P | Y | Y | N | Y | P | Y | N | Y | N | Y | N | Y | P | Y | P | Y | Y | Y | P | P | N | N | N | Y | P | N | N | N | N | P | N | N | P | N | N |
| Anthropic plugin-dev skill-reviewer agent (a reviewer) | non-creator | current | N | P | Y | Y | N | Y | P | Y | N | P | N | N | N | N | N | Y | N | N | Y | Y | N | N | N | N | Y | N | Y | N | N | N | N | N | N | N | N | N | N |
| mattpocock write-a-skill (deleted 2026-06-17) | independent | historical | Y | P | Y | Y | N | Y | Y | P | N | Y | P | Y | N | P | P | N | N | Y | N | P | N | N | N | N | N | N | N | P | N | P | N | N | N | Y | N | N | N |
| mattpocock writing-for-agents (current) | independent | current | P | N | N | Y | P | Y | Y | N | P | P | Y | N | N | N | N | Y | P | N | Y | N | N | P | N | N | N | N | Y | Y | N | Y | N | N | Y | N | Y | N | N |
| superpowers writing-skills | independent | current | Y | P | N | Y | P | Y | Y | Y | N | Y | Y | N | N | P | P | Y | Y | Y | Y | P | P | Y | Y | P | Y | Y | Y | N | N | P | N | P | Y | N | P | N | N |
| TACHES create-agent-skills (untouched since 2025-11-23) | independent | current | Y | P | Y | P | N | Y | P | Y | N | Y | N | Y | N | P | P | Y | Y | P | Y | Y | P | P | N | N | P | Y | Y | N | P | N | N | P | N | Y | P | N | N |
| Every create-agent-skills, last version (Anthropic-aligned rewrite; deleted 2026-03-21) | derived | historical | Y | Y | Y | Y | N | Y | P | Y | N | Y | P | P | N | N | P | P | N | Y | Y | Y | N | P | N | N | N | P | Y | Y | Y | N | N | P | N | N | N | N | N |
| Every ce-skill-work (repo-local, 2026-08-15) | independent | current | P | P | P | Y | Y | Y | Y | Y | Y | Y | Y | N | N | Y | N | Y | P | Y | Y | Y | P | Y | Y | Y | P | Y | Y | P | N | Y | P | P | P | N | Y | Y | Y |
| Sentry skill-writer (adapted from Anthropic's and OpenAI's creators, heavily extended) | derived | current | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | P | N | Y | N | Y | Y | Y | P | Y | Y | Y | P | Y | P | Y | Y | P | P | Y | N | P | Y | N | Y | N | P |
| Sentry skill-scanner (security audit) | non-creator | current | N | N | N | N | N | Y | N | N | N | Y | N | N | N | N | N | N | N | N | N | N | N | N | N | N | N | N | N | N | Y | N | Y | N | N | N | N | N | N |
| addyosmani skill-anatomy doc and CONTRIBUTING (docs, not a skill) | non-creator | current | Y | Y | Y | P | Y | Y | Y | Y | P | Y | Y | N | N | N | P | Y | Y | Y | Y | Y | Y | Y | P | Y | N | P | P | N | P | Y | N | Y | N | N | P | Y | Y |
| FrancyJGLisboa agent-skill-creator | independent | current | Y | Y | Y | Y | N | Y | Y | Y | P | Y | Y | Y | P | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | P | Y | Y | P | P | Y | Y | Y | Y | Y | Y | P | P |
| daymade skill-creator (substantial extension of Anthropic's) | derived | current | Y | Y | Y | Y | P | Y | Y | P | P | Y | Y | Y | Y | Y | Y | Y | P | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | P | P | Y | Y | Y | P | Y | Y | P | Y |
| tripleyak SkillForge v6 | independent | current | P | Y | P | Y | Y | Y | Y | Y | Y | Y | Y | Y | N | Y | Y | P | N | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | P | N | P | Y | Y |
| tech-leads-club skill-architect | independent | current | Y | Y | Y | Y | Y | Y | Y | P | N | Y | Y | Y | Y | Y | N | P | Y | Y | Y | Y | Y | N | N | P | N | N | N | N | N | N | N | N | Y | Y | P | N | N |
| metaskills skill-builder (untouched since 2025-12-22) | independent | current | Y | Y | Y | Y | N | Y | Y | Y | N | Y | N | Y | N | P | N | P | N | P | N | Y | P | N | N | P | N | N | Y | N | N | N | N | P | N | P | N | N | N |
| alirezarezvani claude-code-skill-factory (untouched since 2025-11-12) | independent | current | Y | Y | P | P | N | N | N | N | N | Y | N | Y | N | P | Y | N | N | N | N | Y | Y | N | N | N | N | N | N | N | P | N | N | N | N | Y | N | N | N |
| Skill_Seekers wrapper skills (documentation-to-skill generator) | independent | current | N | N | N | N | N | N | N | N | N | N | N | N | N | N | Y | N | N | N | N | N | Y | N | N | N | N | N | Y | N | N | Y | N | N | N | N | N | N | N |
| antfu/skills AGENTS.md convention (not a skill) | non-creator | current | P | N | N | N | N | P | Y | N | N | P | Y | N | N | N | Y | Y | N | N | N | N | P | N | N | N | N | Y | Y | N | N | P | N | N | N | N | Y | N | N |
| Gemini CLI skill-creator (near-verbatim port of Anthropic's 2025-12-01 text) | copy | current | Y | P | Y | Y | N | Y | Y | Y | Y | Y | Y | Y | N | Y | Y | Y | Y | N | N | Y | Y | P | N | N | N | Y | Y | N | N | P | N | Y | N | Y | N | N | N |
| Gemini CLI skill-extraction agent (autonomous; prompt) | independent | current | N | N | P | P | N | N | Y | N | N | N | Y | N | Y | P | N | N | N | N | Y | P | Y | N | N | N | N | N | Y | N | N | N | Y | N | Y | Y | N | N | Y |
| VS Code /create-skill prompt plus agent-customization skill | independent | current | Y | Y | Y | Y | Y | Y | N | Y | N | Y | N | P | Y | N | P | N | N | N | Y | P | Y | P | N | P | P | Y | Y | Y | N | Y | N | N | N | P | N | N | P |
| awesome-copilot microsoft-skill-creator | independent | current | Y | N | P | N | N | P | Y | N | N | Y | N | Y | N | P | P | N | Y | N | N | P | N | P | N | N | N | N | N | P | N | P | N | N | N | Y | N | N | N |
| awesome-copilot make-skill-template (removed 2026-05-19) | independent | historical | Y | Y | Y | Y | N | N | N | Y | N | Y | N | N | N | N | Y | N | P | Y | N | Y | P | N | N | N | N | N | N | N | Y | N | N | N | N | N | N | N | N |
| awesome-copilot gem-skill-creator (subagent; principles paraphrase Anthropic's) | independent | current | N | N | P | N | N | P | N | N | N | Y | P | N | Y | N | N | N | N | N | N | P | N | N | N | N | N | N | N | Y | N | Y | P | N | N | N | N | N | N |
| awesome-copilot agent-skills.instructions.md (rules file) | non-creator | current | Y | Y | Y | Y | N | Y | Y | Y | Y | Y | P | N | N | N | N | Y | Y | Y | P | Y | N | N | N | N | N | Y | N | N | N | P | Y | Y | Y | N | N | N | N |
| microsoft/skills skill-creator (Anthropic-derived, heavily extended) | derived | current | Y | Y | Y | Y | N | Y | Y | Y | Y | Y | Y | Y | N | Y | Y | P | Y | Y | Y | Y | Y | Y | N | N | N | Y | Y | N | P | N | Y | N | Y | Y | Y | N | N |
| OpenAI Codex skill-creator, current (rewritten 2026-08-13 from an Anthropic copy) | derived | current | Y | P | Y | P | P | Y | Y | N | Y | Y | Y | P | N | P | Y | P | N | P | N | Y | Y | Y | N | N | Y | Y | Y | Y | N | N | P | N | N | P | N | N | N |
| OpenAI skill-creator in openai/skills (Anthropic copy; repository deprecated 2026-06-22) | copy | historical | Y | Y | Y | Y | N | Y | Y | Y | Y | Y | Y | Y | N | Y | Y | Y | P | P | N | Y | N | N | N | N | N | Y | Y | P | N | N | N | N | N | N | N | N | N |
| OpenAI plugin-creator (scaffolds plugins, not skills) | non-creator | current | P | N | Y | N | N | N | N | N | N | N | N | N | N | N | Y | N | N | N | N | P | Y | N | N | N | N | N | P | N | N | N | N | N | N | P | N | N | N |
| Cursor create-skill (unofficial copy of the built-in; follows Anthropic's best-practices page) | independent | current | Y | Y | Y | Y | N | Y | Y | Y | Y | P | N | Y | Y | P | N | N | P | Y | N | P | Y | N | N | N | N | N | N | N | N | N | N | N | N | P | N | N | N |
| Moonshot Kimi CLI skill-creator (Anthropic's Nov 2025 text with Claude replaced by Kimi) | copy | current | Y | P | Y | P | N | Y | Y | Y | Y | Y | Y | Y | N | Y | N | Y | P | N | N | P | Y | N | N | N | N | Y | Y | N | N | N | N | N | N | N | N | N | N |
| Mistral Vibe skill-creator | independent | current | Y | Y | Y | N | N | P | N | N | N | P | N | Y | N | N | P | N | N | N | P | N | Y | N | N | N | N | N | Y | Y | Y | P | N | N | P | P | N | N | P |
| Qwen Code skill-creator (Anthropic-derived, trimmed) | derived | current | Y | Y | Y | Y | N | Y | Y | Y | Y | Y | Y | Y | N | Y | Y | Y | N | N | N | Y | Y | P | N | N | N | Y | P | P | P | N | N | Y | P | P | N | N | N |
| Zed create-skill (built-in; rules from the open spec) | independent | current | Y | Y | Y | P | N | P | P | N | N | P | P | N | N | N | N | Y | N | Y | N | N | Y | N | N | N | N | N | P | Y | P | P | N | N | N | N | N | N | N |
| Factory Droid skill-creation | independent | current | P | N | P | P | N | N | P | N | N | N | N | P | Y | N | N | P | N | Y | Y | N | Y | P | N | N | N | Y | Y | N | N | N | N | N | Y | N | Y | N | N |
| Kiro power-builder create-plugin (builds plugins that contain skills) | independent | current | Y | P | Y | P | N | P | N | Y | N | P | N | Y | N | P | Y | P | Y | N | Y | Y | Y | Y | N | P | N | Y | P | N | N | P | Y | N | Y | P | N | N | N |
| Trail of Bits designing-workflow-skills (removed 2026-07-31) | independent | historical | Y | Y | Y | Y | Y | Y | P | Y | Y | Y | P | N | N | Y | N | P | Y | Y | Y | Y | N | N | N | N | Y | P | P | Y | Y | P | N | P | P | N | N | N | N |
| BMAD bmad-workflow-builder v2.2.2 (retired 2026-11-17) | independent | historical | P | Y | Y | Y | N | Y | Y | Y | P | Y | Y | Y | Y | Y | Y | Y | P | P | Y | Y | P | Y | Y | Y | Y | Y | Y | P | N | P | P | Y | Y | Y | P | N | P |
| BMAD bmad-toolsmith (2026-12-03) | independent | current | P | Y | Y | Y | Y | Y | Y | P | P | Y | Y | Y | Y | Y | Y | Y | Y | P | Y | Y | Y | Y | Y | Y | Y | Y | Y | Y | N | P | P | Y | Y | Y | P | P | P |
| TACHES create-agent-skills (same skill as the flagships column TC) | duplicate | current | Y | P | Y | P | N | Y | P | Y | N | Y | N | Y | P | P | N | Y | Y | P | P | P | N | P | N | N | N | P | Y | N | N | N | N | P | N | Y | N | N | N |
| Anthropic plugin-dev command-development (legacy since 2026-03-17) | independent | historical | Y | P | Y | Y | N | P | N | N | N | N | N | N | N | N | N | Y | P | Y | N | N | P | P | N | N | N | N | N | Y | Y | N | P | N | N | N | P | N | N |
| Lark lark-skill-maker (vendor generator for CLI-wrapping skills; profiled by the coordinator) | independent | current | P | N | Y | P | N | N | N | N | N | N | N | N | N | P | Y | N | P | N | N | N | P | N | N | N | N | N | N | N | N | N | P | N | N | N | P | N | N |

## 6. Known weaknesses of the notes

- **Length.** Ten of the twelve notes files run two to three times over their target length (most are 9,000 to 16,000 words). The closing sections of each file (coverage matrix, convergence notes, implications, not found) carry the distilled findings.
- **No closing sections in one file.** `harness_mechanics_portability.md` has no convergence notes or implications section. Its findings are in its claims table, its matrix, and its "Portable subset" and "Traps" sections; section 1 above re-tests the main ones.
- **One skill profiled twice.** TACHES `create-agent-skills` has a card in `community_flagships.md` (column TC) and another in `workflow_skill_builders.md` (column CAS). The merged table counts it once. The two cards were written independently, so differences between them are differences of reading, not of version.
- **Search summaries in place of the source.** These hosts could not be read from this environment, so what the notes say about them rests on web-search summaries, mirrors or third-party copies, and is labelled as such in each file: agentskills.io and skills.sh (GitHub copies of the spec and docs were read in their place; registry rankings come from a third-party snapshot); developers.openai.com and OpenAI's blog; cursor.com (Cursor's built-in `create-skill` was read only as an unofficial copy in a third-party repository, and the current built-in may differ); arxiv.org (almost every figure in `evidence_and_critiques.md`); ampcode.com (Amp's `building-skills` text was not obtained); manus.im, Tessl's site, Letta's blog, kiro.dev, and most practitioner blogs.
- **Matrix cells are judgement calls.** Each researcher coded Y, P or N for their own specimens against the same 37 definitions, but nobody cross-checked codings between files. The long-tail researcher marked the cells for the two largest specimens (daymade, FrancyJGLisboa) as lower confidence because they come from outlines and selective searches. The Letta and Deep Agents cells inherit Anthropic's text and were not re-audited line by line.
- **Counts are of what was profiled, not of everything that exists.** About 50 specimens have a coded column. The long-tail notes catalogue about 45 more by name without coding them, and registries list more copies still.
- **"Independent" has a narrow meaning in section 5.** It means the text is not derived from Anthropic's `skill-creator`. Most independent creators still draw on the same open specification and the same official documentation, so their agreement is not independent in the statistical sense.
- **Autonomous mechanisms are outside the matrix.** Hermes' `skill_manage` tool and review prompts, OpenClaw's Skill Workshop, Letta's reflection subagent, and Qwen's Auto Skill are described in prose in `agent_platforms_and_self_authoring.md` and `other_coding_agents.md`; they are not SKILL.md files and have no column.

# Skill-creating skills and official authoring guidance: OpenAI (Codex) and Cursor

(Time frame: December 2026. Local clones under /tmp/claude-0/s/926844472233/scratchpad/openai_and_cursor/. "skills-repo" = openai/skills clone (fetched; HEAD 49f948f, 2026-06-23). "codex-repo" = openai/codex clone (shallow, HEAD 4a7cc49, 2026-12-06). Codex history copies in codex-history/<hash>/ were checked against `git show` of codex-commits/repo.git.)

## Q1. OpenAI skill-creator: location, files, card, quick_validate.py

### Takeaway
There are two lineages. (a) openai/skills `skills/.system/skill-creator` (368-line SKILL.md, a near-verbatim Codex-rename of Anthropic's Oct/Dec 2025 text plus `agents/openai.yaml` support), last changed 2026-02-09 (4ab6e0f); that repo was then declared deprecated on 2026-06-22 ("Move users towards Plugins directory"). (b) The copy that ships in the Codex binary, `codex-rs/skills/src/assets/samples/skill-creator/`, which was heavily rewritten on 2026-08-13 (5e32f72) into a 229-line, ~2,070-word, anti-over-prescription text; last touched 2026-11-23 (93f105d, UTF-8 I/O). The current (b) text is the real "OpenAI skill-creator as of December 2026" and has dropped most Anthropic marker phrases except the principle "assume Codex is already capable".

### Cited Findings
- Location (a): openai/skills `skills/.system/skill-creator/` containing SKILL.md, LICENSE.txt, agents/openai.yaml, references/openai_yaml.md, scripts/{init_skill.py (397 lines), quick_validate.py (101), generate_openai_yaml.py (225)}. Source: skills-repo `git log` (4ab6e0f 2026-02-09 latest). `skills/.system` also holds imagegen, openai-docs, plugin-creator, skill-installer. `skills/.curated` has 39 skills.
- Location (b): codex-repo `codex-rs/skills/src/assets/samples/skill-creator/`: SKILL.md (229 lines/2,069 words), license.txt, agents/openai.yaml, assets/skill-creator.png, assets/skill-creator-small.svg, references/openai_yaml.md (49 lines), scripts/{init_skill.py 308 lines, quick_validate.py 127, generate_openai_yaml.py 231}. Sibling samples in the same dir (codex-repo, 2026-12-06): create-statusline, imagegen, match-settings-to-the-task, openai-docs, review-agent, skill-creator, skill-installer.
- Deprecation: skills-repo commit 778b0e6 (2026-06-22, "Deprecate skills repository (#496)", body "Move users towards Plugins directory for skills and apps."). Last commit 49f948f 2026-06-23 "Update skill installer post-install guidance".
- Licence: Apache-2.0 text in LICENSE.txt / license.txt (inherited from Anthropic's skill-creator; Anthropic's frontmatter `license:` field was dropped by OpenAI in the first commit).

#### Card (b), current Codex-bundled skill-creator (codex-repo 93f105d, 2026-11-23; text last rewritten 5e32f72 2026-08-13)
1. Identity: name `skill-creator`; openai/codex `codex-rs/skills/src/assets/samples/skill-creator/`; Apache-2.0; stars not checked; last change 2026-11-23.
2. Lineage: derived from Anthropic's skill-creator (Dec 2025 copy: 7c6f995 is Anthropic's text with Claude->Codex). The Aug 2026 rewrite keeps the section skeleton (Core Principles, Anatomy of a Skill, scripts/references/assets, progressive disclosure, what-not-to-include, init/validate/iterate) but rewords nearly all of it; keeps "Concise" idea as "Assume Codex is already capable"; drops "The context window is a public good", "Planning the Reusable Skill Contents" step list, the numbered 6-step process, and `package_skill.py`.
3. Frontmatter, verbatim:
   - `name: skill-creator`
   - `description: Create or update a Codex skill with appropriately scoped instructions and any needed supporting resources.`
   - `metadata:\n  short-description: Create or update a skill`
4. Size: 229 lines, 2,069 words. Bundled: agents/openai.yaml (UI metadata: display_name "Skill Creator", short_description "Create or update a skill", icon_small, icon_large), references/openai_yaml.md (field reference for openai.yaml), scripts/init_skill.py (scaffold), scripts/quick_validate.py (validator), scripts/generate_openai_yaml.py (writes agents/openai.yaml), assets/ (own icons), license.txt.
5. Outline (verbatim headings): `# Skill Creator` > `## Core Principles` > `## Anatomy of a Skill` (`### SKILL.md`, `### Scripts`, `### References`, `### Assets`, `### UI Metadata and Invocation Policy`, `### What Not to Include`) > `## Progressive Disclosure in Practice` > `## Create or Update a Skill` (`### Naming`, `### Initialize a New Skill`, `### Write the Instructions`, `### Validate and Iterate`) > `## Independent Forward-Testing`.
6. Process: no numbered steps now. "Adapt the work to the request." Understand realistic use cases -> choose resources -> initialise -> write -> validate -> iterate from real usage. Asks the user only when needed: "Ask clarifying questions only when the missing information matters and cannot be reasonably inferred." Location: "Respect a user-specified location; otherwise create discoverable skills in `$CODEX_HOME/skills`, or `~/.codex/skills` when `CODEX_HOME` is unset." Invocation mode: ask only "when the intended invocation mode is genuinely unclear and matters". Approval point: forward-testing that is long, risky or needs more authorisation. "If the user has already explained the task clearly, proceed without requesting additional examples." Nothing about creating from conversation history (F13 = N). No find-before-create step (F37 = N).
7. Signature language (verbatim, codex-repo SKILL.md):
   - "Create skills that give Codex useful, non-obvious guidance without constraining unrelated work."
   - "**Assume Codex is already capable.** Include only information that changes its decisions or improves its work."
   - "**Preserve user intent and scope.** A skill should support the requested task, not replace the user's chosen product, expand the assignment, modify unrelated configuration, or imply permission for additional external actions."
   - "Approval to complete a task does not expand its scope or execution permissions."
   - "**Match specificity to the risk.** ... Use detailed steps, deterministic scripts, or absolute language only when correctness, safety, permissions, or a genuinely fragile workflow requires them."
   - "**Keep discovery cheap and precise.** ... Describe the actual capability and when it applies, adding exclusions only when they prevent likely misrouting. Avoid exhaustive capability lists and catchalls that attract unrelated requests."
   - "A large upper bound is not a target: move conditional detail into references when doing so improves clarity or context use, rather than waiting for the file to become unwieldy."
   - "Do not infer explicit-only invocation from sensitive operations or required approvals: keep the skill discoverable and require authorization immediately before the actual mutation."
   - "Automatic skill selection is allowed by default. Change that default only when the user explicitly requests an explicit-only skill" (`policy: allow_implicit_invocation: false`).
   - "The validator checks frontmatter, naming, and unfinished scaffold placeholders; it does not prove that the skill makes good decisions."
   - "Avoid tests that merely match generated wording, headings, or regex patterns."
   - "Prefer a narrow correction to accumulating universal rules for every observed example."
   - "Avoid prescribing a fixed structure, process, or number of steps when the task does not require one."
8. Produces: folder `skill-name/` with SKILL.md and optional agents/, scripts/, references/, assets/. Name: lowercase letters, digits, hyphens; under 64 chars; short action-oriented; namespace by tool/domain; folder = name. No stated numeric SKILL.md line cap in the new text (the old 500-line / <5k words cap is gone). Description: "briefly explain what the skill does and when it applies. Include a meaningful boundary when similar requests should not activate the skill." Example given: `description: Create or edit Word documents when formatting, tracked changes, or comments require document-specific handling.` Default install path `$CODEX_HOME/skills` or `~/.codex/skills`.
9. Tooling: see validator below. `init_skill.py <name> --path <dir> [--resources scripts,references,assets] [--examples] [--interface key=value]`: creates folder, a minimal SKILL.md starter (frontmatter `description: "[TODO: Briefly describe what this skill does and when it applies.]"`, title, one TODO line), writes agents/openai.yaml via generate_openai_yaml.py, optional resource dirs and example files (codex-repo scripts/init_skill.py). The skills-repo version instead emits a long template with a "Structuring This Skill" menu (Workflow-Based / Task-Based / Reference-Guidelines / Capabilities-Based; inherited from Anthropic) and Resources section. `generate_openai_yaml.py <skill-dir> --interface key=value` reads SKILL.md, derives display_name and a short_description, writes agents/openai.yaml; "The generator replaces the entire file" so existing `policy`/`dependencies` must be edited in place.
10. Testing: "Independent Forward-Testing" section (below). Otherwise run scripts; validate; iterate on real usage. No evals, benchmarks, description-optimisation loop, baselines.
11. Voice: imperative, dense paragraphs, bold lead-in sentences for 4 principles, few lists, small code fences; no MUST/NEVER capitals; reasons given. Anthropic's example good/bad pairs mostly gone; one description example.
12. Distinctive: (i) scope/permission-preservation principle ("Approval to complete a task does not expand its scope"); (ii) invocation policy via `agents/openai.yaml` and an explicit-default rule (keep implicit, ask only if unclear, don't infer from sensitivity); (iii) forward-testing with isolated subagents that must not know they're testing; (iv) explicit anti-bloat stance, even against its own earlier 500-line target; (v) validator rejects unfinished `[TODO:` placeholders; (vi) negative boundaries in descriptions only "when they prevent likely misrouting".
13. Weaknesses: no interview protocol, no conversation extraction, no find-before-create, no trigger or baseline evaluation. The Anthropic sentence "include all 'when to use' information in the description, not the body" was removed in the rewrite, so the rule now survives only in the stale openai/skills copy. No numeric size limit remains for SKILL.md (judgement: this leaves authors without a number). The validator's allow-list is the Anthropic one (name, description, license, allowed-tools, metadata), so Codex-specific policy lives only in agents/openai.yaml, which the validator never reads.

#### Card (a), openai/skills `.system/skill-creator` (skills-repo 4ab6e0f, 2026-02-09) - differences only
- Frontmatter: `name: skill-creator`; `description: Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Codex's capabilities with specialized knowledge, workflows, or tool integrations.` + `metadata: short-description: Create or update a skill`. (Anthropic's `license:` line dropped.)
- 368 lines. Outline: Skill Creator > About Skills (What Skills Provide) > Core Principles (Concise is Key; Set Appropriate Degrees of Freedom; Anatomy of a Skill [SKILL.md, Agents metadata (recommended), Bundled Resources: Scripts/References/Assets, What to Not Include in a Skill]; Progressive Disclosure Design Principle [Patterns 1-3]) > Skill Creation Process (Skill Naming; Step 1 Understanding the Skill with Concrete Examples; Step 2 Planning the Reusable Skill Contents; Step 3 Initializing the Skill; Step 4 Edit the Skill; Step 5 Validate; Step 6 Iterate).
- Retains Anthropic markers: "Concise is Key", "The context window is a public good", "Set Appropriate Degrees of Freedom", "Progressive Disclosure Design Principle", "Understanding the Skill with Concrete Examples", "Planning the Reusable Skill Contents", `init_skill.py`; "Do not include any other fields in YAML frontmatter"; 500-line / <5k-word body cap; ">10k words" grep hint; one-level-deep references.
- Voice and the rest identical to Anthropic's.

#### quick_validate.py exactly (skills-repo 4ab6e0f, 101 lines; codex-repo 127 lines)
Checks, in order (read from source): SKILL.md exists; starts with `---`; frontmatter regex `^---\n(.*?)\n---`; YAML parses to a dict (needs PyYAML); keys limited to {name, description, license, allowed-tools, metadata} ("Unexpected key(s)..."); `name` and `description` present; name is a string, `^[a-z0-9-]+$`, no leading/trailing/double hyphen, <= 64 chars; description is a string, no `<` or `>`, <= 1024 chars. Codex-bundled additions (5e32f72, 2026-08): rejects a description starting with `[TODO:`; scans the body (outside code fences, including fenced blocks inside list items, ~~~ and ```) for a line that is only `[TODO: ...]`; UTF-8 read (93f105d). It does NOT check: description non-empty content quality, SKILL.md length, existence of referenced files, agents/openai.yaml validity, directory-name equals name, or "when to use" wording. (Empty name/description strings pass.)

### Inferences
- OpenAI's own bundled creator moved from "inherit Anthropic's text" (Dec 2025) to "write it the OpenAI way" (Aug 2026): shorter, risk-proportional, and explicitly about preserving user intent. This is the strongest vendor-side evidence against over-long prescriptive creator skills.
- Anyone who reads only openai/skills will see the stale Anthropic-derived text; the Codex binary copy is current.

### Gaps
- Stars/installs for openai/skills not checked (GitHub search pages not fetched). I could not list the complete commit history of the Codex bundled copy (path-filtered `git log` on the blobless history repo timed out); only six dated snapshots are available (below).

## Q2. How it differs from Anthropic, and history through 2026

### Takeaway
Stage 1 (2025-12-18) was a mechanical port; stage 2 (Jan-Feb 2026) added openai.yaml and removed packaging; stage 3 (Mar 2026) added forward-testing and a default install path; stage 4 (Aug 2026) rewrote the whole text toward brevity and risk-based specificity.

### Cited Findings (dated, with commit hashes)
Anthropic reference copies: compare/anthropic_2025-10-15_37292f3.md (209 lines), anthropic_2025-12-01_ef74077.md (356 lines). OpenAI first copy: compare/openai_2025-12-18_7c6f995.md (371 lines).
| Date | Repo/commit | Change |
|---|---|---|
| 2025-12-18 | skills 7c6f995 "Add skill-creator skill (#4)" | `diff` vs Anthropic 2025-12-01: Claude->Codex everywhere; `license:` frontmatter line removed; NEW "Skill Naming" section (hyphen-case, "under 30 characters", verb-led, namespace by tool e.g. `gh-address-comments`); init_skill.py gains `--resources` and `--examples` (Anthropic's always created all three example dirs); the "delete example files" advice reworded to "Only create resource directories that are actually required". Everything else is text-identical (diff is otherwise only name substitutions). |
| 2025-12-19 | skills e8acbcb (Gav Verma) | Name limit 30 -> 64: "Up to 64 to conform to open-standard spec." Also 4a9260e "Fix skill-creator on Windows". |
| 2026-01-31 | skills f1994cc | "Remove zipped .skill packaging" (package_skill.py deleted, 111 lines) |
| 2026-01-31 | skills 94fa195 | "Add support for agents/openai.yaml": new `agents/openai.yaml`, `references/openai_yaml.md`, `generate_openai_yaml.py`; SKILL.md gets "Agents metadata (recommended)" and init_skill `--interface key=value`. |
| 2026-02-02 | skills 7796342 | Adds `default_prompt` to all curated openai.yaml; removes icons from the creator's yaml. |
| 2026-02-09 | skills 4ab6e0f | Removes dead references to `references/workflows.md` and `output-patterns.md` (issue #109) - these were Anthropic-inherited pointers to files that did not exist. |
| 2026-02-21 | codex 85ce91a "move embedded system skills into codex-skills crate" | Bundled copy at this date: 18,664-byte SKILL.md, references dir only (history snapshot). |
| 2026-03-10 | codex 3b1c78a (Eugene Brevdo) "[skill-creator] Add forward-testing instructions (#13600)" | Adds "Protect Validation Integrity" and "Forward-testing" sections. Message: "treats subagent-based validation as a first-class step for complex or fragile skills, with an emphasis on preserving evaluation integrity and avoiding leaked context." Text (verbatim, history copy): "Subagents should *not* know that they are being asked to test the skill."; prompt shape `Use $skill-x at /path/to/skill-x to solve problem y` not `Review the skill at...`; "Err on the side of forward-testing"; ask approval if it would "take a long time, require additional approvals from the user, or modify live production systems"; "pass raw artifacts, not your conclusions"; "clean up subagents' artifacts to avoid additional contamination"; "If forward-testing only succeeds when subagents see leaked context, tighten the skill or the forward-testing setup before trusting the result." |
| 2026-03-16 | codex 59533a2 (xl-openai) "default new skills to ~/.codex/skills (#14837)" | Prompt: "Where should I create this skill? If you do not have a preference, I will place it in ~/.codex/skills so Codex can discover it automatically." Motivation: "Prevent newly-created skills from being placed in unexpected locations". |
| 2026-08-13 | codex 5e32f72 (provencher-oai) "Refine skill creation guidance and validation (#38384)" | "Rework ... around concise, scoped instructions, progressive disclosure, optional resources, invocation policy, and risk-based forward-testing. Simplify generated skill and reference templates... Reject unfinished [TODO: ...] placeholders". SKILL.md 22 KB -> 15 KB. Removed: About Skills / What Skills Provide, "The context window is a public good", numbered 6-step process, Skill Naming "verb-led" -> "action-oriented", 500-line/5k-word caps, Patterns 1-3 boilerplate, Concrete-Examples questionnaire, "include all when-to-use info in description" paragraph, "Always use imperative/infinitive form". Added: "Preserve user intent and scope", approval-doesn't-expand-scope, `policy.allow_implicit_invocation`, "keep discoverable; don't infer explicit-only from sensitive ops", "avoid tests that merely match wording", "narrow correction". |
| 2026-09-01 | codex 84aa752 | Python formatting only. |
| 2026-11-23 | codex 93f105d (Charlie Marsh) | UTF-8 file I/O in validator and generator. |
- Searched for: naming advice (yes: Skill Naming), agents/openai.yaml (yes), `allow_implicit_invocation` (yes, from Aug 2026 SKILL.md and openai_yaml.md), forward-testing (yes, Mar 2026), brevity (yes: core principle, strengthened Aug 2026).
- Anthropic's later features (evals, `eval-viewer`, description optimisation, benchmark, grader subagents per anthropic_skill_creator/versions) have NO counterpart in OpenAI's text; OpenAI's counterpart to testing is "forward-testing" prose only.

### Inferences
- OpenAI's forward-testing = a lightweight, prose-only analogue of Anthropic's eval loop; its key idea (do not leak diagnosis to the tester; tester should not know it is testing) is a design rule worth borrowing.
- The Aug 2026 rewrite reads as a reaction to over-prescriptive skills: "Do not turn a particular example, past failure, or personal preference into a universal requirement."

### Gaps
- Commits between 2026-03-16 and 2026-08-13 (if any) not enumerated.

## Q3. Other OpenAI first-party skills/tools that author skills or plugins

### Takeaway
Only `skill-creator` authors skills. `plugin-creator` (skill + script) scaffolds Codex plugins (the bundle that now carries skills); `skill-installer` installs but does not author; `plugin-eval` (openai/plugins) evaluates and improves skills by pointing back to skill-creator. None searches for an existing skill before creating one; `skill-installer`'s list-then-install flow is the nearest "find" step but is separate and user-initiated. `cli-creator` (curated) builds CLIs, not skills.

### Cited Findings
- `plugin-creator`: openai/skills `skills/.system/plugin-creator/` (added 2026-04-17, e940b8a "add plugin-creator (#356)"); also at openai/plugins `.agents/skills/plugin-creator/SKILL.md` (178 lines, newer wording "personal plugin", openai/plugins HEAD 981b02c 2026-11-18). Files: SKILL.md (160 lines in skills-repo), agents/openai.yaml, references/plugin-json-spec.md (170 lines), scripts/create_basic_plugin.py (301 lines), LICENSE.txt.
  - Frontmatter (verbatim, skills-repo): `name: plugin-creator`; `description: Create and scaffold plugin directories for Codex with a required .codex-plugin/plugin.json, optional plugin folders/files, and baseline placeholders you can edit before publishing or testing. Use when Codex needs to create a new local plugin, add optional plugin structure, or generate or update repo-root .agents/plugins/marketplace.json entries for plugin ordering and availability metadata.`
  - Outline: Quick Start; What this skill creates; Marketplace workflow; Required behavior; Reference to exact spec sample; Validation. Process: run `create_basic_plugin.py <plugin-name>` (flags `--with-skills --with-hooks --with-scripts --with-assets --with-mcp --with-apps --with-marketplace --path --force`), replace `[TODO: ...]` placeholders, optionally write `marketplace.json`. One ask point: "If the user has not made the plugin location explicit, ask whether they want a repo-local plugin or a home-local plugin". Names normalised "using skill-creator naming rules" (`My Plugin` -> `my-plugin`). Validation line: "run `python3 <path-to-skill-creator>/scripts/quick_validate.py .agents/skills/plugin-creator`" (it validates the creator skill itself, not generated plugins). Voice: terse imperative bullets, "Required behavior" list, a JSON sample. No interview, no tests, no find-before-create.
- `skill-installer`: skills-repo `.system/skill-installer/` (last change 49f948f 2026-06-23) and codex-repo samples/skill-installer (last 4a7cc49-era; codex-repo HEAD 2026-12-06). Frontmatter: `description: Install Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo path. Use when a user asks to list installable skills, install a curated skill, or install a skill from another repo (including private repos).` Scripts list-skills.py, install-skill-from-github.py (download, git sparse-checkout fallback), github_utils.py. 58 lines. Behaviours: lists curated skills with "(already installed)" annotations then asks "Which ones would you like installed?"; aborts if destination exists; "tell the user it will be available on their next turn". Not an authoring skill; F37 = P at best (list/search of a catalogue, but not wired into creation).
- Other Codex sample skills in codex-repo `codex-rs/skills/src/assets/samples/`: create-statusline, imagegen, match-settings-to-the-task, openai-docs, review-agent (not authoring skills).
- openai/plugins `plugins/plugin-eval/skills/`: evaluate-plugin, evaluate-skill, improve-skill, metric-pack-designer, plugin-eval. `evaluate-skill` runs `plugin-eval analyze <skill-path> --format markdown`, reads "At a Glance / Why It Matters / Fix First / Recommended Next Step", offers `plugin-eval init-benchmark` and real token-usage measurement; `improve-skill` ("Turn plugin-eval findings into a concrete rewrite brief for a Codex skill") step 3 is "Apply the `skill-creator` guidance from `/Users/benlesh/.codex/skills/skill-creator/SKILL.md`" (a hard-coded personal path - a leaked author path). Source: openai-plugins clone, HEAD 981b02c 2026-11-18. I did not profile the plugin-eval CLI's checks.
- Curated `cli-creator` ("Build a composable CLI for Codex from API docs, an OpenAPI spec, ...", 160 lines) and `hatch-pet` ("Create, repair, validate, visually QA, and package Codex-compatible animated pets", 539 lines) are "creator" skills for other artefacts, not skills.
- Codex app / ChatGPT "create skill" UI flow: not verified (see Q4 for web-search-based mention).

### Inferences
- Codex's skill authoring flow = one skill (skill-creator) + scripts; discovery/installation is a separate skill. The owner's find-before-create design has no OpenAI precedent in these files.

### Gaps
- Did not inspect create_basic_plugin.py or plugin-eval's scoring rules in depth.

## Q5. Do OpenAI's own curated skills follow the creator's rules? (measured, openai/skills `.curated`, HEAD 49f948f 2026-06-23)

### Takeaway
Mostly yes on form, loosely on content: all 39 curated skills have `agents/openai.yaml`; 33 of 39 use only `name` and `description` frontmatter (6 add `metadata`); descriptions are "Use when ..." sentences 130-570 chars (all under the 1024 validator cap); SKILL.md sizes range 67-539 lines. Negative triggers are rare. Only one skill sets `policy` and it sets it to the default `true`. The old 500-line cap holds for all measured skills.

### Cited Findings (measured with wc/python on the clone; description length counted in characters)
| Skill | SKILL.md lines / words | Description chars | Description opening pattern | Bundled |
|---|---|---|---|---|
| openai-docs | 161 / 2,554 | 447 | "Use when the user asks how to build with OpenAI products or APIs..." | assets, references, scripts, agents |
| pdf | 67 / 373 | 248 | "Use when tasks involve reading, creating, or reviewing PDF files where rendering and layout matter; prefer visual checks..." | assets |
| playwright | 147 / 522 | 209 | "Use when the task requires automating a real browser from the terminal..." | assets, references, scripts |
| gh-fix-ci | 69 / 527 | 313 | "Use when a user asks to debug or fix failing GitHub PR checks that run in GitHub Actions; use `gh`..." | assets, scripts |
| figma-use | 233 / 2,452 | 546 | "**MANDATORY prerequisite** - you MUST invoke this skill BEFORE every `use_figma` tool call. NEVER call..." (capitals/bold; a vendor-partner skill) | assets, references, maintainers.yml |
| sentry | 120 / 548 | 201 | "Use when the user asks to inspect Sentry issues or events..." | assets |
| security-threat-model | 81 / 763 | 412 | "Repository-grounded threat modeling that enumerates ... " (capability first) | references |
| cli-creator | 160 / 1,587 | 334 | "Build a composable CLI for Codex from ..." (capability first, then "Use when") | references |
| define-goal | 99 / 870 | 380 | "Help the user define a concrete, measurable goal ..." | none |
| jupyter-notebook | 107 / 521 | 237 | "Use when the user asks to create, scaffold, or edit Jupyter notebooks..." | assets, references, scripts |
| yeet | 132 / 1,091 | 134 | "Use only when the user explicitly asks to stage, commit, push, and open a GitHub pull request in one flow..." (explicit-use phrasing in the description, yet no `allow_implicit_invocation: false`) | assets |
| screenshot | 267 / 983 | 220 | "Use when the user explicitly asks for a desktop or system screenshot..." | assets, scripts |
| hatch-pet | 539 / 5,025 | 572 | "Create, repair, validate, visually QA, and package ..." | references, scripts |
- Frontmatter keys across all 39: 33 = {name, description}; 6 = {name, description, metadata}. Every skill has `agents/openai.yaml` with `interface.display_name`, `short_description`, `default_prompt` (e.g. pdf: display_name "PDF Skill", short_description "Create, edit, and review PDFs", default_prompt "Create, edit, or review this PDF and summarize the key output or changes."); icons present on many. Only chatgpt-apps' yaml has `policy: allow_implicit_invocation: true`.
- "Do not use / not for" wording appears in only ~10 of 39 SKILL.md files (grep count, includes body text, so descriptions with true negative triggers are fewer).
- The codex-repo contains no `.codex/skills` or `.agents/skills` SKILL.md files (searched `find` for SKILL.md, only `codex-rs/skills/src/assets/samples/*`). openai/plugins has `.agents/skills/plugin-creator`.
- The measured curated skills mostly pre-date the Aug 2026 rewrite and follow the older "description holds the trigger, Use when..." convention; a SKILL.md body "When to use" section is not checked.

### Inferences
- OpenAI's own corpus still uses the Anthropic-era recipe (verb-led capability + "Use when ..." in description, scripts/references/assets, <500 lines) even though the 2026-08 creator text de-emphasises it. `agents/openai.yaml` is applied universally (a convention the creator mandates as "recommended").
- Judgement: explicit-only skills are expressed in description wording rather than in the policy file in practice (yeet).

### Gaps
- Did not measure all 39 skills programmatically beyond the 13 shown; did not check .experimental skills.

## Q4. OpenAI's official authoring advice (docs and blog posts)

### Takeaway
All of this section comes from WebSearch summaries or third-party mirrors, not from direct page reads (developers.openai.com is blocked). OpenAI's docs say: the description decides routing, so state scope and boundaries; keep skills narrow; progressive disclosure; start with `$skill-creator`; evaluate with 10-20 prompts and deterministic checks on `codex exec --json` traces; add negative examples to descriptions when many skills compete.

### Cited Findings (all labelled WebSearch summary unless noted)
- Codex "Build skills"/"Agent Skills"/"Create skills" docs (summary): description drives implicit selection; "write concise descriptions with clear scope and boundaries"; put main use case and trigger words first in case descriptions are shortened (this "front-load" line surfaced via a mirror, doc.jarvisuni.com, not the official page); prefer narrow, modular skills, one job each; Codex sees only name, description and path first and loads the body on selection; `$skill-creator` in CLI/IDE ("In ChatGPT, start with @skill-creator") asks "what the skill does, when it should trigger, and whether it should stay instruction-only or include scripts"; startup errors usually come from a multi-line or too-long name/description; `allow_implicit_invocation: false` in `agents/openai.yaml` blocks implicit selection while `$skill` still works; plugins recommended for distribution, skill folders for local work. Skill locations include `$CWD/.agents/skills`, user, admin and system levels. — [WebSearch summary of developers.openai.com/codex/skills and /codex/skills/create-skill](https://developers.openai.com/codex/skills); [plugins build page](https://developers.openai.com/plugins/build/skills) (summary: "The description determines when the model considers the skill. State the workflow and the conditions that should trigger it. Put detailed procedure, format, and safety instructions in the body."); [mirror](https://doc.jarvisuni.com/openai/codex/skills)
- Blog "Testing Agent Skills Systematically with Evals" (Dominik Kundel, Gabriel Chua, ~Jan 2026; summary): "The fastest way to get started is to use Codex's built-in skill creator"; evals are "lightweight end-to-end tests: run the agent, record what happened, and score the result against a small set of rules"; 10-20 prompts per skill is enough; capture JSONL with `codex exec --json` and write deterministic checks on `command_execution` events; count command executions to catch looping. A secondary DEV Community article attributes a four-part framework (Outcome, Process, Style, Efficiency) - unverified against the original. — [post](https://developers.openai.com/blog/eval-skills) (search snippet only); [DEV article](https://dev.to/wonderlab/is-your-skill-actually-good-systematically-validating-agent-skills-with-evals-4nnm)
- Blog "Shell + Skills + Compaction: Tips for long-running agents that do real work" (Charlie Guo; summary): adding skills can initially lower correct triggering (Glean reported about a 20% drop in targeted evals) and recovered after adding negative examples and edge-case coverage in descriptions; recommended: write explicit "don't call this skill when" cases and say what to do instead; the model sees name, description and path and uses that metadata to decide. The user's lead ("write descriptions like routing logic with use when / don't use when") is consistent with this, but I did not read the exact wording. Compaction should be a default long-run primitive, with a standalone `/responses/compact` endpoint. — [post](https://developers.openai.com/blog/skills-shell-tips) (summary); an openclaw issue titled "Improve skill descriptions with routing logic and negative examples" paraphrases it: [issue 14748](https://github.com/openclaw/openclaw/issues/14748)
- API Skills guide (summary): skills attach to the hosted shell via `skill_reference` with integer or "latest" `version`; upload a directory (multipart) or one `.zip` with a single top-level folder; max 50 MB zip, 500 files per version; exactly one SKILL.md; "front matter is validated against the Agent Skills specification"; local shell does not support `skill_reference`; first-party skills such as `openai-spreadsheets` referenceable by ID. Limits not re-verified. — [guide](https://developers.openai.com/api/docs/guides/tools-skills)
- openai/skills README and contribution rules: not read in this pass beyond the deprecation commit (778b0e6). (README.md and contributing.md exist at repo root of the clone; not summarised.)

### Inferences
- OpenAI's official line has two halves: author-time brevity (creator skill) and routing-time explicitness (negative examples in descriptions when many skills coexist). The creator's Aug 2026 text mirrors this ("adding exclusions only when they prevent likely misrouting").

### Gaps
- Direct page text for the four developer pages could not be read. The exact "Use when / Don't use when" wording from the tips post is unconfirmed. ChatGPT's own "create skill" UI flow: only seen as `@skill-creator` in the docs summary.

## Q6. Cursor: built-in create-skill skill and official docs

### Takeaway
Cursor's built-in skills live in `~/.cursor/skills-cursor/` (create-skill, create-rule, create-subagent, migrate-to-skills, update-cursor-settings). Cursor does not publish them; I found one faithful-looking copy of `create-skill` (190 lines) in an unrelated repository. It is a near-paraphrase of Anthropic's creator principles in a much shorter, checklist form with a requirements-gathering step that explicitly allows inferring from conversation context. Cursor's official docs (via search summaries) document `disable-model-invocation`, `paths`, four discovery directories and `/migrate-to-skills`.

### Cited Findings
- Evidence the directory and built-ins exist: Cisco skill-scanner dataset lock `official-bundled-skills.lock.json` (local: skill_quality_tooling/cisco-skill-scanner/evals/datasets/) lists "anysphere/cursor-bundled-skills", `root_locator: $HOME/.cursor/skills-cursor`, 24 packages / 39 files / 246,461 bytes, `tool_version: 2026.08.31-4057e58`, "first_party_evidence: Cursor-managed skills-cursor root and sync manifest". Docs summary: built-in `/create-skill`, `/create-rule`, `/create-subagent`, `/migrate-to-skills` (Cursor 2.4+); create-subagent and migrate-to-skills have auto-invocation disabled. — [Cursor docs via search summary](https://cursor.com/docs/skills)
- Source of the text: GitHub coco-research/coco (also reached as rkz91/coco, byte-identical), file `adapters/cursor/skills/create-skill/SKILL.md`, introduced in commit d53cc6c (2026-04-25, "Coco v0.1.0 - initial public OSS release") and unchanged since (HEAD 5f36db2, 2026-12-05). The same folder holds create-rule (113 lines), create-subagent (222), migrate-to-skills (130), update-cursor-settings (79): the five Cursor built-ins. Trust: moderate. It is a vendor-adapter repository that ships these as Cursor-only skills, with no stated provenance or licence; text includes Cursor-specific mentions (AskQuestion tool, `skills-cursor` reservation) that match independent search snippets from Tessl pages (xstongxue/best-skills and saski/arnesto create-skill, headed "Creating Skills in Cursor") and a Cursor forum post quoting "never create skills in ~/.cursor/skills-cursor/". Those other copies could not be fetched (tessl.io blocked). It predates 2026-04-25, so a later (Aug 2026, v2026.08.31) built-in may differ, notably it has no mention of `disable-model-invocation` or `paths`. Treat as a historical snapshot (spring 2026 or earlier). Local copy: openai_and_cursor/cursor_copies/coco_rkz91_coco.md.

#### Card: Cursor built-in `create-skill` (copy from coco 3e10b9c/d53cc6c, 2026-04-25)
1. Identity: `create-skill`; Cursor/Anysphere built-in under `~/.cursor/skills-cursor/create-skill/`; licence not declared; copy at coco-research/coco `adapters/cursor/skills/create-skill/SKILL.md`; invoked `/create-skill`.
2. Lineage: derived from Anthropic's Skill authoring best-practices (Concise is Key; "Default assumption: The agent is already very smart"; Degrees of Freedom table high/medium/low; 500-line cap; one-level-deep references; third-person descriptions; templates/examples/workflow/feedback-loop patterns; name 64/1024 limits; "No time-sensitive information"). It does NOT contain "public good", `init_skill.py`, or "Planning the Reusable Skill Contents" (so not a copy of the creator skill; adapted from the best-practices doc).
3. Frontmatter: `name: create-skill`; `description: Guides users through creating effective Agent Skills for Cursor. Use when the user wants to create, write, or author a new skill, or asks about skill structure, best practices, or SKILL.md format.` No other fields.
4. Size: 190 lines; no bundled files in the copy.
5. Outline: `# Creating Skills in Cursor` > `## Before You Begin: Gather Requirements` (`### Inferring from Context`, `### Gathering Additional Information`) > `## Skill File Structure` (Directory Layout; Storage Locations; SKILL.md Structure; Required Metadata Fields) > `## Writing Effective Descriptions` (Description Best Practices) > `## Core Authoring Principles` (1 Concise is Key; 2 Keep SKILL.md Under 500 Lines; 3 Progressive Disclosure; 4 Set Appropriate Degrees of Freedom) > `## Common Patterns` (Template; Examples; Workflow; Feedback Loop) > `## Skill Creation Workflow` (Phase 1 Discovery; 2 Design; 3 Implementation; 4 Verification) > `## Summary Checklist` (Core Quality; Structure).
6. Process: gather six items (purpose and scope; target location personal `~/.cursor/skills/` vs project `.cursor/skills/`; trigger scenarios; key domain knowledge; output format preferences; existing patterns). "Inferring from Context: If you have previous conversation context, infer the skill from what was discussed. You can create skills based on workflows, patterns, or domain knowledge that emerged in the conversation." (F13 = Y.) Ask via AskQuestion tool when available, else conversationally. Then Discovery -> Design (draft name, description, outline, supporting files) -> Implementation -> Verification (line count, description specificity, terminology consistency, file references). No explicit approval gate, no find-before-create (F37 = N).
7. Signature language (verbatim from the copy): "The description is **critical** for skill discovery."; "**Write in third person** (the description is injected into the system prompt)"; "Include both WHAT and WHEN"; "Good: "Extract text and tables from PDF files, fill forms, merge documents. Use when working with PDF files or when the user mentions PDFs, forms, or document extraction." / Vague: "Helps with documents""; "**Default assumption**: The agent is already very smart. Only add context it doesn't already have."; "Keep references one level deep ... Deeply nested references may result in partial reads."; "**IMPORTANT**: Never create skills in `~/.cursor/skills-cursor/`. This directory is reserved for Cursor's internal built-in skills and is managed automatically by the system."; "For optimal performance, the main SKILL.md file should be concise."
8. Produces: `skill-name/SKILL.md` plus optional reference.md, examples.md, scripts/ (validate.py, helper.sh). Storage table personal vs project. Fields table: name max 64, lowercase letters/numbers/hyphens; description max 1024, non-empty. Skeleton: frontmatter + `# Your Skill Name` + `## Instructions` + `## Examples`.
9. Tooling: none (no scaffold or validator). AskQuestion tool use.
10. Testing: only a "Verification" phase and a checklist; no trial runs.
11. Voice: second-person imperative with tables, good/avoid pairs, a checkbox checklist, `**IMPORTANT**` once.
12. Distinctive: explicit conversation-context inference; AskQuestion tool use; reserved-directory guard; short.
13. Weaknesses: omits `disable-model-invocation` and `paths` (the ability/workflow question is not asked); pattern sections are one-liners without content; no testing; the checklist says "Workflows have clear steps" without teaching.

- Cursor docs on authoring (WebSearch summaries; cursor.com blocked): required `name` (lowercase letters, numbers, hyphens; must match parent folder per a community guide) and `description`; optional `license`, `compatibility`, `metadata`, `disable-model-invocation` ("When true, the skill is only included when explicitly invoked via /skill-name. The agent will not automatically apply it based on context."), and `paths` (glob patterns as comma-separated string or YAML list; "The skill only applies when the agent works with files that match"). Discovery directories: `.agents/skills/`, `.cursor/skills/`, `~/.agents/skills/`, `~/.cursor/skills/`, including nested monorepo subdirectories (a third-party guide also says Claude and Codex directories are read; unconfirmed). Migration: `/migrate-to-skills` converts "Applied intelligently" rules and slash commands to skills; commands become skills with `disable-model-invocation: true`. Without a description the agent is unlikely to pick the skill on its own, but you can invoke it by name. Cursor loads only name+description at startup. Sources: [cursor docs](https://cursor.com/docs/skills), [help page](https://cursor.com/help/customization/skills), [hutchic/.cursor mirror](https://github.com/hutchic/.cursor/blob/main/docs/cursor-skills.md), [forum thread on flag ignored in .agents/skills](https://forum.cursor.com/t/disable-model-invocation-true-ignored-in-agents-skills/166846), [forum thread on plugin skills hidden from the / palette](https://forum.cursor.com/t/disable-model-invocation-true-completely-hides-plugin-delivered-skills-from-command-palette/155748). Conflict: one community post says `paths`, `disable-model-invocation`, `icon`, `color` are Cursor additions; another lists license/compatibility/metadata as Cursor extras; unresolved.
- migrate-to-skills copy (coco): frontmatter includes `disable-model-invocation: true`; body "CRITICAL: Preserve the exact body content. Do not modify, reformat, or "improve" it - copy verbatim." (coco `adapters/cursor/skills/migrate-to-skills/SKILL.md`, 130 lines). Shows Cursor's own use of manual-only for workflow skills.

### Inferences
- Cursor's creator is the thinnest of the specimens: a condensed Anthropic best-practices page plus a gather-requirements step. Its one notable addition over Anthropic's creator is the explicit "infer from previous conversation context".
- Judgement: Cursor docs treat user-invoked workflows as ordinary skills with a flag (commands migrate to `disable-model-invocation: true`), the same model the owner plans.

### Gaps
- No access to cursor.com, forum or changelog text; no copy of the current (2026-08 or later) built-in create-skill; Tessl/LobeHub copies not read; Cursor's size guidance and description advice not seen in the official docs (the 500-line, third-person, WHAT+WHEN rules are only in the third-party copy).

## Q7. Cross-vendor: description style, size guidance, user- versus model-invoked

| Topic | OpenAI (Codex) | Cursor |
|---|---|---|
| Description style | Aug 2026 creator: brief "what it does and when it applies", add boundary only to prevent likely misrouting; no capability lists or catchalls. Old text (Anthropic-inherited, still in openai/skills): all when-to-use info in description. Docs: concise, clear scope and boundaries, front-load use case/trigger words (mirror). Blog: negative examples when many skills compete. Curated corpus: "Use when ..." sentences 134-572 chars. | Third person, specific trigger terms, WHAT and WHEN (third-party copy of built-in); max 1024 chars |
| Size guidance | Old: body <500 lines, <5k words; metadata ~100 words. New: none numeric, "as short as the task permits"; validator caps description 1024 and name 64. API: 500 files, 50 MB per upload. | 500 lines (copy); name 64, description 1024 |
| Invocation | Implicit by default; `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for explicit-only (`$skill`); creator says ask only if unclear and never infer explicit-only from sensitivity | `disable-model-invocation: true` in SKILL.md frontmatter; `/skill-name`; migrated commands get it; `paths` to scope by file globs |
| Metadata for UI | `agents/openai.yaml` interface (display_name, short_description 25-64 chars, default_prompt must mention `$skill-name`, icons, brand_color) | none documented |

## Coverage matrix (Y / P / N)
| Code | OpenAI skill-creator, current (codex 93f105d) | OpenAI skill-creator, openai/skills (4ab6e0f) | OpenAI plugin-creator | Cursor create-skill (copy) |
|---|---|---|---|---|
| F01 | Y | Y | P | Y |
| F02 | P (name 64 in text; validator 64/1024) | Y | N | Y |
| F03 | Y | Y | Y | Y |
| F04 | P (avoid catchalls) | Y | N | Y |
| F05 | P ("meaningful boundary", only to prevent misrouting) | N | N | N |
| F06 | Y | Y | N | Y |
| F07 | Y | Y | N | Y |
| F08 | N (explicitly no target) | Y (500) | N | Y (500) |
| F09 | Y | Y | N | Y |
| F10 | Y | Y | N | P |
| F11 | Y | Y | N | N |
| F12 | P (ask only if needed) | Y | N | Y |
| F13 | N | N | N | Y: "If you have previous conversation context, infer the skill from what was discussed." |
| F14 | P | Y | N | P |
| F15 | Y (init_skill.py) | Y | Y | N |
| F16 | P | Y (imperative) | N | N |
| F17 | N (illustrative only) | P (4 patterns in init template) | N | P |
| F18 | P | P | N | Y (good/avoid) |
| F19 | N | N | N | N |
| F20 | Y | Y | P | P (checklist) |
| F21 | Y (default ~/.codex/skills) | N | Y | Y |
| F22 | Y (forward-testing) | N | N | N |
| F23 | N | N | N | N |
| F24 | N | N | N | N |
| F25 | Y | N | N | N |
| F26 | Y | Y | N | N |
| F27 | Y | Y | P | N |
| F28 | Y (openai.yaml policy) | P (metadata only) | N | N (not in copy) |
| F29 | N | N | N | N |
| F30 | N | N | N | N |
| F31 | P (scope/permission preservation) | N | N | N |
| F32 | N | N | N | N |
| F33 | N | N | N | N |
| F34 | P (approval before risky forward-tests) | N | P (ask repo vs home) | P (AskQuestion) |
| F35 | N | N | N | N |
| F36 | N | N | N | N |
| F37 | N | N | N | N |
F13/F37 quotes: only Cursor F13 above. Nothing qualifies for F37. skill-installer is a catalogue lister, not a find-before-create step (P at most, not scored).

## Convergence notes
- Inherited text: OpenAI's Dec 2025 to Feb 2026 creator is Anthropic's text with "Claude" -> "Codex" (diff shows only substitutions, a new Skill Naming section, and init-script flags). Cursor's text shares Anthropic's best-practices wording ("Default assumption", Degrees of Freedom, 500 lines, one level deep, third person) but is not the creator skill.
- Independent agreement: both vendors cap name at 64 and description at 1024, require name+description, and use description as the routing hook; both default to project/user skill folders; both add some user-invocation control (Codex via `agents/openai.yaml`; Cursor via frontmatter flag).
- Divergence: OpenAI (Aug 2026) moves away from prescriptive size caps and structure toward scope preservation and risk-proportional specificity; Cursor keeps the older recipe.

## Implications for create-skill
1. Judgement: adopt OpenAI's Aug 2026 principle "preserve user intent and scope; approval to complete a task does not expand its scope" for generated skills that mutate external systems (source: codex 5e32f72 text).
2. Ask the ability-vs-workflow question but follow OpenAI's rule: do not infer manual-only from sensitivity; confirm with the owner (codex SKILL.md "Do not infer explicit-only invocation from sensitive operations").
3. Support "from conversation": Cursor's wording is the only specimen here with it; reuse its idea ("infer the skill from what was discussed"), then still confirm with the owner.
4. Add a forward-testing step modelled on OpenAI 3b1c78a: fresh agent, realistic request `Use $skill at /path to ...`, pass raw artifacts not diagnosis, tester must not know it is testing, clean artifacts between runs, ask before long or risky runs. Pairs with the planned `evaluate-skill`.
5. Description guidance: what + when, a boundary only when similar skills exist; OpenAI's blog adds that negative examples recover triggering when many skills compete (secondary source).
6. Validator: borrow quick_validate checks (name regex, no leading/trailing/double hyphen, 64 cap, 1024 cap, no angle brackets, unknown-key rejection, unfinished `[TODO:` detection outside code fences). Judgement: also check name equals folder (not checked by OpenAI's script) and referenced-file existence.
7. No find-before-create exists in any OpenAI/Cursor specimen; this feature is novel relative to them.
8. Do not copy the 500-line/"<5k words" cap as sacred; OpenAI deliberately dropped it ("A large upper bound is not a target").
9. Cursor's reserved-directory guard (`never create skills in the built-in directory`) is a useful pattern: state where not to write.
10. Keep the "What not to include" list (no README/CHANGELOG etc.), which survives in both OpenAI versions.

## Not found / unverified
- Direct text of developers.openai.com pages (Agent Skills, Create skills, both blog posts, API Skills guide) and cursor.com docs: blocked; everything is from WebSearch summaries or mirrors.
- Exact "use when / don't use when" wording in the Shell+Skills+Compaction post.
- Complete commit history of the Codex-bundled skill-creator (only six snapshots: 85ce91a 2026-02-21, 3b1c78a 2026-03-10, 59533a2 2026-03-16, 5e32f72 2026-08-13, 84aa752 2026-09-01, 93f105d 2026-11-23).
- Current (Aug 2026+) Cursor built-in create-skill text; only the spring 2026 coco copy was obtained; Tessl copies unreadable.
- Stars/installs of openai/skills; the Codex app or ChatGPT UI "create skill" flow beyond `$skill-creator` / `@skill-creator`.
- Whether Cursor requires `name` to match the folder (community claim only).

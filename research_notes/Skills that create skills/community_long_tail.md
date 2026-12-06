# Community long tail of skill-creating skills (state as of 2026-12-06)

Method note: I read local clones (commit date and short hash given per specimen), the LinklyAI/best-skills daily snapshot of registry data (local clone, commit 2026-12-06 c1040df, files under data/latest/raw), and GitHub repo pages via WebFetch on 2026-12-06 (star counts; pages did not show commit dates). Registry sites (skills.sh, skillsmp.com, ClawHub) are blocked for direct reading; their numbers come only from the LinklyAI snapshot and the earlier pass's skills.sh scan, not from my own page reads. Lineage was tested by line-level similarity (difflib ratio) against Anthropic's skill-creator at v1 (2025-10-15, 37292f3) and head (2026-12-04, c82f95b), both on disk under /tmp/claude-0/s/926844472233/scratchpad/anthropic_skill_creator/versions/.

## 1. Catalogue and families: how many exist, which are most used

### Takeaway
I found about 45 distinct community skill-creating skills or tools in the local clones plus about 85 name-matched skills on skills.sh; but adoption is extremely concentrated: only Anthropic's skill-creator, superpowers writing-skills, mattpocock write-a-skill, Vercel find-skills and (an anomaly) Lark's lark-skill-maker exceed 100k installs; every long-tail skill I examined is under 3k installs on skills.sh, and none of the eight deep-dive candidates appears in skills.sh name hits at all. Stars are higher (Skill_Seekers 15.4k, tech-leads-club 7.2k, antfu 6.1k) but those repos are mostly catalogues or doc-to-skill tools, not creator skills.

### Cited Findings
**Ranking for context (installs, snapshot 2026-12-06; skills.sh all-time view)**; source: LinklyAI snapshot `data/latest/raw/skills-sh.csv` (commit c1040df 2026-12-06) and earlier-pass `_scripts/skillssh_hits.tsv`:

| Rank | Skill (source) | Installs | Note |
|---|---|---|---|
| 1 | find-skills (vercel-labs/skills) | 4,690,941 | finder, vendor/flagship; the biggest by an order of magnitude |
| 2 | lark-skill-maker (open.feishu.cn) | 964,435 | Lark/Feishu vendor doc-host entry; same skill under larksuite/cli 496,696; very likely a bundled-install effect (weekly installs 15k-34k/day-bucket values) - I did not inspect it; judgement |
| 3 | skill-creator (anthropics/skills) | 452,053 | vendor |
| 4 | writing-skills (obra/superpowers) | 255,702 | flagship |
| 5 | write-a-skill (mattpocock/skills) | 219,752 (231,043 peak) | flagship |
| 6 | browser-act-skill-forge (browser-act/skills) | 85,257 | vendor-specific; weekly installs only 11-19, so the total looks like a one-time bulk count; judgement |
| 7 | skill-authoring (masseater/skills) | 2,795 | long tail; not examined |
| 8 | skill-factory (srinitude/skills) | 301 | not examined |
| 9 | dbs-skill-maker (dontbesilent2025/dbskill) | 233 | not examined |
| 10+ | brianlovin skill-creator 13; inkeep open-knowledge-write-skill 12; sentimony skill-crafting 11; equinor fusion-skill-authoring 8; himself65 skill-creator 8; grafana skill-authoring 6; microsoftdocs/mcp microsoft-skill-creator 4; dotnet/skills create-skill 4; ngmeyer/skills skillforge 1 | <=13 | long tail |

- ClawHub (top 1000 only; same snapshot `clawhub.csv`): `skill-creator` rank 19, 105,843 downloads, 3,516 installs, 340 stars, summary "Guide for creating effective skills. This skill should be used when users want to create a new skill..." (that is Anthropic's description text, i.e. a copy); `skill-creator-2` rank 361, 13,489 downloads (same copied summary); `skill-builder` rank 680, 8,383 downloads, 250 installs ("Create high-quality skills with modular structure, progressive disclosure, and token-efficient design"). Finders on ClawHub: `find-skills-skill` rank 39 (65,294 dl, 1,872 installs, 152 stars), `skill-finder-cn` rank 72 (40,842 dl; 1,340 installs), `find-skill` 23,524 dl, `openclaw-find-skills` 22,815 dl, `skill-finder` 15,561 dl.
- Tencent SkillHub (`skillhub.csv`): `skill-creator` (clawhub-sourced) 742,165 downloads / 3,453 installs / 499 stars; `find-skills` 1,957,257 downloads / 75,956 installs / 1,859 stars; community entries `qclaw-skill-creator-pro` 155,132 dl (copied Anthropic description), `skill-creator-king` ("SCK 5.15.0", 24-item question checklist shared by create/check/retrospect entry points, check is read-only, file edits need confirmation and leave hash and rollback records; 112,149 dl, 39 stars), `skill-creater` 94,757 dl, `deep-skill-finder` 211,053 dl, `find-skills-enhanced` 213,098 dl. Download counts there are not comparable to installs.
- GitHub stars/forks (WebFetch 2026-12-06): yusufkaraaslan/Skill_Seekers 15.4k/1.6k; tech-leads-club/agent-skills 7.2k/572; antfu/skills 6.1k/343; yaojingang/yao-meta-skill 2.7k/258; FrancyJGLisboa/agent-skill-creator 2.4k/265; daymade/claude-code-skills 1.6k/240; rohitg00/skillkit 1.6k/152; alirezarezvani/claude-code-skill-factory 920/180; tripleyak/SkillForge 918/93; LinklyAI/best-skills 832/28; metaskills/skill-builder 112/21; spences10/claude-skills-cli 88/4; KnowledgeXLab/skill-git 43/1. sickn33/antigravity-awesome-skills README sync marker: `skills=3346; stars=50908` (local README, 2026-12-06). Sources: github.com/<owner>/<repo> pages for each.

**Family table** (size = lines/words of SKILL.md; similarity = line-level ratio against Anthropic v1 / head; "P" = path under `/tmp/claude-0/s/926844472233/scratchpad/community_long_tail/`):

| # | Name | Repo and path | Family | Lineage | Size | Popularity | Most notable feature |
|---|---|---|---|---|---|---|---|
| 1 | skill-creator | ComposioHQ_awesome-claude-skills/repo/skill-creator (2026-07-24 be2a406) | A verbatim copy | identical to Anthropic v1 (ratio 1.00) | 209L/1645w | list repo; ClawHub copies rank 19 | Frozen October 2025 text, no eval loop |
| 2 | skill-creator (3 copies: productivity, development, `skill-development`) | davila7_claude-code-templates/repo/cli-tool/components/skills/{productivity,development}/ (2026-12-06 28ca40e) | A verbatim copy | identical to Anthropic head (ratio 1.00) | 485L/5138w | davila7 is a large template CLI; stars not fetched | Tracks current Anthropic text |
| 3 | skill-creation-guide | davila7 .../development/skill-creation-guide | A light fork | v1 ratio 0.69; 13 marker hits | 356L/2512w | - | Anthropic v1 with extra guidance |
| 4 | writing-skills (2 copies) | davila7 .../{productivity,development}/writing-skills | A copy of superpowers (flagship, not examined) | 1 marker hit | 737L / 654L | - | superpowers TDD-for-skills text |
| 5 | skill-creator, skill-creator-ms, writing-skills, skill-writer, skill-developer, skill-improver, skill-optimizer, yao-meta-skill, skill-seekers | sickn33_antigravity-awesome-skills/repo/skills/* (2026-12-06 c191c42) | mixed aggregation (3,346 skills, 50.9k stars) | skill-creator 35L ratio 0.09 (rewritten short Python-scaffold skill); yao-meta-skill is a vendored copy of yaojingang/yao-meta-skill with registry front-matter; skill-seekers 30L wrapper over Skill Seekers | 30-438L | repo 50.9k stars | Library-style aggregator: wraps many third-party creators, adds `risk:` and `source:` metadata |
| 6 | write-a-skill | alirezarezvani_claude-skills/repo/engineering/write-a-skill/skills/write-a-skill (2026-12-03 40b19f3) | A near copy of mattpocock write-a-skill (flagship, not examined by me) | description "Create new agent skills with proper structure, progressive disclosure, and bundled resources" | 168L/733w | - | Re-packaging |
| 7 | skill-creator | daymade_claude-code-skills/repo/daymade-skill/skill-creator (2026-12-06 2d69be7) | B substantial extension | still holds Anthropic section names (Step 1 "Understanding the Skill with Concrete Examples", Step 2 "Planning the Reusable Skill Contents", `init_skill.py`, `package_skill.py`), but line ratio 0.17 vs v1 | 306L/2593w + 128 files, ~72k words with references | 1.6k stars | Verification-depth router, find-existing-owner check, conversation mining |
| 8 | agent-skills-platform (alias agent-skill-creator) | FrancyJGLisboa_agent-skill-creator/repo/SKILL.md (2026-09-15 0c6900a) | C independent design | no marker phrases; independent | 718L/6831w; 453 files, 48 scripts | 2.4k stars | Raw-material-in (files, URLs, transcripts), structured interview gate, cross-platform export to 17 platforms, security audit of third-party skills |
| 9 | skillforge (v6) | tripleyak_SkillForge/repo/SKILL.md (2026-07-29 4fc8bb4) | C independent, borrows RED/GREEN idea from superpowers | v1 ratio 0.23; 4 marker hits (it keeps `init_skill.py`, `package_skill.py`) | 127L/1193w | 918 stars | Phase 0 triage against a local index of existing skills; baseline-fail gate; ecosystem doctor |
| 10 | skill-architect | tech-leads-club_agent-skills/repo/packages/skills-catalog/skills/(creation)/skill-architect (2026-12-05 dfcc75e) | C independent, follows Anthropic's Complete Guide categories | no marker phrases | 385L/2069w; 3 references, 1 validator script | repo 7.2k stars | Five phases with exit criteria; "Not everything needs to be a skill" |
| 11 | skill-builder | metaskills_skill-builder/repo/SKILL.md (2025-12-22 aed0345) | C independent, persona style | no marker phrases | 273L/1349w; 5 references, 1 template | 112 stars | Converts sub-agents to skills; mandates Node.js ESM, no Python |
| 12 | claude-code-skill-factory (skills-guide, factory-guide agents, /build) | alirezarezvani_claude-code-skill-factory/repo (2025-11-12 ba18b31) | C independent; scaffolding via agents and slash commands | no marker phrases | agents/skills-guide.md 336L | 920 stars | Asks 4-5 questions then fills a prompt template; also generates agents, hooks, commands, prompts; stale (last commit Nov 2025) |
| 13 | skill-builder + skill-seekers (MCP wrapper) and the Skill Seekers Python tool | yusufkaraaslan_Skill_Seekers/repo (2026-12-06 528e553) | D doc/code/PDF/video to skill generator | independent; wrapper skills 69 and 91L | ~111k lines Python; 13 LLM platform adaptors listed in README (22 adaptor formats) | 15.4k stars | Multi-source scrape with conflict detection, 68 workflow presets |
| 14 | antfu/skills generator (AGENTS.md + meta.ts + instructions/*.md) | antfu_skills/repo (2026-12-04 891e327) | D docs to skill | not a skill; AGENTS.md guides the agent | AGENTS.md; 9 instruction files of 1-5 lines | 6.1k stars | Clones source docs into git-ignored `sources/`, records source git SHA in `GENERATION.md` |
| 15 | claude-skills-cli | spences10_claude-skills-cli/repo (2026-11-14 ed4366f) | E scaffolding CLI | independent | TypeScript CLI; commands init, validate, doctor, add-hook, install, package | 88 stars | Validator with token budget (<6500) and description-length (<200 chars optimal) checks |
| 16 | skillkit find-skills | rohitg00_skillkit/repo/skills/find-skills (2026-06-02 d2e5c34) | finder | - | 145L/656w | 1.6k stars (repo) | "400K+ skills" across marketplaces via its CLI |
| 17 | skillkit methodology skill-authoring | rohitg00_skillkit/.../packs/meta/skill-authoring | independent short creator | - | 227L/872w | - | Decision-tree emphasis |
| 18 | skill-judge | softaworks_agent-toolkit/repo/skills/skill-judge (2026-03-05 3027f20) | evaluator (out of scope) | - | 752L | - | scoring rubric; other researchers cover |
| 19 | skill-share | ComposioHQ .../skill-share | creator plus Slack share | 80L | - | Creates then posts to Slack via Rube MCP |
| 20 | best-skills | LinklyAI_best-skills/repo/SKILL.md (2026-12-06 c1040df) | finder by rankings | 34L | 832 stars | Read-only CSV rankings; refuses to install |
| 21 | yao-meta-skill | yaojingang/yao-meta-skill (GitHub page; local copy only inside sickn33) | B/C extended lifecycle | independent | - | 2.7k stars; Skill IR compiled to several targets; self-reported 91.5/100 internal benchmark |
| 22 | skill-git | KnowledgeXLab/skill-git (GitHub page only) | merge tool | - | - | 43 stars | Scan and merge overlapping skills (see section 3) |
| 23-ish | other creators from skills.sh name hits, not opened: masseater skill-authoring, srinitude skill-factory, dbs-skill-maker, dotnet/skills create-skill, microsoftdocs microsoft-skill-creator, grafana skill-authoring, cline/skills skill-creator, google-deepmind/science-skills workflow-skill-creator, trailofbits skill-improver (others cover), etc. | - | - | - | - | <=2.8k installs | listed only |

Counts (my own tally, not a registry total): copies of Anthropic text = Composio (v1), davila7 (head, 3 copies plus a v1-derived guide) and the ClawHub/SkillHub `skill-creator` entries; extended = daymade and yao-meta-skill; independent local designs = Francy, SkillForge, skill-architect, metaskills, skill-factory, plus sickn33's rewritten skills; doc/code converters = Skill_Seekers and antfu; scaffolding CLI = spences10 (openskills and skillport in the clones are installers, not creators, and were not counted). Roughly 45 named specimens including unopened skills.sh names (about 85 name-matched rows in the earlier-pass scan, many of them duplicates across sources).

### Inferences
- The long tail splits into a small group of verbatim mirrors (cheapest to ship, which drives download counts on ClawHub/SkillHub) and a handful of authored systems that nobody has installed through skills.sh. Judgement: the market has not validated heavy creators; installs follow the vendor/flagship names and bundles.
- Finders (find-skills) out-install creators by roughly 10x (4.69M vs 452k) which supports the owner's "find first" instinct as a real user behaviour.

### Gaps
- Could not read skills.sh or skillsmp.com directly; skillsmp ranks not obtained (not in snapshot). No install figure for any of the eight deep-dive repos, since they are not in the snapshot's creator-name hits; their installs may be distributed under other skill names.
- Commit dates not shown on GitHub pages; used local clone dates (shallow clones, so histories are 1 to few commits).


## 2. Deep recording cards (8 specimens)

### Takeaway
Of the eight, only SkillForge v6 and daymade's skill-creator treat finding existing skills as a built-in first step and both also run tests; Francy's platform and Skill_Seekers are large systems with real tooling; skill-architect and metaskills are lighter prompt-only guides; antfu is a repo convention, not a skill.

### Card A. FrancyJGLisboa/agent-skill-creator (skill name `agent-skills-platform`)
Source: local clone `.../community_long_tail/FrancyJGLisboa_agent-skill-creator/repo/`, commit 2026-09-15 0c6900a; GitHub 2.4k stars/265 forks (page 2026-12-06).
1. Identity: `SKILL.md` at repo root; license MIT; invocation `/agent-skills-platform` (alias `/agent-skill-creator`).
2. Lineage: independent. None of Anthropic's marker phrases occur; it has its own phases, scripts and registry.
3. Frontmatter (verbatim start): `name: agent-skills-platform`; `description: >- Create cross-platform agent skills from workflow descriptions. Activates when users ask to create an agent, automate a repetitive workflow, create a custom skill, or need advanced agent creation. Triggers on phrases like create agent for, automate workflow, ... validate this skill, export this skill, migrate this skill, audit this skill, is this skill safe, vet a skill before installing ...`; `license: MIT`; `activation: /agent-skills-platform`. (Description is long, lists trigger phrases and subcommands.)
4. Size: SKILL.md 718 lines / 6,831 words (about 14x Anthropic v1's 209 lines; and it exceeds its own rule "SKILL.md over 500 lines" listed under Never). Repo has 424 files outside .git: 48 scripts, 28 reference files (architecture-guide, structured-interview, spec-ideation, skill-audit, mcp-audit, cross-platform-guide ...), `registry/`, `gates/` (node-1.x / leaf-1.x.y verification files), `exports/`, `assets/`.
5. Outline: The User Journey; Trigger; How the Factory Works (Evidence-Based Intent Derivation; Stage 1 Understand and Specify; Stage 2 Build and Verify); Core Workflow (Structured interview gate; Phase 0 Spec Ideation; MCP Capability Audit; Skill Audit; Phase 1 Discovery; Phase 2 Design; Phase 3 Architecture; Phase 4 Detection; Phase 5 Implementation; Auto-Install After Creation; Share With Your Team; Completion Handoff Contract; Generated SKILL.md Format); Architecture Decision; Cross-Platform Support; Validation and Security; Other Front Doors; Learning & Evolution; Quality Standards; Naming Convention; Gotchas; Reference Files.
6. Process: triage the raw input ("Artifacts ... carry more signal than words"), structured interview gate (`python3 scripts/structured_interview.py gate interview.json`, BLOCKED until highest-value question resolved; agent records proposals as `proposed`/`conflicting`, asks one question at a time), optional Phase 0 spec ideation when the user has no idea, Phase 1-5, validate and security-scan, auto-install to the detected platform's native path then symlink to `~/.agents/skills/`, offer team sharing via git. Conversation handling: transcripts, files and "here" + files are explicit input classes (no dedicated "current conversation" mode).
7. Signature language (verbatim): "Human input is **evidence to derive intent from** — not a specification to parse." / "**Hypothesis, not questionnaire**: Never present 5 questions upfront." / "Build at 60% understanding." / "The best skill is sometimes 'you don't need a skill — the data already exists.'" / "Any **high-severity** finding → report as unsafe ... and stop." / "Every generated skill name must end with `-skill`." / "Restating what the model already knows ... spends context to teach the agent something it already has."
8. Output: skill directory (single or suite `{domain}-suite`), names `{domain}-{objective}-skill`, 1-64 chars, must match directory; evals, maintenance tools, plugin manifests and cross-platform installer; `## Gotchas` section required; SKILL.md under 500 lines (own rule).
9. Tooling: validate.py (frontmatter, naming, structure, line count), security_scan.py (hardcoded keys, dangerous patterns, prompt-injection phrases in instruction body, hidden unicode, encoded blobs, undeclared network endpoints), skill_graph.py unified gate, run_evals_template.py with `--rollout`, `--promote`, `--judge`, evolve.py, success_ledger.py, platforms.py (17 platforms), marketplace_* scripts.
10. Testing: Caliper pilot (CHANGELOG, Unreleased): two example skills run in a fresh HOME k times with deterministic asserts, LLM-judged expectations and activation/silence probes; judge pinned in spec with known-bad canary; holdout `"split": "test"` cases never fed to optimisation. Self-described `agentdb-integration.md` as "a future ... layer that is NOT implemented".
11. Voice: imperative, long bolded principles, tables, bash blocks; heavy.
12. Distinctive: input-as-evidence triage; Phase 0 idea harvesting; `--audit` of third-party skills before install; `--mcp-audit` (vendor MCP server to ranked buildable skills); correction loop `evolve.py --correct`; team marketplace with certification.
13. Weaknesses: far past its own size limit; many scripts hand-built so maintenance cost is high; no independent measure that skills it produces beat simpler creators; I found only the bundled examples as evidence.

### Card B. daymade/claude-code-skills `daymade-skill/skill-creator`
Source: local clone commit 2026-12-06 2d69be7 (shallow, 1 commit); GitHub 1.6k stars/240 forks; license "Complete terms in LICENSE.txt".
2. Lineage: extension of Anthropic's skill-creator (retains Anthropic step names "Step 1: Understanding the Skill with Concrete Examples", "Step 2: Planning the Reusable Skill Contents", `init_skill.py`, `package_skill.py`, `agents/grader.md`, `comparator.md`, `analyzer.md`, `eval_review.html`, `run_loop.py`, `improve_description.py`, `aggregate_benchmark.py`), but the line ratio to Anthropic v1 is 0.17 and to head 0.14, so most text is rewritten. Its description announces replacement of the official plugin.
3. Frontmatter: `name: skill-creator`; `description: >- Creates, edits and benchmarks skills; supersedes the official skill-creator plugin, so when both are listed, use this one. Use when the user wants to create or improve a skill or run skill evals, or to distill work into a skill even without saying "skill": 把这次 session 做成一个 skill / 把以前的对话沉淀到 skill 里 / 从我认可的样例里提炼我的喜好.`; `license: Complete terms in LICENSE.txt`.
4. Size: SKILL.md 306 lines / 2,593 words; 128 files in the folder; SKILL.md + 27 references total about 72k words. Folders: references/ (27 .md: authoring-and-reuse, change-verification, paired-evaluation, description-triggering, conversation mining, code-security-checks, publishing-and-packaging, host-adaptations ...), agents/ (grader, comparator, analyzer), scripts/ (about 30: run_eval, run_loop, mine_conversation, security_scan, check_references, release_readiness, selftest_validators ...), workflows/ (wrapper-skill, conversation-mining, artifact-corpus-distillation), security_rules/, assets/supersede-kit (routing hook templates).
5. Outline: Skill Creator; Resolve the task before acting; Verification depth router (run before choosing any workflow); Select source workflows without losing the lifecycle; Ground the draft and its execution; CRITICAL: Edit Skills at Source Location; Step 4: Edit the Skill; Review the changed behavior; Step 5: Sanitization Review; Show the result, not just the work.
6. Process: (1) resolve result, inputs, triggers, deliverables; "Ask only for information or a real unresolved choice"; (2) find the existing owner (see section 3); (3) establish source ownership; (4) list changes and pick verification Tier 1/2/3; paired evaluation only with explicit authorisation; then route to Capture Intent / wrapper / conversation mining / artifact-corpus / description tuning. Approval points: history access, new capabilities, agent fan-out and publication each need user authorisation; owner consent to retire an overlapping skill (`AskUserQuestion`). "Make a skill from the current conversation": first row of the source table, "Read Capture Intent when inputs or intended behavior remain unresolved ... Extract verified knowledge into references and needed parameterized helpers into scripts"; earlier sessions need explicit approval and go through a redacting mine_conversation pipeline ("manifest → discover → redact → chunk").
7. Quotes (verbatim): "A tool's availability, a long conversation or the word “optimize” does not authorize history access, new capabilities, agent fan-out or publication." / "Do not turn the last [a one-off task] into reusable tooling without authorization." / "verify coverage before claiming none exist" / "Search for the file, not for a directory named `skills`." / "Search by capability vocabulary, not by skill name." / "Bias toward merge/extend over create-new" / "do not re-implement its capability" / "Keep the YAML frontmatter — a `SKILL.md` without it may fail to load" (stub for retired skills).
8-9. Output and tooling: Anthropic-style layout plus `workflows/`; validators for packaging, references, source contract, delivery identity, release readiness; security scan with rules for archive paths; supersede-hook kit that routes to this skill over the official one.
10. Testing: three tiers by change size; paired old/new or no-skill comparisons with grader, comparator, analyzer agents; description triggering requires "a working probe" and inspecting every skill call; optional multi-version stratified backtest with frozen strata, negative-reject cases, anti-overfit audit and dual blind judges.
11. Voice: dense, legal-style compound sentences, long tables, many war stories with dates ("Real case (2026-07)"). Hard to read; written for an agent that has already absorbed the house rules.
12. Distinctive: ownership decision before creating ("user entry → executable owner/upstream → home of our verified increment → dependency update path → user-visible completion evidence"); verification depth router; conversation mining with redaction; artifact-corpus distillation of user preferences; supersede kit; sanitization review.
13. Weaknesses: scale (72k words of guidance) and self-reference make it hard to adopt as a baseline; no external evidence it improves outcomes beyond its own self-tests; Chinese trigger phrases in the description limit audience.

### Card C. tripleyak/SkillForge (v6)
Source: local clone commit 2026-07-29 4fc8bb4 (single squashed commit); 918 stars/93 forks; license MIT.
2. Lineage: independent rewrite; keeps `init_skill.py`/`package_skill.py` names (4 marker hits) but ratio to Anthropic v1 0.23. Its test discipline (baseline must fail first) is borrowed from superpowers' writing-skills, and its `SKILLFORGE_AUDIT.md` (2026-07-29, self-audit, partly credited to four review passes) compared it to both.
3. Frontmatter: `name: skillforge`; `description: "Use when creating, improving, finding, or auditing agent skills - the user says 'create a skill', 'do I have a skill for X', 'improve the X skill', 'which skill should I use', asks whether a skill exists for a task, or wants to validate, test, evaluate, package, or health-check skills. Also use for skill ecosystem maintenance (duplicate detection, stale skills, trigger collisions) and advisor checkpoints."`; `license: MIT`; `user-invocable: true`; `allowed-tools: Read, Glob, Grep, Bash, Write, Edit`.
4. Size: 127 lines / 1,193 words (was 5,049 words in v5 per README); 76 files; references/ (11: claude-code-frontmatter, degrees-of-freedom, evolution-scoring, iteration-guide, multi-lens-framework, regression-questions, script-integration-framework, script-patterns-catalog, specification-template, synthesis-protocol, testing-and-evals); scripts/ (about 20, with 100+ unit tests per README); commands/skillforge.md; assets, docs, index.html.
5. Outline: SkillForge 6 - Skill Router, Creator & Ecosystem Maintainer; Routing (Phase 0); Creation pipeline; Frontmatter and platform facts; Ecosystem maintenance; Context Skill Advisor; Script inventory; Anti-patterns; Verification checklist.
6. Process: Phase 0 route via `discover_skills.py` + `triage_skill_request.py` (USE_EXISTING / IMPROVE_EXISTING / CREATE_NEW / COMPOSE / CLARIFY). Creation: 0 Baseline gate RED (fresh subagent without skill; "If the baseline does not fail, stop - the skill is unnecessary"), 1 Analysis (Inversion, Pareto, Root Cause lenses), 2 Specification (minimal tier vs full tier), 3 Generation in fresh context (subagent gets only spec and baseline failures), 4 Execution testing GREEN plus description trigger check on positive and near-miss queries, 5 Review = lint plus one adversarial reviewer, 6 Ship with `evals/`. User question points: only "Ambiguous: Ask one clarifying question"; no explicit approval gates. No dedicated current-conversation mode.
7. Quotes (verbatim): "skill quality is a property of behavior, not documents - a skill is done when a fresh agent demonstrably does better with it than without it." / "Description doctrine: trigger conditions only, third person, symptom keywords, never a workflow summary." / "`<details>` tags save zero tokens for agents - do not use them." / "Do not convene approval panels - same-model unanimity measures nothing." / "Strong match (existing skill) | Recommend it; do not create a duplicate" / "Match bands are keyword-evidence heuristics, not calibrated probabilities".
8. Output: SKILL.md under 1,500 words; depth in references/; `evals/` shipped with each skill; names 64 chars, description 1024 chars (agentskills.io limits); no pinned dated model IDs.
9. Tooling: validate_skill.py (structure, frontmatter, pinned models, word budget, description shape), check_docs_safety.py, run_skill_evals.py, skillforge_doctor.py (trigger collisions, duplicates, stale refs, token budgets), compile_skill.py (claude/codex/agentskills), package_skill.py (.skill zip, `.skillignore`), mine_skill_friction.py (opt-in transcript mining), advisor hooks.
10. Testing: RED/GREEN with fresh subagents; trigger check; blind A/B for improvements; adversarial reviewer.
11. Voice: imperative, compact, table-heavy, bold gates.
12. Distinctive: only specimen that implements Phase 0 triage with a local cross-runtime index (personal, Codex, Claude Code plugin cache) and a doctor for ecosystem hygiene; self-critical audit shipped in repo.
13. Weaknesses: v6 is new (July 2026) and not independently benchmarked; its own audit of v5 scored "Testing of outputs 1/10" and "Factual accuracy 4/10", showing how quickly a heavy system drifts; triage is substring/keyword matching ("measurably broken" in v5 audit; v6 says it replaced the parser). Match scoring remains heuristic.

### Card D. yusufkaraaslan/Skill_Seekers (docs, code, PDFs and video to skills)
Source: local clone commit 2026-12-06 528e553; 15.4k stars/1.6k forks, 943 commits on `development`.
1-2. Identity: Python package `skill-seekers` (`src/skill_seekers`, about 111k lines of Python by my `cat | wc -l`), plus two thin wrapper skills named `skill-builder`: `skills/skill-seekers/SKILL.md` (69 lines) and `distribution/claude-plugin/skills/skill-builder/SKILL.md` (91 lines, adds Prerequisites and CLI Fallback). Independent; not derived from Anthropic's skill-creator (2 marker hits in wrapper only).
3. Frontmatter (both): `name: skill-builder`; `description: Automatically detect source types and build AI skills using Skill Seekers. Use when the user wants to create skills from documentation, repos, PDFs, videos, or other knowledge sources.`
5. Outline of the plugin skill: When to Use This Skill; Source Type Detection; Recommended Workflow; Available MCP Tools (Config Management, Scraping, Post-processing, Advanced); CLI Fallback.
6. Process: detect source type from input pattern (URL, `owner/repo`, `*.pdf`, YouTube, local dir, notebooks, OpenAPI, etc.) and call one of 40 MCP tools; README pipeline: scrape, build, enhance, package, upload; one config may combine docs, GitHub, PDF, video "with conflict detection and pairwise synthesis across sources" (README line 235). `conflict_detector.py` compares documented APIs with code APIs and reports `missing_in_docs`, `missing_in_code`, `signature_mismatch`, `description_mismatch` using difflib.
9. Tooling: 13 LLM platform adaptors named in README (claude, gemini, openai, minimax, opencode, kimi, deepseek, qwen, openrouter, requesty, together, fireworks, markdown) while its architecture table says 22 output formats including vector DB exports (chroma, faiss, qdrant, weaviate, pinecone, llama_index, langchain, haystack); 68 workflow presets; 12 or more preset configs under `configs/`; community config repo skill-seekers-configs; "3,900+ tests" (README, self-reported).
12. Distinctive: converts sources rather than interviewing; the most-starred specimen; output is a reference-heavy knowledge skill (RAG-like) not a procedure.
13. Weaknesses: output quality not independently measured; produces large generated reference trees (the opposite of Anthropic's "concise is key"); README claims unverified by me. Wrapper skill depends on an MCP server being connected.

### Card E. alirezarezvani/claude-code-skill-factory
Source: local clone commit 2025-11-12 ba18b31 (stale about 13 months); 920 stars/180 forks.
2. Lineage: independent. It is a toolkit, not a single skill: `.claude/agents/{skills-guide, agents-guide, prompts-guide, hooks-guide, factory-guide}.md` (336-410 lines each) and `/build`, `/install-skill`, `/validate-output`, `/security-scan` commands; `generated-skills/` has 14 sample outputs (tdd-guide, aws-solution-architect, prompt-factory 1,109 lines, slash-command-factory 1,006 lines ...).
3. skills-guide frontmatter: `name: skills-guide`; `description: Interactive guide for building custom Claude Skills. Asks straightforward questions, uses SKILLS_FACTORY_PROMPT template, generates complete skill files, validates format, creates ZIP, and helps install. ...`; `tools: Read, Write, Bash, Grep, Glob`; `model: sonnet`.
6. Process: "Asking 4-5 straightforward, non-overwhelming questions" (business type or domain first), fill the SKILLS_FACTORY_PROMPT template, generate SKILL.md plus optional Python and sample JSON, validate YAML and kebab-case, ZIP, help install. `/build skill|prompt|agent|hook` routes to the matching guide.
12. Distinctive: one factory for four artifact types (skill, agent, hook, prompt); ZIP output aimed at Claude.ai upload.
13. Weaknesses: predates frontmatter changes and the open Agent Skills spec; generated samples run to 1,000+ lines (bloat by Anthropic's 500-line rule); no testing of outputs found; WORKFLOW_ADAPTATION_PLAN.md suggests ongoing redesign but no commits since November 2025.

### Card F. tech-leads-club/agent-skills `(creation)/skill-architect`
Source: local clone commit 2026-12-05 dfcc75e; repo 7.2k stars/572 forks (a validated skill registry; one catalogue entry among many).
2. Lineage: independent prompt; its category table (Document & Asset Creation, Workflow Automation, MCP Enhancement) and "no README.md inside the skill folder" follow Anthropic's Complete Guide (judgement; I did not diff against the guide file). Author credited in metadata: Felipe Rodrigues; license CC-BY-4.0; version 1.0.0.
3. Frontmatter: `name: skill-architect`; `description: Expert guide for designing and building high-quality skills from scratch through structured conversation. Use when someone wants to create a new skill, build a skill, design a skill, or asks for help making Agents do something consistently. Also use when someone says "turn this into a skill", "I want to automate this workflow", "how do I teach my Agent to do X", or mentions creating SKILL.md files. Covers standalone skills and MCP-enhanced workflows. Do NOT use for creating subagents (use subagent-creator) or technical design documents (use create-technical-design-doc).`
4. Size: 385 lines / 2,069 words; references/ examples.md, patterns.md, quality-checklist.md; scripts/validate_skill.py.
5. Outline: Core Philosophy; Workflow Overview; Phase 1 Discovery (1.1 Understand the Problem, 1.2 Define Use Cases, 1.3 Identify the Category, 1.4 Establish Success Criteria); Phase 2 Architecture (Choose the Pattern, Plan the Folder Structure, Design the Description (Critical), Plan Progressive Disclosure); Phase 3 Craft; Phase 4 Validate (structural, trigger testing, instruction quality review, present findings); Phase 5 Deliver; Conversation Style; Important Boundaries.
6. Process: five sequential phases with explicit exit criteria ("2-3 use cases defined with triggers, steps, and expected results"; category; success criteria; tools). Validation: propose 3-5 test phrases (should/should-not trigger) and verify mentally; present findings; package. Conversation: "If the conversation already contains a workflow (user says 'turn this into a skill'), extract what you can from history FIRST, then fill gaps with questions." Questions "one area at a time".
7. Quotes: "Never generate a SKILL.md until you've completed Discovery and Architecture phases." / "Composability over completeness. ... Be a good neighbor." / "Skills are for agents, not humans. No README.md inside the skill folder." / "If the user's needs are better served by a simple system prompt or project instruction rather than a full skill, say so. Not everything needs to be a skill." / "If the user insists on skipping, explain why these phases matter and offer a compressed version."
12. Distinctive: explicit "not everything needs a skill" exit; Do-NOT-use negative triggers pointing at sibling skills in the same registry; hands off improvement to skill-creator.
13. Weaknesses: trigger test is "mentally", not run; no baseline comparison; no find-existing step.

### Card G. metaskills/skill-builder
Source: local clone commit 2025-12-22 aed0345; 112 stars/21 forks.
3. Frontmatter: `name: skill-builder`; `description: Use this skill when creating new Claude Code skills from scratch, editing existing skills to improve their descriptions or structure, or converting Claude Code sub-agents to skills. This includes designing skill workflows, writing SKILL.md files, organizing supporting files with intention-revealing names, and leveraging CLI tools and Node.js scripting.`
4. Size: 273 lines / 1,349 words; reference/ (editing-skills-guide, metadata-requirements, nodejs-and-cli-patterns, skill-best-practices, skill-structure-and-format), templates/skill-template.md, converting-sub-agents-to-skills.md.
5. Outline: Your Role; Essential Documentation References; Core Knowledge; Creating New Skills (1 Gather Requirements, 2 Design the Skill, 3 Leverage CLI and Node.js, 4 Create the Skill, 5 Validate); Editing Skills; Converting Sub-Agents to Skills; Best Practices; Your Approach.
6. Process: ask four things (task, when to invoke, personal or project, similar patterns in docs), pick a gerund name, draft third-person description, write, validate by checklist. Tells the agent to "Use WebFetch to review official documentation URLs" first.
7. Quotes: "Choose a gerund-form name (e.g., `analyzing-csv-data`, not `csv-analyzer`)" / "keep SKILL.md under 500 lines" / "No Python scripts (use Node.js instead)".
12. Distinctive: sub-agent to skill conversion; opinionated Node.js ESM tooling.
13. Weaknesses: persona framing ("You are an expert ..."), says "no allowed-tools field" (stale since Claude Code now supports `allowed-tools`; judgement/mark: contradicts SkillForge's frontmatter reference, which lists 17 fields); fetches docs at run time (network dependence); personal-preference rules (Node-only) baked in.

### Card H. antfu/skills (docs to skills by convention)
Source: local clone commit 2026-12-04 891e327; 6.1k stars/343 forks.
2. Not a skill-creating skill: it is a generation recipe. `AGENTS.md` ("Skills Generator ... Generate Agent Skills from project documentation"), `meta.ts` listing source repos, `instructions/{project}.md` (1-5 lines each of per-project guidance), `sources/` (git-ignored clones), `skills/{name}/SKILL.md` + `references/*.md` + `GENERATION.md`.
6. Process: add repo to meta.ts, `nr start init` clones into `sources/`, agent reads docs and writes skills; `GENERATION.md` records the source git SHA; `nr start sync` and `nr start check` find sources that are behind.
7. Quotes: "Ignore user-facing guides, introductions, get-started, install guides, etc." / "Ignore content that LLM agents already confident about in their training data." / "Make the skill as concise as possible, avoid creating too many references." / "Categorize each references into `core`, `features`, `best-practices`, `advanced`, etc categories, and prefix the reference file name with the category." README: generated skills are "fine-tuned by Anthony", keeping a separate hand-maintained set (antfu, antfu-query adapted from mattpocock grilling, etc.).
12. Distinctive: provenance and staleness tracking via source SHA; explicit "skip what the model already knows" filter for doc conversion.
13. Weaknesses: tied to one maintainer's repos; no validation or eval of generated skills in the repo.

### Also noted, not carded
- yaojingang/yao-meta-skill (2.7k stars; GitHub page only): "Skill IR" compiled to OpenAI, Claude, generic Agent Skills and VS Code targets; Output Eval Lab; release governance; self-reported 91.5/100 "internal engineering review, not independent validation". Local copy only as a 115-line vendored entry in sickn33 with `risk: critical` front-matter tag.
- skill-creator-king (SkillHub, 112k downloads): 24-item question checklist, read-only check mode, hash and rollback records for edits (summary text from SkillHub snapshot; not opened).
- spences10/claude-skills-cli (88 stars): validator checks description length (<200 chars optimal) and token estimates (<6500 budget), plus `doctor`, `add-hook`, `package` (zip for Claude.ai); validated by README only.

### Inferences
- The depth/weight spectrum: Anthropic v1 209 lines -> SkillForge 127 -> metaskills 273 -> skill-architect 385 -> daymade 306 plus 27 references -> Francy 718. Judgement: the two highest-rated-by-self systems (Francy, daymade) are the least adoptable as baselines.

### Gaps
- I did not open every reference file in daymade (28 files) or Francy (28 references); cards rely on SKILL.md plus selected references.


## 3. Find before create

### Takeaway
Only two local specimens build "find existing first" into the creation flow: SkillForge v6 (a scripted local-index triage with use/improve/create/compose outcomes) and daymade's skill-creator (a long manual search-and-ownership procedure plus a prior-art channel table). Nobody I found both finds skills on GitHub and merges several into a new draft in one skill; the nearest pieces are skill-git (merge) and skill-scout / skill-preflight (search), and none has measured evidence that it works well.

### Cited Findings
- SkillForge Phase 0: runs `python3 scripts/discover_skills.py` (refresh index, auto-refresh if over 24h old) then `python3 scripts/triage_skill_request.py "<the user's request>" --json`; result table: strong match -> "Recommend it; do not create a duplicate"; moderate -> "Offer IMPROVE_EXISTING"; weak or none with create intent -> creation pipeline; multi-domain -> "Suggest composing existing skills"; ambiguous -> one clarifying question. Matching uses DOMAIN_VOCABULARY and STRONG/MODERATE/WEAK thresholds (`scripts/triage_skill_request.py`, `scripts/_constants.py`), i.e. keyword evidence; the skill says "Match bands are keyword-evidence heuristics, not calibrated probabilities". The index covers personal, Codex and Claude Code plugin-cache skills (README v6 table). Source: `tripleyak_SkillForge/repo/SKILL.md`, commit 2026-07-29 4fc8bb4. Sign it works: none beyond the repo's own tests (README says 100+ unit tests, regression test that SkillForge validates itself); its own audit of v5 rated "Ecosystem awareness 7" ("Only system that dedups before creating") but found "discovery and matching" components "measurably broken on this machine" (SKILLFORGE_AUDIT.md, 2026-07-29), which v6 claims to have fixed. No external user evidence.
- daymade skill-creator: step 2 of "Resolve the task before acting" is "Find the existing owner before creating or reallocating a capability ... search current project and installed/source skills by capability vocabulary ... verify coverage before claiming none exist." The procedure in `references/authoring-and-reuse.md` (section "The extend-vs-create check — runs BEFORE any specialized branch" and "Prior Art Research (Do Not Skip)"): `find ~ -type f -name SKILL.md` over all roots (source repos, `~/.claude/plugins/marketplaces/`, `plugins/cache/`, `~/.codex/skills`, `~/.agents/skills`, profile dirs, every project's `.claude/skills`), verify per-root counts, then grep by capability vocabulary in all languages; then prior-art channels (live conversation, local documents, installed plugins and MCPs, skills.sh via `WebFetch https://skills.sh/?q=<keyword>`, Anthropic official plugins, MCP servers on GitHub, API docs, npm/PyPI). Decision rules: third-party overlap -> do not re-implement, add a thin increment that references the upstream skill; own overlap -> extend or add a workflow under the existing router, sibling only if distinct invocation, permission or install boundary; project-level overlap in an unrelated project -> harvest its rules and retire it only with the owner's consent. "If a public MCP server or skill is found, clone it and verify — don't trust the README": read source, check auth, tests, last commit. Source: `daymade_claude-code-skills/repo/daymade-skill/skill-creator/` commit 2026-12-06 2d69be7. Sign it works: repo is actively committed (2,318 commits on the page, daily), cites real incident dates ("Real case (2026-07)"); no measured effect.
- Francy's platform: "Discovery before building: ... Is this data already in a database the user has access to? Has a colleague built a skill for this? ... The best skill is sometimes 'you don't need a skill — the data already exists.'" (SKILL.md line 176); `--audit` vets third-party skills; `marketplace_discovery.py` and `team_marketplace.py` for org registries. A prompt-only check, no search script for skills. Commit 2026-09-15 0c6900a.
- Skill_Seekers merges sources (docs, code, PDFs, videos) into one skill with conflict detection (docs vs code APIs via `conflict_detector.py`), but it does not search or merge other skills. Commit 2026-12-06 528e553.
- skill-git (KnowledgeXLab/skill-git, GitHub page 2026-12-06; Claude Code plugin, MIT; 43 stars, 6 commits; changelog v1.0 2026-03-30, v1.1 2026-04-09): `scan` finds "semantically overlapping" skills and rates pairs with 1 to 3 stars; `merge` combines two similar skills into one with interactive conflict resolution, nothing written until confirmed; `search` queries SkillHub and ClawHub by keyword and returns the top 5 by relevance and download count. The README gives no overlap algorithm, no benchmarks; examples are illustrative. [WebFetch page; method not verified in code.] https://github.com/KnowledgeXLab/skill-git
- Web-search-summary only (not opened, treat as leads): ECC `skill-scout` "searches existing local, marketplace, GitHub, and web skill sources before creating a new skill" (tessl.io registry page for affaan-m/ECC skill-scout; my WebFetch of the ECC repo page could not confirm a `skills/skill-scout` directory); flonat/claude-research `skill-preflight` / `creation-guard` on skills.sh: create new if overlap under 20%, extend if 50% or more; dotnet/fsharp `creating-skills` pre-check lists existing skills; Dust changelog "Discover existing skills before you build: automatic similar skills detection" (docs.dust.tt). Sources: [skill scout](https://tessl.io/registry/skills/github/affaan-m/ECC/skill-scout), [skill preflight](https://skills.sh/flonat/claude-research/skill-preflight), [creating skills](https://www.skills.sh/dotnet/fsharp/creating-skills), [Dust](https://docs.dust.tt/changelog/discover-existing-skills-before-you-build-automatic-similar-skills-detection).
- Community finder skills (one row each; installs from LinklyAI snapshot 2026-12-06): vercel-labs find-skills 4,690,941 skills.sh installs (flagship, context); ClawHub `find-skills-skill` 65,294 dl / 1,872 installs / 152 stars ("Search and discover OpenClaw skills from various sources"); `skill-finder-cn` 40,842 dl / 1,340 installs (bilingual, "what skill can X"); `find-skill` 23,524 dl; `openclaw-find-skills` 22,815 dl; `skill-finder` 15,561 dl; SkillHub community `deep-skill-finder` 211,053 dl (description: finds best-matching high-quality skill for a task, also invoked autonomously when the agent is stuck); `find-skills-enhanced` 213,098 dl ("scenario-driven plus keyword dual-mode skill discovery, six-layer combined search, one-click install"); rohitg00/skillkit `find-skills` (145 lines; "Discovers, searches, and installs skills from multiple AI agent skill marketplaces (400K+ skills) using the SkillKit CLI"; repo commit 2026-06-02 d2e5c34); LinklyAI `best-skills` (34 lines; read-only daily Top-100 CSV rankings; "Not for: installing skills"). 
- Nothing found that combines GitHub search and merge of found skills into a new draft inside a single skill: web search summary says "No single result combined both behaviors" (one search only; WebSearch standard).

### Inferences
- Judgement: for the owner's design, SkillForge's five-way outcome (use, improve, create, compose, clarify) is the cleanest reusable decision table, and daymade's "search for SKILL.md files, not a directory named skills; search by vocabulary not name; verify per-root counts" is the most concrete search recipe. Both are keyword matching, so the agent's own judgement still decides "fits perfectly".
- Nothing here shows measured benefit from find-first. The only quantified signal is demand: finder skills out-install creators roughly 10x.

### Gaps
- skill-scout, skill-preflight and Dust claims come only from search summaries. skill-git's mechanism and quality are unverified (no code reading).

## 4. Ideas in independent or extended creators that Anthropic's lacks

### Takeaway
Seven ideas recur: baseline-first gating, find-before-create, input-as-evidence interviews with exit criteria, security checks (on the new skill and on third-party skills), cross-platform export, doc-to-skill generation with provenance, and ecosystem health/versioning. The ones with at least some adoption or self-test evidence are baseline gating, find-before-create and provenance tracking; quality-score rubrics, multi-lens analysis, advisors and 17-platform export look like bloat for a single-owner skill.

### Cited Findings (idea | who | judgement)
| Idea | Where seen | Evidence | Value or bloat (judgement unless noted) |
|---|---|---|---|
| Baseline must fail before writing ("If the baseline does not fail, stop - the skill is unnecessary") | SkillForge v6 (borrowed from superpowers) | repo audit moved away from self-scored panels to this; SkillsBench (see sibling notes `evidence_and_critiques.md`) reports self-generated skills -1.3 pp and curated +16 pp | Valuable; also a built-in "do we need a skill" test |
| Find before create / triage with 5 outcomes | SkillForge, daymade | see section 3 | Valuable; the owner's plan |
| "Not everything needs to be a skill" exit to a prompt or project instruction | skill-architect | text in `Important Boundaries` | Valuable and cheap |
| Interview rules: one question at a time, propose a concrete reading, build at 60% understanding, "Hypothesis, not questionnaire" | Francy, skill-architect ("Ask questions one area at a time ... If the user provides a vague request, propose a specific interpretation") | Anthropic's Capture Intent exists but shorter | Valuable; two independent authors converge |
| Exit criteria per phase (checklist before advancing) | skill-architect, SkillForge verification checklist | text | Valuable, cheap |
| Template library by skill type / category table | skill-architect (3 categories from Anthropic's guide), Francy (templates guide), factory (prompt template) | text only | Mild; categories help choose a pattern, 3 is enough |
| Description doctrine: trigger conditions only, never a workflow summary | SkillForge (borrowed from superpowers); Francy lists trigger phrases | SkillForge README: "workflow summaries make agents skip the body" (author claim, not verified here) | Valuable; conflicts with Anthropic's "what it does and when" wording, so decide explicitly |
| Quality-scoring rubrics and unanimous review panels | SkillForge v5 (removed in v6); softaworks skill-judge (not examined, out of scope); yao-meta self-benchmark 91.5/100 | SkillForge's author audit: "Self-scored 'timelessness >= 7' approval" replaced; yao README itself says its scores are internal, not independent | Bloat as a gate; useful only as lint of falsifiable checks |
| Security: scan generated skill for secrets, injection phrases, hidden unicode, undeclared endpoints; audit third-party skills before install | Francy (`security_scan.py`, `--audit`), daymade (`security_rules`, sanitization review), SkillForge `check_docs_safety.py` | scripts exist; no measured detection rate | Valuable for installers; keep to a short checklist |
| Cross-platform export (17 platforms) / multi-target compile / Skill IR | Francy (`platforms.py`), Skill_Seekers (13+ adaptors), yao-meta (IR compiled to OpenAI, Claude, generic, VS Code), SkillForge `compile_skill.py` (claude/codex/agentskills) | exists in code | Real need for an owner using Claude Code, Codex and Pi, but the open Agent Skills format makes a compiler mostly unnecessary (judgement) |
| Doc/code/PDF to skill conversion with conflict detection | Skill_Seekers | 15.4k stars | Valuable for library docs, not for workflow skills; output is large reference trees |
| Provenance for generated skills (source SHA in GENERATION.md, sync and check commands) | antfu | file convention | Valuable and cheap |
| Skip what the model already knows | antfu ("Ignore content that LLM agents already confident about"), Francy ("Restating what the model already knows ... spends context"), Anthropic's own "Concise is Key" | three sources agree (two independent of Anthropic text) | Valuable |
| Mining past sessions with redaction; distilling preferences from approved artifacts | daymade (`mine_conversation.py`, workflows/conversation-mining, artifact-corpus-distillation), SkillForge `mine_skill_friction.py` (opt-in) | scripts exist; consent gates | Valuable idea for "from conversation history"; the heavy pipeline is bloat for one owner (judgement) |
| Ship `evals/` with each generated skill; regression run on edits | SkillForge, Francy (`run_evals.py`, Caliper), yao-meta | scripts exist; no results published | Valuable if cheap (a trigger list plus 2 scenarios) |
| Ecosystem doctor (trigger collisions, duplicates, stale refs, token budget); proactive advisor via hooks | SkillForge | its own audit: advisor in v5 was "a no-op"; v6 moved to hooks, opt-in | Doctor valuable; advisor bloat |
| Versioning/rollback/supersede stubs | daymade (supersede kit and stubs keeping frontmatter), skill-git (versions and rollbacks), skill-creator-king (hash and rollback records) | exists | Mild; git already provides it |
| Naming conventions beyond the spec (`-skill` suffix; gerund names) | Francy requires `-skill` suffix; metaskills requires gerund names; both unrelated to the spec | text | Preference only; skip |
| Validators with token budgets and description-length limits | spences10 (<6500 token budget; description <200 chars optimal), SkillForge (1,500 words; 64/1024), Francy (500 lines) | numbers differ by author | Useful as lint, but the numbers are author preference (judgement) |

### Inferences
- Judgement: the independent designs agree on "understand before writing, one question at a time, concrete reading to react to"; these agreements are independent because the texts share no marker phrases with Anthropic's.
- Judgement: security audits and cross-platform compilers answer problems of publishers, not of a single owner authoring for three agents on one format.

### Gaps
- No controlled comparison of any specimen's output against Anthropic's creator exists in what I read; only SkillsBench-level evidence (in a sibling note) bears on self-generated versus curated skills.

## 5. Size and complexity versus quality

### Takeaway
Size ranges from 30 lines (wrappers) to 718 lines, and the authored systems add 5 to 424 bundled files; I found no evidence that the heavier ones work better, and the clearest self-report goes the other way (SkillForge cut SKILL.md from 5,049 to 1,158 words and gave "Context economy 3/10", "about 12k tokens per invocation" to v5).

### Cited Findings
| Specimen | SKILL.md lines / words | Bundled files | Own size rule | Notes |
|---|---|---|---|---|
| Anthropic v1 (2025-10-15) | 209 / 1,645 | scripts | - | baseline |
| Anthropic head (2026-12-04) | 485 / 5,138 | eval agents, viewer | - | the same 485-line text is copied verbatim by davila7 |
| metaskills skill-builder | 273 / 1,349 | 8 | 500 lines | |
| skill-architect | 385 / 2,069 | 5 | no number | |
| SkillForge v6 | 127 / 1,193 | 76 | 1,500 words | v5 was 5,049 words |
| daymade skill-creator | 306 / 2,593 | 128 (about 72k words with references) | tiered | |
| Francy agent-skills-platform | 718 / 6,831 | 424 (48 scripts) | "SKILL.md over 500 lines" under Never | breaks own rule |
| Skill_Seekers | wrapper 69-91 lines; tool about 111k Python lines | thousands | - | |
| factory samples | up to 1,109 lines (prompt-factory), 1,006 (slash-command-factory) | - | - | generated outputs |
Sources: `wc -l -w` on local clones (commits listed in section 1/2). SkillForge README (v5 to v6 table) for 5,049 to 1,158 words and the audit scorecard for v5.
- SkillsBench result as recorded in sibling notes: curated skills +16.4 pp, self-generated -1.3 pp, focused 2-3 modules beat comprehensive documentation (abstract-level) — see `/home/user/skills/research_notes/Skills that create skills/evidence_and_critiques.md` (secondary; I did not re-fetch).
- yao-meta-skill README: "ready for beta and external testing"; its 91.5/100 is an internal weighted self-benchmark (GitHub page 2026-12-06).

### Inferences
- Judgement: no heavy specimen shows measured gains; the lightest well-structured ones (SkillForge v6, skill-architect) are the ones the authors themselves, after audit, moved toward. The number of files correlates with maintenance burden and self-reference, not with adoption (none of the heavy ones registers installs on skills.sh).

### Gaps
- No A/B of creators exists in my sources.

## Coverage matrix (Y yes, P partial, N no; F13 and F37 quotes below)
Columns: A Francy platform, B daymade, C SkillForge, D skill-architect, E metaskills, F skill-factory (skills-guide), G Skill_Seekers wrapper, H antfu AGENTS.md. Reading is from SKILL.md and the specific references I opened; cells for deeper references not opened are marked as SKILL.md level.

| Code | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| F01 anatomy | Y | Y | P | Y | Y | Y | N | P |
| F02 hard frontmatter rules | Y | Y | Y | Y | Y | Y | N | N |
| F03 description what+when | Y | Y | P (triggers only) | Y | Y | P | N | N |
| F04 trigger words | Y | Y | Y | Y | Y | P | N | N |
| F05 negative triggers | N | P | Y (near-miss queries) | Y ("Do NOT use for...") | N | N | N | N |
| F06 progressive disclosure | Y | Y | Y | Y | Y | N | N | P |
| F07 conciseness | Y | Y | Y | Y | Y | N | N | Y |
| F08 size limit | Y (500 lines) | P | Y (1,500 words) | P | Y (500 lines) | N | N | N |
| F09 degrees of freedom | P | P | Y (reference file) | N | N | N | N | N |
| F10 resource taxonomy | Y | Y | Y | Y | Y | Y | N | P |
| F11 what not to include | Y | Y | Y | Y (no README) | N | N | N | Y |
| F12 interview/examples | Y | Y | Y (one question) | Y | Y | Y | N | N |
| F13 from conversation/past work | P | Y | N | Y | N | N | N | N |
| F14 plan contents first | Y | Y | Y | Y | P | P | N | N |
| F15 scaffold | Y | Y | Y | N | N | Y | Y | Y (init) |
| F16 style rules | Y | Y | P | P | P | N | N | Y |
| F17 body patterns | Y | P | N | Y | N | N | N | N |
| F18 good/bad pairs | Y | Y | Y (anti-pattern table) | Y | P | N | N | N |
| F19 anti-patterns | Y | Y | Y | Y | N | N | N | N |
| F20 validation | Y | Y | Y | Y | Y (checklist) | Y | N | N |
| F21 packaging/install | Y | Y | Y | Y | P | Y (ZIP) | Y | P |
| F22 functional testing | Y | Y | Y | N | N | N | N | N |
| F23 baseline comparison | Y | Y | Y | N | N | N | N | N |
| F24 trigger eval | Y | Y | Y | P (mental) | P | N | N | N |
| F25 subagents for testing | P | Y | Y | N | N | N | N | N |
| F26 iteration from usage | Y (`--correct`) | Y | Y | N | N | N | N | Y (sync/check) |
| F27 improving existing | Y | Y | Y | N (hands to skill-creator) | Y | N | Y (update/sync) | Y |
| F28 invocation control | P | P | Y | N | N | N | N | N |
| F29 allowed-tools | P | P | Y | N | N (says omit) | P | N | N |
| F30 cross-agent portability | Y (17) | Y (host adaptations) | Y | N | N | N | Y | P |
| F31 security guidance | Y | Y | Y | N | N | N | N | N |
| F32 script quality rules | Y | Y | Y | N | P (Node) | N | N | N |
| F33 gotchas section | Y | P | P | Y (Troubleshooting) | N | N | N | N |
| F34 human approval checkpoints | Y | Y | N | Y | P | Y | N | N |
| F35 versioning | Y | Y | P | P (version metadata) | N | N | N | Y (SHA) |
| F36 multi-model | P | P | Y (no pinned IDs) | N | N | N | N | N |
| F37 find before create | P | Y | Y | N | N | N | N | N |

F13 quotes: B daymade "Current conversation or ordinary skill creation/editing | Read [Capture Intent] ... Extract verified knowledge into references and needed parameterized helpers into scripts"; D skill-architect "If the conversation already contains a workflow (user says 'turn this into a skill'), extract what you can from history FIRST, then fill gaps with questions"; A Francy treats pasted transcripts as input ("a dumped transcript with no goal" routes to Phase 0).
F37 quotes: B "Find the existing owner before creating or reallocating a capability"; C "Strong match (existing skill) | Recommend it; do not create a duplicate"; A "Discovery before building: ... Has a colleague built a skill for this?".
Caveat: matrix cells were filled from the SKILL.md outlines and selective greps, not from line-by-line reading of every reference; treat P/N cells for deep references (daymade, Francy) as lower confidence.

## Convergence notes
- Inherited text: Composio, davila7 and ClawHub/SkillHub `skill-creator` entries are byte-level or near-byte copies of Anthropic v1 or head; daymade keeps Anthropic step names and script names. SkillForge keeps `init_skill.py`/`package_skill.py` and the 64/1024 limits.
- Independent agreement (no shared marker phrases): understand before writing (Francy, skill-architect, SkillForge); one question at a time with a concrete proposal (Francy, skill-architect); skip what the model already knows (antfu, Francy); keep SKILL.md around 500 lines or less (Francy, metaskills, SkillForge in words); validate with a script plus a human-readable checklist (all); third-person descriptions with trigger phrases (SkillForge, metaskills, skill-architect).
- Disagreements: description content (SkillForge "trigger conditions only" vs Anthropic and skill-architect "what and when"); size unit (words vs lines); language for scripts (Node-only in metaskills vs Python in nearly all others); Do-NOT-use clauses (skill-architect yes, Anthropic's none).

## Implications for create-skill
1. Put a Phase 0 triage first with SkillForge's five outcomes (use, improve, create, compose, clarify) and daymade's search recipe: `find ~ -type f -name SKILL.md` across all skill roots, verify root counts, grep by capability vocabulary, then skills.sh and GitHub as secondary channels. Judgement: report overlap as "strong/moderate/weak", never as a percent.
2. Keep the "adopt instead of create" decision with the owner, since both implementations rely on keyword matching.
3. Add a baseline check ("would an agent without the skill already do this right?") as the cheap form of SkillForge's RED gate; stop if not needed. Evidence: SkillsBench pattern (self-written skills not helping) via sibling note, and SkillForge's rewrite.
4. Interview rule set: one question at a time, propose a concrete interpretation, build early on partial understanding, exit-criteria checklist per phase; include skill-architect's "not everything needs to be a skill".
5. From the conversation: extract first, ask only for gaps (skill-architect); do not read earlier sessions without explicit consent (daymade).
6. For "compose" and "merge": no tested implementation exists; design it as agent-driven reading of the top few candidates with the owner confirming (skill-git writes nothing until confirmed). Treat as new design (judgement).
7. Include a short security/sanitisation checklist (secrets, injection phrases in instruction body, undeclared network calls); skip scripts and scoring.
8. Keep create-skill's own SKILL.md short (SkillForge 127 lines; skill-architect 385) and put steps in reference files; do not copy Francy or daymade's scale.
9. Generated skills should carry a small `evals/` (trigger queries, 2 scenarios) only if evaluate-skill will consume it; otherwise defer to that sibling (judgement).
10. For doc-based skills, adopt antfu's provenance idea (record source SHA/URL and date) and its "ignore what the model already knows" filter.

## Not found / unverified
- skills.sh, skillsmp.com and ClawHub pages were not read directly; skillsmp.com data absent. Install counts are from the LinklyAI snapshot (top 1,000 per registry only) and the earlier pass's scan.
- No install or download figures for the eight deep-dive repos' skills; their names are absent from the snapshot's creator-name matches.
- Why lark-skill-maker (964k) and browser-act-skill-forge (85k) rank so high: not investigated.
- ECC skill-scout, flonat skill-preflight/creation-guard and Dust similar-skill detection: search-summary only.
- skill-git's overlap and merge algorithms: README-level only; no tests or user reports found.
- yaojingang/yao-meta-skill read via GitHub page and a vendored copy only; softaworks skill-judge, skillport skill-evaluator not examined (evaluation tools are out of scope).
- Commit dates for the GitHub pages were not available; dates come from shallow local clones (daymade, SkillForge show a single commit, so no history of lineage was visible).
- Not read: skillkit's methodology pack body, Jeffallan/wshobson/muratcankoylan repos (they contain domain skills, not creators, by my filename grep; I did not open them), and the skills.sh names in section 1 marked "not opened".
- An exact "number of distinct skill-creating skills" cannot be derived: registry totals were not accessible; ~45 is my own tally of named specimens.

# Anthropic's `skill-creator` and other first-party skill-authoring artifacts

Research date: 2026-12-06. Local clones are NOT all git repos: `skills_repo` and `versions/` are plain extractions; I made a blobless history clone at `/tmp/claude-0/s/926844472233/scratchpad/anthropic_skill_creator/skills_hist` (anthropics/skills, HEAD c82f95b, 2026-12-04, 66 commits) for the dates and `git log -S` tracing below. `cpo_repo/cpo` is a real clone of anthropics/claude-plugins-official (HEAD 66903919, 2026-12-06). Abbreviations: V1..V5 = `versions/v1_2025-10-15_37292f3` .. `v5_2026-03-06_b0cbd3d`; CPO17 = `versions/cpo_2026-02-17_30975e61`; HEAD = `versions/head_2026-12-04_c82f95b`; INST = the installed copy under /root/.claude/skills/synced/eac8dfbc-.../skill-creator.

## Key finding in one paragraph (read first)

`skill-creator` has been changed in only five commits that touch its content (2025-10-16, 2025-11-17, 2026-02-06, 2026-02-24, 2026-03-06) plus a licence-header fix on 2026-04-20; GitHub `main` on 2026-12-04 is byte-identical in SKILL.md and all scripts to the 2026-03-06 version. So the "December 2026" public text is the March 2026 text. The big break is 2026-02-24 (commit 3d59511, "chore: export latest skills (#465)"): the file went from a 357-line *guidance document about how to design a skill* (concise-is-key, degrees of freedom, six-step process, `init_skill.py`) to a 485-line *evaluation harness driver* (test prompts, with-skill versus baseline subagents, graders, viewer, description optimiser) with the design-guidance sections mostly deleted. Evals, baselines, "pushy" descriptions, "explain the why", "turn this into a skill" capture and the ">=1 existing skill" update path all arrive in that one commit. The copy installed in this container is newer than GitHub main (it moves tests to `evals/<case>/` folders readable by `claude plugin eval`). Correction to the brief: the phrases "Concise is Key", "The context window is a public good" and "Set Appropriate Degrees of Freedom" are NOT in the October 2025 original; they first appear on 2025-11-17.

---

## Q1. What the current `skill-creator` contains (file by file)

### Takeaway
Current public `skill-creator` (anthropics/skills `skills/skill-creator`, last content change 2026-03-06 b0cbd3d) is an eval-driven authoring loop: capture intent, interview, write SKILL.md, run with-skill and baseline subagents in parallel, grade, benchmark, show a browser viewer, rewrite from human feedback, then optimise the description with a train/test loop that shells out to `claude -p`. It has no scaffold script any more, and almost no stand-alone "how to write a good skill" doctrine.

### Cited Findings

**Identity card (current, GitHub main)**
- Name `skill-creator`; path `skills/skill-creator/` in anthropics/skills; licence Apache 2.0 (LICENSE.txt; the copyright line was filled in "Copyright 2026 Anthropic, PBC." only on 2026-04-20, commit b9e19e6) — `versions/head_2026-12-04_c82f95b/LICENSE.txt`, skills_hist `git log`.
- Content last changed 2026-03-06 (b0cbd3d, zack-anthropic, "drop ANTHROPIC_API_KEY requirement from description optimizer (#547)"); repo HEAD is c82f95b (2026-12-04) but that commit only touches claude-api. HEAD diff vs V5 is the licence line only (`diff -r` run by me).
- Also shipped as a plugin: anthropics/claude-plugins-official `plugins/skill-creator/` (added 2026-02-17 30975e61 by Kenshiro Nakagawa; updated 2026-02-24 e05013d2; synced 2026-04-23 2a40fd2e "drop ANTHROPIC_API_KEY requirement (#1523)"). Plugin content equals anthropics/skills HEAD except LICENSE.txt (`diff -rq` run by me). The plugin README is one line: the description text.
- Popularity: not measured here (no stars/installs data available offline); see Not found.
- Blog announcement: "Improving skill-creator: Test, measure, and refine Agent Skills", dated March 3, 2026 — [claude.com blog](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) (local copy `docs/blog_skill_creator.txt`; I read the local text, the URL slug is inferred from the title and not confirmed; treat it as unverified).

**Frontmatter, verbatim (HEAD SKILL.md lines 1-4)**
```
name: skill-creator
description: Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an existing skill, run evals to test a skill, benchmark skill performance with variance analysis, or optimize a skill's description for better triggering accuracy.
```
No other fields (no `license`, no `allowed-tools`; V1-V3 had `license: Complete terms in LICENSE.txt`). Description is 3rd-person-free and imperative ("Create new skills..."), 2 sentences, what + "Use when" list, no negative clause. Length is 319 characters (counted with Python).

**Size and shape**: HEAD SKILL.md 485 lines, 5,138 words (`wc`). Installed copy INST: 507 lines, 5,650 words. Bundled files at HEAD (line counts from `wc -l`):
| Path | Lines | Purpose |
|---|---|---|
| `SKILL.md` | 485 | the workflow |
| `agents/grader.md` | 223 | grades assertions against transcript and outputs, also critiques the evals |
| `agents/comparator.md` | 202 | blind A/B judge with rubric |
| `agents/analyzer.md` | 274 | two jobs: post-hoc "why did the winner win" and "Analyzing Benchmark Results" |
| `references/schemas.md` | 430 | JSON schemas: evals.json, history.json, grading.json, metrics.json, timing.json, benchmark.json, comparison.json, analysis.json |
| `scripts/quick_validate.py` | 102 | frontmatter validator |
| `scripts/package_skill.py` | 136 | zips to `.skill` |
| `scripts/aggregate_benchmark.py` | 401 | mean/stddev/min/max of pass_rate, time, tokens per configuration, plus delta; writes benchmark.json and benchmark.md |
| `scripts/run_eval.py` | 310 | runs trigger queries through `claude -p`, detects whether the Skill tool fired |
| `scripts/improve_description.py` | 247 | asks Claude (`claude -p`) to rewrite the description |
| `scripts/run_loop.py` | 328 | train/test optimisation loop driving the two above |
| `scripts/generate_report.py` | 326 | HTML report of the loop |
| `scripts/utils.py` | 47 | `parse_skill_md` |
| `eval-viewer/generate_review.py` | 471 | stdlib HTTP server (or `--static` file) that embeds outputs and benchmark in one page, saves `feedback.json` |
| `eval-viewer/viewer.html` | 1325 | the review UI with "Outputs" and "Benchmark" tabs |
| `assets/eval_review.html` | 146 | template for the user to edit the trigger-eval query set (placeholders `__EVAL_DATA_PLACEHOLDER__`, `__SKILL_NAME_PLACEHOLDER__`, `__SKILL_DESCRIPTION_PLACEHOLDER__`) |
| `LICENSE.txt` | 201 | Apache 2.0 |
Gone from earlier versions: `scripts/init_skill.py`, `references/workflows.md`, `references/output-patterns.md`.

**Outline of SKILL.md at HEAD (verbatim headings, in order)**: `# Skill Creator` / `## Communicating with the user` / `## Creating a skill` (`### Capture Intent`, `### Interview and Research`, `### Write the SKILL.md`, `### Skill Writing Guide` with `#### Anatomy of a Skill`, `#### Progressive Disclosure`, `#### Principle of Lack of Surprise`, `#### Writing Patterns`; `### Writing Style`, `### Test Cases`) / `## Running and evaluating test cases` (`### Step 1: Spawn all runs (with-skill AND baseline) in the same turn`, `### Step 2: While runs are in progress, draft assertions`, `### Step 3: As runs complete, capture timing data`, `### Step 4: Grade, aggregate, and launch the viewer`, `### What the user sees in the viewer`, `### Step 5: Read the feedback`) / `## Improving the skill` (`### How to think about improvements`, `### The iteration loop`) / `## Advanced: Blind comparison` / `## Description Optimization` (`### Step 1: Generate trigger eval queries`, `### Step 2: Review with user`, `### Step 3: Run the optimization loop`, `### How skill triggering works`, `### Step 4: Apply the result`, `### Package and Present (only if present_files tool is available)`) / `## Claude.ai-specific instructions` / `## Cowork-Specific Instructions` / `## Reference files` — `versions/head_2026-12-04_c82f95b/SKILL.md`.

**Creation process it prescribes (HEAD SKILL.md lines 10-30, 47-163)**
1. Capture Intent. Asks four questions: what should it enable, when should it trigger ("what user phrases/contexts"), expected output format, and whether to set up test cases (suggest a default by skill type, "but let the user decide"). Approval point: "The user may need to fill the gaps, and should confirm before proceeding to the next step."
2. Interview and Research: "Proactively ask questions about edge cases, input/output formats, example files, success criteria, and dependencies. Wait to write test prompts until you've got this part ironed out." Also: "Check available MCPs - if useful for research (searching docs, finding similar skills, looking up best practices), research in parallel via subagents if available, otherwise inline."
3. Write the SKILL.md (name, description, optional compatibility, rest).
4. Test Cases: "come up with 2-3 realistic test prompts"; share with user ("Here are a few test cases I'd like to try. Do these look right, or do you want to add more?"); save to `evals/evals.json` without assertions.
5. Run: spawn with-skill and baseline subagents in the same turn, per test. Draft assertions while runs go. Capture `total_tokens` and `duration_ms` into `timing.json`. Grade (read `agents/grader.md`), aggregate (`python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>`), analyst pass, launch viewer (`eval-viewer/generate_review.py ... --benchmark ...`), tell user to review.
6. Read `feedback.json`, improve, rerun into `iteration-<N+1>/` with `--previous-workspace`, stop when "The user says they're happy", "The feedback is all empty", or "You're not making meaningful progress".
7. Optional: blind comparison; description optimisation; package.
Approval/ask points: intent confirmation; test prompts sign-off; eval-query set sign-off via HTML (`assets/eval_review.html`, exported to `~/Downloads/eval_set.json`); human viewer review each iteration; showing before/after description. It also says the user can bypass it all: "if the user is like 'I don't need to run a bunch of evaluations, just vibe with me', you can do that instead."

**"Turn this conversation into a skill" (F13)**: yes, one paragraph. Verbatim: "Start by understanding the user's intent. The current conversation might already contain a workflow the user wants to capture (e.g., they say "turn this into a skill"). If so, extract answers from the conversation history first — the tools used, the sequence of steps, corrections the user made, input/output formats observed. The user may need to fill the gaps, and should confirm before proceeding to the next step." (HEAD line 49; first appears 2026-02-24.)

**Find before create (F37)**: only weak. The only instruction is in Interview and Research: "Check available MCPs - if useful for research (searching docs, finding similar skills, looking up best practices), research in parallel via subagents". There is no step that searches the installed skills or recommends adopting one; the update path assumes the user already has the skill ("Updating an existing skill ... Preserve the original name").

**Writing guidance retained (what is left of the doctrine, HEAD)**
- Anatomy: tree of `SKILL.md` + `scripts/ references/ assets/` with one-line purposes.
- Progressive disclosure: "Skills use a three-level loading system: 1. Metadata (name + description) - Always in context (~100 words) 2. SKILL.md body - In context whenever skill triggers (<500 lines ideal) 3. Bundled resources - As needed (unlimited, scripts can execute without loading)". "These word counts are approximate and you can feel free to go longer if needed." "Keep SKILL.md under 500 lines; if you're approaching this limit, add an additional layer of hierarchy along with clear pointers". "For large reference files (>300 lines), include a table of contents". Domain organisation example `cloud-deploy/references/{aws,gcp,azure}.md`.
- Description: "This is the primary triggering mechanism - include both what the skill does AND specific contexts for when to use it. All "when to use" info goes here, not in the body." Plus the under-trigger advice: "currently Claude has a tendency to "undertrigger" skills ... please make the skill descriptions a little bit "pushy"" with a before/after example ("Make sure to use this skill whenever the user mentions dashboards, data visualization, internal metrics, or wants to display any kind of company data, even if they don't explicitly ask for a 'dashboard.'").
- "Principle of Lack of Surprise": no malware or exploit code; "A skill's contents should not surprise the user in their intent if described." (F31.)
- Writing Patterns: "Prefer using the imperative form in instructions." Template pattern uses "ALWAYS use this exact template"; examples pattern uses Input/Output pairs.
- Writing Style: "Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs. Use theory of mind and try to make the skill general and not super-narrow to specific examples. Start by writing a draft and then look at it with fresh eyes and improve it."
- Improvement doctrine (4 points): generalise from feedback ("fiddly overfitty changes, or oppressively constrictive MUSTs"); "Keep the prompt lean. Remove things that aren't pulling their weight. ... read the transcripts"; "Explain the why ... If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag"; "Look for repeated work across test cases ... If all 3 test cases resulted in the subagent writing a `create_docx.py` ... that's a strong signal the skill should bundle that script."
- Not stated at HEAD: any hard numeric limits on name or description in prose (only in `quick_validate.py`); no degrees-of-freedom section; no "what not to include" list; no naming convention prose; no allowed-tools guidance; no checklist of anti-patterns; no gotchas section advice (F33 N).

**Scripts (what they do, with defaults) — from reading `versions/head_2026-12-04_c82f95b/scripts/`**
- `quick_validate.py` (102 lines): requires `SKILL.md`; must start with `---`; YAML must parse to a dict; allowed keys are exactly `{name, description, license, allowed-tools, metadata, compatibility}` (anything else is an error); `name` and `description` required and must be strings; name must match `^[a-z0-9-]+$`, may not start/end with `-` or contain `--`, max 64 chars; description may not contain `<` or `>`, max 1024 chars; `compatibility` (if present) must be a string, max 500 chars. Prints a message and exits 0/1. It does not check body length, references, or description quality (the V1 docs claimed it did, see Q2).
- `package_skill.py` (136 lines): runs the validator first; zips to `<skill-name>.skill` (zip format) in cwd or a given output dir; excludes `__pycache__`, `node_modules`, `*.pyc`, `.DS_Store`, and a top-level `evals/` directory (`ROOT_EXCLUDE_DIRS = {"evals"}`).
- `aggregate_benchmark.py` (401 lines): reads `grading.json` from `eval-N/<config>/run-K/` (or single-run layout), computes mean, stddev, min, max of `pass_rate`, `time_seconds`, `tokens` per configuration and a delta of the first two configurations; emits `benchmark.json` and `benchmark.md` (Pass Rate "± stddev", Time, Tokens, with delta column).
- `run_eval.py` (310 lines): for each query, writes a temporary command file `.claude/commands/<clean-name>.md` containing the candidate description (so the candidate appears in the skill list), runs `claude -p <query> --output-format stream-json --verbose --include-partial-messages [--model M]` in the project root with env var `CLAUDECODE` removed (to allow nesting), reads stream events and returns triggered=true as soon as a `Skill` (or `Read`) tool call names the temp skill, deletes the temp file. Defaults: `--num-workers 10`, `--timeout 30` seconds per query, `--runs-per-query 3`, `--trigger-threshold 0.5` (a should-trigger query passes when trigger rate >= 0.5; a should-not-trigger passes when below).
- `improve_description.py` (247 lines): builds a prompt with current description, failed-to-trigger and false-trigger queries (with n/runs), all previous attempts ("do NOT repeat these — try something structurally different"), the full SKILL.md body; asks via `claude -p --output-format text` (prompt on stdin, 300 s timeout) for a new description in `<new_description>` tags. Its prompt says: "your description should not be more than about 100-200 words ... There is a hard limit of 1024 characters"; tips: imperative "Use this skill for", focus on user intent not implementation, "The description competes with other skills for Claude's attention", and "do NOT want ... an ever-expanding list of specific queries" (generalise, avoid overfitting). If the result exceeds 1024 characters it makes one more call asking for a shorter rewrite. Since 2026-03-06 it uses the session's `claude -p` auth, not an `ANTHROPIC_API_KEY` (docstring: "no separate ANTHROPIC_API_KEY needed"); before it used the Anthropic SDK with extended thinking (V4 text says "calls Claude with extended thinking").
- `run_loop.py` (328 lines): inputs `--eval-set` (JSON list of `{"query","should_trigger"}`), `--skill-path`, required `--model`, optional `--description` override, `--num-workers 10`, `--timeout 30`, `--max-iterations 5`, `--runs-per-query 3`, `--trigger-threshold 0.5`, `--holdout 0.4`, `--verbose`, `--report auto|none|path`, `--results-dir`. Split: stratified by `should_trigger`, shuffled with fixed seed 42, test count = `max(1, int(n*holdout))` per class, so 60% train / 40% test (SKILL.md text says exactly that). Each iteration evaluates the current description on train and test, calls `improve_description` using only train failures (history also carries test scores), stops early if train all pass or at `max_iterations`. Output JSON with `best_description`, `best_score`, `best_train_score`, `best_test_score`; best is `max(history, key=test_passed)` when a test set exists, else train. Opens an HTML report via `generate_report.py`.
- `generate_review.py` (471 lines): "Reads the workspace directory, discovers runs (directories with outputs/), embeds all output data into a self-contained HTML page, and serves it via a tiny HTTP server. Feedback auto-saves to feedback.json". Stdlib only. Has `--port`, `--skill-name`, `--benchmark`, `--previous-workspace`, `--previous-feedback`, `--static <path>` for headless. `_kill_port` uses `lsof` to free the port.
- `assets/eval_review.html`: editable table of queries with should-trigger toggle, add/remove, "Export Eval Set".

**Description optimisation procedure as the SKILL.md states it (HEAD lines 333-404)**: "Create 20 eval queries"; 8-10 should-trigger, 8-10 should-not-trigger; queries must be "realistic ... concrete and specific and have a good amount of detail. For instance, file paths, personal context ... column names and values, company names, URLs. A little bit of backstory. Some might be in lowercase or contain abbreviations or typos". Bad: "Format this data"; good: a long casual xlsx request. Negative cases must be near-misses ("Write a fibonacci function" as a negative for a PDF skill "is too easy"). Present set via HTML, run `python -m scripts.run_loop --eval-set ... --skill-path ... --model <model-id-powering-this-session> --max-iterations 5 --verbose` in background, then show before/after and scores. "How skill triggering works": "Claude only consults skills for tasks it can't easily handle on its own — simple, one-step queries like "read this PDF" may not trigger a skill even if the description matches perfectly".

**Agent prompts**
- `grader.md`: "You have two jobs: grade the outputs, and critique the evals themselves. A passing grade on a weak assertion is worse than useless — it creates false confidence." 8 steps: read transcript; examine output files; evaluate each assertion (PASS needs clear evidence "genuine substance, not just surface compliance"; "The burden of proof to pass is on the expectation"); extract and verify implicit claims; read `user_notes.md`; critique evals (only when "a clear gap"; "Keep the bar high"); write `grading.json` with fields `text`, `passed`, `evidence`; read executor `metrics.json` and `timing.json`.
- `comparator.md` ("Blind Comparator"): "Compare two outputs WITHOUT knowing which skill produced them." Generates a rubric with a Content dimension (Correctness, Completeness, Accuracy) and a Structure dimension (Organization, Formatting, Usability) scored 1/3/5, adapted per task; checks assertions if given; picks winner; writes `comparison.json`.
- `analyzer.md`: two modes. (a) "Post-hoc Analyzer": after the blind comparator, "unblinds" results, reads both skills and transcripts, analyses instruction following, winner strengths, loser weaknesses, suggestions with categories and priority levels, writes `analysis.json`. (b) "Analyzing Benchmark Results": per-assertion patterns (always-pass = non-discriminating), cross-eval patterns (high variance), metrics patterns (time/tokens tradeoffs), writes notes into benchmark.json.
- `references/schemas.md` exact field names the viewer depends on; SKILL.md insists: "The grading.json expectations array must use the fields `text`, `passed`, and `evidence` (not `name`/`met`/`details` or other variants) — the viewer depends on these exact field names."

**Voice and style of the skill's own text**: second person, chatty and personal ("Cool? Cool.", "Sorry in advance but I'm gonna go all caps here: GENERATE THE EVAL VIEWER *BEFORE* evaluating inputs yourself", "we are trying to create billions a year in economic value here!", "Good luck!"). Reasons given more often than rules, but still some caps (ALWAYS, "Do NOT use `/skill-test`", "This is the only opportunity to capture this data"). Templates and JSON examples, a few ASCII trees, good/bad example pairs for eval queries. It repeats its core loop at the end "for emphasis" and asks for TodoList items. Environment branches: "Claude.ai-specific instructions" (no subagents: run the test yourself, skip baselines and benchmarking, skip description optimisation because it needs `claude -p`) and "Cowork-Specific Instructions" (use `--static`; the viewer step is often forgotten).

**Distinctive ideas**: baseline comparison as the default test; train/test split for descriptions with selection by held-out score; grader that critiques assertions; blind comparator plus post-hoc analyzer; timing capture from subagent notifications; preserve-original-name rule when updating; environment-aware degradation (Claude.ai, Cowork, Claude Code); a human-facing eval-set editor; telling the agent to read transcripts, not only outputs, and to notice repeated helper scripts across runs.

**Weaknesses (judgement and evidence)**
- Doctrine thinned: no degrees-of-freedom, no "what not to include", no gotchas advice, no naming rules in prose; those were in V2/V3 and deleted in V4.
- Internal tension: "explain the why ... ALWAYS or NEVER ... yellow flag" while the same file uses "ALWAYS use this exact template", "Do NOT use /skill-test", all-caps "GENERATE THE EVAL VIEWER".
- Size: 485 lines is just under its own "<500 lines ideal" limit.
- `quick_validate.py` is the weakest checker (key allow-list, lengths); no body or reference checks. The allow-list excludes keys now used by Claude Code (`disable-model-invocation`, `argument-hint`, etc.) — see Q4 for production skills that would fail it. (Judgement; verified the allow-list in code.)
- Requires `claude` CLI for description optimisation, subagents for baselines; Claude.ai gets a degraded path.

### Inferences
- The tool now doubles as a CI-style harness: its output files (benchmark.json, grading.json) are designed for a viewer, not for the SKILL.md author to read.
- Design for `create-skill`: the part worth copying is the capture/interview/draft loop and the description-writing advice; the harness is separate (`evaluate-skill`).

### Gaps
- Star/install counts not retrieved (no GitHub API access).

---

## Q3. How the installed copy differs from GitHub `main`

### Takeaway
INST (507 lines, 5,650 words) is newer than GitHub main (485 lines, 5,138 words). It keeps the same loop but replaces `evals/evals.json` with one folder per test case in the layout read by `claude plugin eval`, adds a placeholder-grader convention, a "Save skill" hand-off for claude.ai/Cowork, a rule about nested SKILL.md files, and larger robustness code in the viewer and aggregator. It was not in the repo as of 2026-12-04.

### Cited Findings (all from `diff` of HEAD against INST, run by me)
- Files identical: `agents/comparator.md`, `scripts/{package_skill,run_eval,run_loop,improve_description,generate_report,utils}.py`, `assets/eval_review.html`. Files that differ: `SKILL.md`, `agents/analyzer.md` (+2 lines: when adding analyst notes to benchmark.json "add them after any notes the aggregation script already wrote there; don't replace those"), `agents/grader.md` (one word: `output_chars` "(proxy for tokens)" removed), `references/schemas.md` (430 to 514 lines: "evals.json" section replaced by "Test cases (`evals/<case-name>/`)"), `scripts/aggregate_benchmark.py` (about 360 diff lines: `PRIMARY_CONFIGS = {"with_skill","new_skill"}`, `BASELINE_CONFIGS = {"without_skill","old_skill"}`, `NOT_CONFIGS`, helper `find_run_dirs`, tolerance for missing time or tokens), `scripts/quick_validate.py` (new check that a skill contains exactly one SKILL.md), `eval-viewer/generate_review.py` and `viewer.html` (limits `MAX_NESTED_FILES = 100`, `MAX_NESTED_BYTES = 20 MiB`, `MAX_NESTED_BYTES_PER_WORKSPACE = 50 MiB`; `(No prompt found)` hint when `eval_metadata.json` is missing).
- Test format change. HEAD: "Save test cases to `evals/evals.json`" with `{skill_name, evals:[{id, prompt, expected_output, files}]}`. INST: "Save each test case as its own folder under `evals/` in the skill directory" with `prompt.md` (front-matter settings `tags`, `max_turns: 20`, `timeout_seconds: 600`, `allowed_tools`), `case.yaml` (`schema_version: "1.1"`, `name`, `expected_outcome`), `graders/NN-few-words.md` (front-matter `type: llm`, `focus: trace`, `weight: 1`; body is one verifiable statement) and `files/`. It says "The layout is the one `claude plugin eval` reads, so a user who has Claude Code can later run the very same tests from a terminal or in CI." Legacy: "If the skill already has an `evals/evals.json` (the older format), its tests still count ... The file belongs to the user, so never edit, convert or delete it unless they ask". A case with no grader "fails to load", so a placeholder grader `01-expected-output.md` is written and never graded by the agent. Other grader types noted: `regex`, `file_exists`, `tool_used`, `tool_order`, `baseline`.
- Workspace layout: case folders named by a case name instead of `eval-0`; "Keep the same directory names from one iteration to the next, because the viewer matches a run to its previous output and feedback by that path." `eval_metadata.json` no longer has `eval_id`, only `eval_name`, `prompt`, `assertions`.
- Assertions wording rule: "Word each assertion about the result itself ("summary.md states a total revenue of 693.5"), not about where this workflow saves it ... so that it also holds under `claude plugin eval`."
- Package step: HEAD "only if `present_files` tool is available"; INST "only if a file-delivery tool is available" (`present_files`, or `SendUserFile` in Cowork remote), and "The presented `.skill` (or bare `SKILL.md`) file card shows a **Save skill** button when the user's org allows skill creation; clicking it installs the skill into their profile."
- New update rule (INST): "**The copy is not the user's skill.** Save it the way this session's own instructions say (a save tool, a proposal card, or a sent file), and until the user saves, say that the change is not saved."
- New validator rule (INST `quick_validate.py`): "A skill must contain exactly one SKILL.md ... The Skills API and claude.ai reject multiple on upload (only Claude Code's filesystem loads nested skills)." Ignores SKILL.md inside `evals/` at root, `node_modules`, `__pycache__`.
- Todo text: "Create test cases and run `eval-viewer/generate_review.py` so human can review them" replaces "Create evals JSON and ...".
- The installed folder mtime is 2026-12-06 12:03 (sync time), so the sync date is not a content date. The `claude plugin eval` CLI is documented in `docs/plugin-evals.md` (fetched code.claude.com page); see Q4.

### Inferences
- The plugin repo and anthropics/skills lag a hosted/in-product build. The skill is being co-evolved with the Claude Code evals CLI, which now defines the test-case schema (the skill adapts to `claude plugin eval`, not the reverse).

### Gaps
- I cannot see when INST diverged from GitHub; nothing on GitHub main contains the case-folder format (verified by `diff -rq`).

---

## Q2. How it evolved (2025-10-15 to 2026-12-04)

### Takeaway
Two eras. Era 1 (Oct 2025 to Feb 2026): a prose "how to write a good skill" guide with a six-step process and scaffold/package scripts, growing from 209 to 357 lines. Era 2 (Feb 2026 on): a rewrite into an eval-and-iterate harness, with most Era 1 design doctrine deleted. The script-based scaffold (`init_skill.py`) disappeared, as did `references/workflows.md` and `references/output-patterns.md`. Since 2026-03-06 the public text has not changed; the installed build has moved on (Q3).

### Commit timeline (git log of path in skills_hist; dates are author dates from `git log --date=short`)
| Date | Commit | Author (as shown) | What |
|---|---|---|---|
| 2025-10-15 | 37292f3 | "init repo" | V1: first release at `examples/skill-creator/` (SKILL.md 209 lines, `scripts/init_skill.py` 303 lines, LICENSE.txt; `git show --stat`), later moved to `skill-creator/` on 2025-10-16 (f5ce30f; `git show --stat` shows 100% renames, content unchanged). |
| 2025-10-16 | 83291af | Keith Lazuka | "Reorganize the example skills (#1)". |
| 2025-11-17 | 0f77e50 | Keith Lazuka | "Update example skills and rename 'artifacts-builder' (#112)". V2: SKILL.md 209 to 356 lines, `references/workflows.md` (27 lines) and `references/output-patterns.md` (82 lines) added. |
| 2025-12-01 | ef74077 | ant-andi | Folder move to `skills/skill-creator/` (#129); no content change recorded. |
| 2026-02-06 | 1ed29a0 | Keith Lazuka (co-authored "Claude Opus 4.6") | V3, "Update skill-creator and make scripts executable (#350)": adds optional `compatibility` frontmatter field and its validation; "hyphen-case" renamed "kebab-case"; "Update max skill name length from 40 to 64 characters". SKILL.md 356 to 357 lines. |
| 2026-02-17 | 30975e61 (claude-plugins-official) | Kenshiro Nakagawa | CPO17: "Add skill-creator plugin": a different, 762-line "coordinator" build with `executor.md`, eval-mode/benchmark-mode/mode-diagrams references, `init_skill.py` kept, plus `init_json.py`, `validate_json.py`, `prepare_eval.py`, `copy_skill.py`. Already contains "pushy" and "turn this into a skill". Never reached anthropics/skills. |
| 2026-02-24 | 3d59511 (skills) and e05013d2 (plugin) | Kenshiro Nakagawa | V4, "chore: export latest skills (#465)": the rewrite to the 479-line eval-driven skill. Deletes `init_skill.py`, `workflows.md`, `output-patterns.md`; adds agents/, schemas.md, run_eval/run_loop/improve_description/generate_report/utils/aggregate_benchmark, eval-viewer/, assets/eval_review.html. |
| 2026-03-03 | blog | Anthropic | "Improving skill-creator: Test, measure, and refine Agent Skills" (date in `docs/blog_skill_creator.txt`: "DateMarch 3, 2026"). |
| 2026-03-06 | b0cbd3d | zack-anthropic | V5, "drop ANTHROPIC_API_KEY requirement from description optimizer (#547)": SKILL.md 479 to 485 lines. Adds "Updating an existing skill" block (preserve name; copy to a writable location; stage in /tmp) and removes "with extended thinking". `improve_description.py` moves from SDK to `claude -p`. |
| 2026-04-20 | b9e19e6 | Lance Martin | licence header only. |
| 2026-04-23 | 2a40fd2e (plugin) | jschwar2552 | plugin re-sync with V5. |

### Per-theme trace (before/after quotes are verbatim from the versions directory)

**Original (V1, 209 lines) — card**
- Identity: `skill-creator`, anthropics/skills, Apache 2.0 (`license: Complete terms in LICENSE.txt`), first commit 2025-10-15.
- Frontmatter: `description: Guide for creating effective skills. This skill should be used when users want to create a new skill (or update an existing skill) that extends Claude's capabilities with specialized knowledge, workflows, or tool integrations.` Unchanged through V3. Third person.
- Shape: 209 lines, 1,645 words. Files: `scripts/init_skill.py` (228 non-blank lines), `scripts/package_skill.py`, `scripts/quick_validate.py`, `LICENSE.txt`. No references/ or assets/.
- Outline: `# Skill Creator` / `## About Skills` (`### What Skills Provide`, `### Anatomy of a Skill` with `#### SKILL.md (required)`, `#### Bundled Resources (optional)` > Scripts, References, Assets, `### Progressive Disclosure Design Principle`) / `## Skill Creation Process` (`### Step 1: Understanding the Skill with Concrete Examples`, `### Step 2: Planning the Reusable Skill Contents`, `### Step 3: Initializing the Skill`, `### Step 4: Edit the Skill`, `### Step 5: Packaging a Skill`, `### Step 6: Iterate`).
- Process: 6 steps; the only ask-the-user content is Step 1 (concrete-example questions: "What functionality should the image-editor skill support?", "Can you give some examples of how this skill would be used?", "What would a user say that should trigger this skill?"; "avoid asking too many questions in a single message") and Step 4 ("this step may require user input" for brand assets). No approval gates. No "from conversation" path: Step 1 says examples may come "from either direct user examples or generated examples that are validated with user feedback". Update: only "(or update an existing skill)" in the description and "Skip this step only if the skill being developed already exists".
- Signature language: "Skills are modular, self-contained packages"; "Think of them as "onboarding guides""; "Metadata Quality: ... Use the third-person (e.g. "This skill should be used when..." instead of "Use this skill when...")"; progressive disclosure "Metadata (name + description) - Always in context (~100 words) / SKILL.md body - When skill triggers (<5k words) / Bundled resources - As needed by Claude (Unlimited*)"; "Avoid duplication: Information should live in either SKILL.md or references files, not both"; "Writing Style: Write the entire skill using imperative/infinitive form (verb-first instructions), not second person ... "To accomplish X, do Y" rather than "You should do X""; "Focus on including information that would be beneficial and non-obvious to Claude"; "When creating a new skill from scratch, always run the `init_skill.py` script"; iterate: "Use the skill on real tasks; Notice struggles or inefficiencies; Identify how SKILL.md or bundled resources should be updated; Implement changes and test again".
- Scripts: `init_skill.py <skill-name> --path <dir>` writes a SKILL.md template full of `[TODO: ...]`, plus example `scripts/example.py`, `references/api_reference.md`-type files and an asset file; prints "Max 40 characters". `package_skill.py` validates, then writes `<name>.zip` (not `.skill`). `quick_validate.py` in V1 only checks frontmatter presence, hyphen-case name and angle brackets in description (V1 has no length checks: `grep 'len('` finds none).
- Testing: none beyond "test again". Packaging claims (SKILL.md Step 5) that validation checks "Description completeness and quality; File organization and resource references" — overclaims relative to the script.
- Voice: impersonal, imperative, headings and bullet lists, no emphasis words except bold labels; no MUST. Weakness: name-length docs said 40 characters while validator later said 64 (fixed in V3).
- Markers present in V1: "Understanding the Skill with Concrete Examples", "Planning the Reusable Skill Contents", "Progressive Disclosure Design Principle", `init_skill.py`, `package_skill.py`. NOT present: "Concise is Key", "The context window is a public good", "Set Appropriate Degrees of Freedom" (the brief lists these as October markers; `git log -S` shows they first appear in 0f77e50, 2025-11-17).

**"Concise is Key" / context window** (first: V2, 2025-11-17, 0f77e50). Verbatim V2 `### Concise is Key`: "The context window is a public good. Skills share the context window with everything else Claude needs: system prompt, conversation history, other Skills' metadata, and the actual user request. **Default assumption: Claude is already very smart.** Only add context Claude doesn't already have. Challenge each piece of information: "Does Claude really need this explanation?" and "Does this paragraph justify its token cost?" Prefer concise examples over verbose explanations." Same text in V3. Removed as a section in V4 (2026-02-24); only "Keep the prompt lean. Remove things that aren't pulling their weight" and "Today's LLMs are *smart*" survive in "How to think about improvements".
**Degrees of freedom** (V2): "Match the level of specificity to the task's fragility and variability: High freedom (text-based instructions) ... Medium freedom (pseudocode or scripts with parameters) ... Low freedom (specific scripts, few parameters) ... Think of Claude as exploring a path: a narrow bridge with cliffs needs specific guardrails (low freedom), while an open field allows many routes (high freedom)." Deleted in V4 and not replaced.
**What to Not Include** (V2): "Do NOT create extraneous documentation or auxiliary files, including: README.md, INSTALLATION_GUIDE.md, QUICK_REFERENCE.md, CHANGELOG.md ... It should not contain auxilary context about the process that went into creating it" (typo "auxilary" is in the source). Deleted in V4. Ironically CPO ships `plugins/skill-creator/README.md` as a plugin file (outside the skill folder).
**Size limits**: V1 "SKILL.md body - When skill triggers (<5k words)". V2 adds "Keep SKILL.md body to the essentials and under 500 lines to minimize context bloat" (and still "<5k words" in the three-level list). V4/HEAD: "In context whenever skill triggers (<500 lines ideal)" with "These word counts are approximate and you can feel free to go longer if needed." and "For large reference files (>300 lines), include a table of contents". So the word-count unit was replaced by a line unit in the list in V4; 500 lines is stated in V2 through HEAD.
**Progressive Disclosure Patterns** (V2): "Pattern 1: High-level guide with references", "Pattern 2: Domain-specific organization" (bigquery-skill/reference/ layout), then a conditional-details pattern, plus "Avoid deeply nested references" and "Structure longer reference files with table of contents" (verbatim V2 lines 199-200: "**Avoid deeply nested references** - Keep references one level deep from SKILL.md. All reference files should link directly from SKILL.md." and "**Structure longer reference files** - For files longer than 100 lines, include a table of contents at the top so Claude can see the full scope when previewing."). The table-of-contents threshold later changes from 100 lines (V2) to ">300 lines" (HEAD). HEAD keeps only "Key patterns" and "Domain organization".
**`references/workflows.md` and `references/output-patterns.md`** (V2 only, V2-V3): workflows.md (27 lines) "Sequential Workflows" ("Filling a PDF form involves these steps: 1. Analyze the form ...") and "Conditional Workflows"; output-patterns.md (82 lines) "Template Pattern" (strict "ALWAYS use this exact template structure" versus flexible) and "Examples Pattern" (commit-message Input/Output). V2 Step 4 "Learn Proven Design Patterns": "Multi-step processes: See references/workflows.md ... Specific output formats or quality standards: See references/output-patterns.md". Deleted V4; their content survives as two short "Writing Patterns" snippets in HEAD (the "Report structure / ALWAYS use this exact template" and "Commit message format / Input/Output" examples are lifted from them).
**Six-step "Skill Creation Process"**: V1 (long form), V2 adds a summary list: "1. Understand the skill with concrete examples 2. Plan reusable skill contents (scripts, references, assets) 3. Initialize the skill (run init_skill.py) 4. Edit the skill (implement resources and write SKILL.md) 5. Package the skill (run package_skill.py) 6. Iterate based on real usage". Removed in V4. Replaced by "Capture Intent / Interview and Research / Write the SKILL.md / Test Cases / Running and evaluating / Improving / Description Optimization". "Planning the Reusable Skill Contents" is gone; its idea (look for repeated work) became point 4 of "How to think about improvements" ("Look for repeated work across test cases"), now derived from run transcripts instead of planned up front.
**`init_skill.py`**: V1 introduced (mandatory: "always run the `init_skill.py` script"); V2 unchanged; V3 renamed wording hyphen-case to kebab-case, max length 64; CPO17 (2026-02-17) still has an "Initialize" step; deleted from skills repo and plugin in V4 (2026-02-24) and not mentioned in HEAD.
**`package_skill.py`**: V1 produced `<name>.zip`; V2 produced `<name>.skill` (`f"{skill_name}.skill"`, "zip format") — the `.skill` extension arrives 2025-11-17; HEAD adds `ROOT_EXCLUDE_DIRS = {"evals"}` and runs the validator; now invoked only "if `present_files` tool is available".
**`quick_validate.py`**: V1 minimal; V2 `ALLOWED_PROPERTIES = {'name','description','license','allowed-tools','metadata'}`, name max 64, description max 1024; V3 adds `compatibility` (string, max 500); INST adds single-SKILL.md check.
**Frontmatter rules in prose**: V2 "Do not include any other fields in YAML frontmatter." V3 SKILL.md: "plus optional fields like `license`, `metadata`, and `compatibility`. Only `name` and `description` are read by Claude to determine when the skill triggers ... The `compatibility` field is for noting environment requirements (target product, system packages, etc.) but most skills don't need it." HEAD: "**compatibility**: Required tools, dependencies (optional, rarely needed)".
**Description-writing advice**: V1 "Be specific about what the skill does and when to use it. Use the third-person". V2 (Frontmatter step): "Include both what the Skill does and specific triggers/contexts for when to use it. Include all "when to use" information here - Not in the body. The body is only loaded after triggering, so "When to Use This Skill" sections in the body are not helpful to Claude." plus a 6-clause docx example "(1) Creating new documents, (2) Modifying..." — this numbered-list style was the Oct-Nov model. V4: "pushy" paragraph replaces the example; the third-person instruction is gone and the skill's own description changes from third person ("This skill should be used when ...") to imperative ("Use when users want to ...").
**"Pushy" / undertrigger** (first in CPO17 2026-02-17 line 222; in the skills repo 2026-02-24 3d59511): "currently Claude has a tendency to "undertrigger" skills -- to not use them when they'd be useful. To combat this, please make the skill descriptions a little bit "pushy"." This is a datable statement about model behaviour as of Feb 2026. Blog (2026-03-03) reports: "We ran it across our document-creation skills and saw improved triggering on 5 out of 6 public skills."
**Evals, with-skill versus baseline** (first: CPO17 2026-02-17; skills repo V4 2026-02-24). "For each test case, spawn two subagents in the same turn — one with the skill, one without." Baselines: `without_skill` for new skills; `old_skill` snapshot for improvements. Blog rationale: "Running evals sequentially can be slow, and accumulating context can bleed between test runs." Blog says capability-uplift skills "may become less necessary as models improve. Evals tell you when that's happened."
**"Explain the why"** (as numbered improvement principle: V4 2026-02-24). Earlier CPO17 has the Writing Style sentence "Try to explain to the model why things are important in lieu of heavy-handed musty MUSTs" (so the idea predates the numbered list by days; both appear in V4). V4: "Try hard to explain the **why** behind everything you're asking the model to do. Today's LLMs are *smart*. ... If you find yourself writing ALWAYS or NEVER in all caps, or using super rigid structures, that's a yellow flag".
**Capture from conversation**: first in CPO17 (2026-02-17) and V4 (2026-02-24): "The current conversation might already contain a workflow the user wants to capture (e.g., they say "turn this into a skill")". Not in Oct-Nov 2025 versions.
**Trigger evaluation / description optimiser**: V4 (2026-02-24) only; first version used Anthropic SDK with extended thinking; V5 (2026-03-06) switched to `claude -p`.
**Environment sections**: "Claude.ai-specific instructions" and "Cowork-Specific Instructions" arrive in V4; "Updating an existing skill" bullets arrive in V5 (2026-03-06) and are repeated in the Cowork section.
**Measured sizes**: SKILL.md lines by version: V1 209, V2 356, V3 357, CPO17 762, V4 479, V5/HEAD 485, INST 507.

### What the direction of change says (inference, labelled)
- Judgement: Anthropic's own learning is shifting from "teach the author the design rules" to "let the author measure". Rules deleted in V4 (conciseness, freedom, what-not-to-include) were not disproved; they were moved out of the creator (presumably into docs). The official best-practices page covers them (see `spec_and_official_guidance/anthropic_docs`, not re-read here).
- Evidence: the blog frames the change as bringing "the rigor of software development (testing, benchmarking, iterative improvement) to skill authoring" for authors who "are subject matter experts, not engineers".
- Evidence: "pushy" descriptions plus an optimiser that tests triggering at 3 runs per query show triggering reliability was an observed pain (Anthropic says Claude "undertriggers").
- Evidence: `description` limit arrives in code (1024 chars) in V2 and an explicit "100-200 words" target arrives only in the optimiser prompt (V4).
- Evidence: the move from a mandatory scaffold (`init_skill.py`, V1 "always run") to none (V4) suggests templates mattered less than testing; Claude writes the SKILL.md itself.

### Gaps
- GitHub commit messages for 0f77e50 and 3d59511 do not enumerate the SKILL.md changes; the "why" is inferred from the diff and blog.
- The nested-reference rule ("Keep references one level deep") exists in V2/V3 and is absent from HEAD (checked by grep: no 'nested' rule in HEAD SKILL.md).

---

## Q4. Other first-party Anthropic artifacts that author or review skills

### Takeaway
Besides `skill-creator` there are four real first-party authoring or reviewing artifacts: the `skill-development` skill and `skill-reviewer` agent in `plugin-dev` (a frozen-October-2025 fork of the original skill-creator, now in claude-plugins-official), the platform "Skill authoring best practices" page, and Claude Code's built-in tooling (`claude plugin validate`, `claude plugin eval`, `claude plugin init`, `/skill-doctor`, `/doctor prompt-audit`). The cookbooks contain a skills tutorial notebook but no creator skill. They contradict `skill-creator` on person, size unit, naming, emphasis and field limits (table below).

### Cited Findings

**A. `plugin-dev` > `skill-development` skill (card)**
- Identity: `plugins/plugin-dev/skills/skill-development/SKILL.md` in anthropics/claude-plugins-official (clone HEAD 66903919, 2026-12-06; last change to the skill dir 2438937b 2026-02-05 "Use lower-kebab-case for SKILL.md names in hookify and plugin-dev"; plugin first added 2025-11-17 in anthropics/claude-code by commit 387dc35 "feat: Add plugin-dev toolkit for comprehensive plugin development", then removed from claude-code on 2026-10-26 by 10a5141 "Install marketplace plugins from claude-plugins-official"). Licence: plugin LICENSE file present (not read). Local clone `cc_repo/claude-code` is not git history for this path beyond those two commits listed by `git log`.
- Lineage: derived from the original skill-creator. `references/skill-creator-original.md` is a verbatim copy of V1 (209 lines; `diff` against `versions/v1_2025-10-15_37292f3/SKILL.md` shows no differences), and the SKILL.md reuses V1's headings (`## About Skills`, `### Anatomy of a Skill`, `### Progressive Disclosure Design Principle`, `## Skill Creation Process`, `### Step 1: Understanding the Skill with Concrete Examples`, `### Step 2: Planning the Reusable Skill Contents`).
- Frontmatter, verbatim: `name: skill-development`; `description: This skill should be used when the user wants to "create a skill", "add a skill to plugin", "write a new skill", "improve skill description", "organize skill content", or needs guidance on skill structure, progressive disclosure, or skill development best practices for Claude Code plugins.`; `version: 0.1.0`.
- Size: 637 lines, 3,130 words; one bundled reference (the V1 copy). Outline (headings): About Skills; What Skills Provide; Anatomy of a Skill; Progressive Disclosure Design Principle; Skill Creation Process (Step 1 Understanding..., Step 2 Planning..., Step 3 Create Skill Structure, Step 4 Edit the Skill, Step 5 Validate and Test, Step 6 Iterate); Plugin-Specific Considerations (Skill Location in Plugins, Auto-Discovery, No Packaging Needed, Testing in Plugins); Examples from Plugin-Dev; Progressive Disclosure in Practice; Writing Style Requirements (Imperative/Infinitive Form, Third-Person in Description, Objective, Instructional Language); Validation Checklist; Common Mistakes to Avoid (4 mistakes); Quick Reference (Minimal/Standard/Complete skill); Best Practices Summary; Additional Resources; Implementation Workflow.
- Differences from V1: removes `init_skill.py` and `package_skill.py` ("Step 3: Create Skill Structure": `mkdir -p skills/skill-name/{references,examples,scripts}`; "No Packaging Needed"); adds a `examples/` directory to the resource taxonomy (scripts, references, examples, assets); adds explicit validation checklist and a common-mistakes list with bad/good YAML pairs; description convention is trigger phrases in quotes ("This skill should be used when the user asks to "create a hook", "add a PreToolUse hook" ...").
- Signature language (verbatim): "Use third-person format with specific trigger phrases"; "Wrong person, vague" for `Use this skill when working with hooks.`; "Keep SKILL.md lean: Target 1,500-2,000 words for the body"; "Body is focused and lean (1,500-2,000 words ideal, <5k max)"; "Put everything in SKILL.md (>3,000 words without references/)" is a DON'T; "Use second person anywhere" is a DON'T; "Study plugin-dev's skills as templates".
- Testing: "Test with --plugin-dir"; "Ask questions that should trigger the skill"; checklist item "Skill triggers on expected user queries". No baselines or evals.
- Voice: imperative, heavy use of check-mark/cross-mark good/bad pairs, checklists, "DO / DON'T" lists.
- Weakness: stale relative to the creator: tells authors to write third-person trigger-phrase descriptions and keep 1,500-2,000 words, which `skill-creator` HEAD no longer says; does not mention `disable-model-invocation`, `allowed-tools`, `$ARGUMENTS`, `when_to_use`, `paths` (grep not run for each; I did not find them in the headings or the parts I read). Judgement.

**B. `plugin-dev` > `skill-reviewer` agent (card)**
- `plugins/plugin-dev/agents/skill-reviewer.md`, 184 lines, 807 words. Frontmatter: `name: skill-reviewer`; `description:` multi-line "Use this agent when the user has created or modified a skill and needs quality review, asks to "review my skill", "check skill quality", "improve skill description", or wants to ensure skill follows best practices. Trigger proactively after skill creation." with three `<example>` blocks; `model: inherit`; `color: cyan`; `tools: ["Read", "Grep", "Glob"]` (read-only).
- Process (8 steps): locate and read; validate structure (required `name`, `description`; "Optional fields: `version`, `when_to_use` (note: deprecated, use description only)"); evaluate description ("Most Critical"; third person "Uses "This skill should be used when..." not "Load this skill when..."", "Length: Appropriate (not too short <50 chars, not too long >500 chars for description)", "Example Triggers"); assess content ("SKILL.md body should be 1,000-3,000 words"); progressive disclosure; supporting files; issues by severity critical/major/minor; recommendations with before/after.
- Output format: fixed markdown report "## Skill Review: [skill-name]" with Summary, Description Analysis, Content Quality, Progressive Disclosure, Specific Issues (Critical/Major/Minor), Positive Aspects, Overall Rating (Pass / Needs Improvement / Needs Major Revision), Priority Recommendations. Edge cases: ">5,000 words: Strongly recommend splitting".
- Contradictions: the agent calls `when_to_use` "deprecated" whereas current Claude Code docs list `when_to_use` as a supported frontmatter field (docs/skills.md "Frontmatter reference": "`when_to_use` | No | Additional context for when Claude should invoke the skill"); the agent's 500-character description ceiling versus skill-creator's 1024-character validator and the docs' 1,536-character combined cap for `description` + `when_to_use`.
- Also in plugin-dev: `agents/agent-creator.md`, `agents/plugin-validator.md`, and a `/plugin-dev:create-plugin` guided command ("8-Phase Process: Discovery, Component Planning, Detailed Design, Structure Creation, Component Implementation ..." per README). Docs line: "install Anthropic's `plugin-dev` plugin from the `claude-plugins-official` marketplace, which adds skills and agents for writing components such as skills, hooks, and MCP servers and for validating the finished plugin" — [plugins_create.md](https://code.claude.com/docs/en/plugins/create.md) (local `docs/plugins_create.md` line 129).

**C. `skill-creator` plugin (claude-plugins-official/plugins/skill-creator)**: same files as anthropics/skills (Q1); versions 2026-02-17 (different 762-line coordinator build), 2026-02-24, 2026-04-23. Docs name it as the in-Claude-Code way to evaluate: "The `skill-creator` plugin automates the comparison loop inside Claude Code ... stores prompts, input files, and expected behavior in `evals/evals.json` inside the skill directory ... The two formats aren't interchangeable." — [code.claude.com/docs/en/skills.md](https://code.claude.com/docs/en/skills.md) (local `docs/skills.md` lines 1008-1033). That sentence is now out of date relative to the installed copy (Q3), which writes the `claude plugin eval` format. Conflict noted.

**D. Skill authoring best practices page (platform docs)**, local copy `docs/bp.md` (front matter: `url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices`; fetched page, no page date in the copy). Not a skill, but it is first-party and the main authoring doctrine. Headings: Core principles (Concise is key, Set appropriate degrees of freedom, Test with all models you plan to use), Skill structure (Naming conventions, Writing effective descriptions, Progressive disclosure patterns, Avoid deeply nested references, Structure longer reference files with a table of contents), Workflows and feedback loops, Content guidelines (Avoid time-sensitive information, Use consistent terminology), Common patterns (Template, Examples, Conditional workflow), Evaluation and iteration ("Evaluation-driven development", "Develop Skills iteratively with Claude" using "Claude A" to author and "Claude B" to use). Key rules: name max 64 chars and reserved words `anthropic`, `claude`; "Consider using gerund form (verb + -ing)" for names; "Always write in third person. The description is injected into the system prompt, and inconsistent point-of-view can cause discovery problems."; "Keep the `SKILL.md` body under 500 lines for optimal performance."; "What works perfectly for Opus might need more detail for Haiku" (model-specific testing, F36); Claude A / Claude B method is the doc's version of "turn a worked conversation into a skill": "Complete a task without a Skill ... Notice what information you repeatedly provide ... Ask Claude A to create a Skill: "Create a Skill that captures this BigQuery analysis pattern we just used."" Also: "Claude A might recommend ... using stronger language such as "MUST filter" instead of "always filter"" (opposite emphasis advice to skill-creator's "yellow flag").

**E. Claude Code built-ins that review or test skills** (docs fetched into `docs/`, no dates in copies; version gates are quoted from the pages)
- `claude plugin validate <path> [--strict] [--json]`: validates plugin and marketplace manifests and "the skills, agents, and commands in a directory"; `--strict` treats "unrecognized fields and missing metadata" as errors; used also to "find `SKILL.md` files whose frontmatter doesn't parse" (needs v2.1.233+). — `docs/plugins_cli-reference.md` lines 617-660 and `docs/skills.md` troubleshooting.
- `claude plugin eval`: runs each case in an isolated session with and without the plugin ("no-plugin baseline"), graders `llm`, `regex`, `file_exists`, `tool_used`, `tool_order`, `baseline`; `claude plugin eval init` proposes cases; exits non-zero below a threshold for CI; "Every eval run and every judge grader is a real model call on your account". A `tool_used: Skill` grader measures whether Claude selects the skill; "The most common first finding is a `Δ` near zero with the case's `tool_used: Skill` grader failing, which means Claude isn't choosing your skill on natural phrasing" — `docs/plugin-evals.md`. Troubleshooting mentions "plugin eval is currently in early access".
- `claude plugin init <name> [--with skills hooks ...]` scaffolds under `~/.claude/skills/` (a plugin-shaped skill) — `docs/plugins_cli-reference.md` lines 40-70. This replaces `init_skill.py` as the first-party scaffold.
- `/skill-doctor` (v2.1.252+): reports "what each of your skills costs and how often it gets used" and flags never-invoked skills; it is a usage and context-cost audit, not a quality reviewer ("Run `/skill-doctor` to see what each of your skills costs and how often it gets used, so you can decide which ones to turn off") — `docs/skills.md` lines 989-996. Not a skill-authoring tool; real, verified.
- `/doctor prompt-audit` (v2.1.283+): "checks your `CLAUDE.md` files, skills, and other configuration for outdated or conflicting instructions" — `docs/skills.md` lines 40-53.
- Bundled `/claude-api` has subcommands `build-eval`, `hillclimb`, `prompt-audit` (docs/commands.md line 67) — about API prompts, not skills; not profiled.
- Docs on authoring quality: a skill listing budget (1% of context window; descriptions dropped for least-used skills) and `description`+`when_to_use` cap of 1,536 characters — `docs/skills.md` "Skill descriptions are cut short" and frontmatter table.

**F. claude-cookbooks (anthropics/claude-cookbooks, clone HEAD 8ad5de6, 2026-11-20; the path `skills/` exists in git but is not checked out in the working tree, I read it with `git show HEAD:`)**: `skills/notebooks/03_skills_custom_development.ipynb` "Building Custom Skills for Claude": teaches API-upload workflow; Best-practice cell: "Single Responsibility", "SKILL.md ... Under 5,000 tokens", table row "Minimal Frontmatter | Faster skill discovery | name: 64 chars, description: 1024 chars"; directory `resources/` for templates, "All .md files are loaded" claim; security bullets (no hard-coded credentials). Not a creator skill. Separately `.claude/skills/cookbook-audit/` (SKILL.md, style_guide.md, validate_notebook.py) is a review skill for notebooks, not for skills (profiled by name only, content not read). Creation date of the notebook not recoverable from this clone.
- Contradiction: "Under 5,000 tokens" and "5k words" (V1) versus "500 lines" (everything since Nov 2025); `resources/` versus `assets/`.

**G. anthropics/skills `template/SKILL.md`** (last change 69c0b1a, 2025-12-20; read via `git show`): the whole file is `name: template-skill`, `description: Replace with description of the skill and when Claude should use it.`, then `# Insert instructions below`. `spec/agent-skills-spec.md`: "The spec is now located at <https://agentskills.io/specification>". Neither is a creator.

**H. Other first-party skills touching skill authoring (checked, not creators)**: `doc-coauthoring`, `mcp-builder` in anthropics/skills are authoring workflows for other things. Not profiled further. `claude-plugins-official` `plugins/mcp-server-dev/*` are builder skills for MCP, not skills. `example-plugin/skills/example-skill` and `example-command` are samples (not read).

### Contradictions with `skill-creator` (current)
| Topic | skill-creator HEAD | other first-party text |
|---|---|---|
| Person in description | own description is imperative ("Use when users want..."); optimiser prompt says "phrased in the imperative -- "Use this skill for"" | best-practices page: "Always write in third person"; plugin-dev: third person mandatory ("Use this skill when ..." is the wrong form); V1/V2 skill-creator also third person |
| Size limit unit | "<500 lines ideal" | plugin-dev: 1,500-2,000 words; skill-reviewer: 1,000-3,000 words; cookbook: under 5,000 tokens; V1: <5k words |
| Description length | validator 1024 chars; optimiser "100-200 words" | skill-reviewer 50-500 chars; docs: description + when_to_use capped at 1,536 chars in Claude Code listing |
| Allowed frontmatter | validator allow-list of 6 keys; extra keys error | docs list many more (`disable-model-invocation`, `when_to_use`, `argument-hint`, `context`, `hooks`, ...) and say unknown fields are ignored; skill-reviewer calls `when_to_use` deprecated |
| Emphasis | "explain the why", ALWAYS/NEVER caps are "a yellow flag" | best-practices page suggests Claude may recommend "stronger language such as "MUST filter""; plugin-dev lists DO/DON'T |
| Naming | prose silent; validator kebab-case, 64 chars | best-practices: gerund form recommended, reserved words `anthropic`, `claude` forbidden |
| Scaffolding | none (init_skill.py deleted) | plugin-dev still tells authors to `mkdir`; CLI `claude plugin init` scaffolds |
| Test storage | `evals/evals.json` (HEAD) / `evals/<case>/` (INST) | docs: "The two formats aren't interchangeable" (written when plugin used evals.json) |
| Find-before-create | one MCP-research hint | none of the others covers it either |
| Packaging | zip `.skill`, upload-oriented | plugin-dev: "No Packaging Needed" |

### Inferences
- The first-party ecosystem has three eras of guidance: V1-era (plugin-dev, third person, words), best-practices page (500 lines, gerunds), and V4-era (evals first). They have not been reconciled; the creator lags the docs on field names and the docs lag the creator on test formats.
- Judgement: `skill-reviewer`'s numeric heuristics (50-500 char description, 1,000-3,000 words) are Anthropic-authored but not tied to a measurement; treat as folklore.

### Gaps
- I did not read the `agent-creator.md`, `plugin-validator.md` or `create-plugin` command bodies in full.
- No first-party "skill reviewer" exists in anthropics/skills itself; `/skill-doctor` is the only built-in command with "skill" and "doctor" in the name and it measures cost, not quality.
- Claimed `code-review`/`simplify` built-in skills are generic code reviewers, not skill reviewers.

---

## Q5. Do Anthropic's production skills follow what `skill-creator` teaches?

### Takeaway
Mostly on structure (every skill is under 500 lines except `claude-api` at 640; most use `scripts/` or reference files) and on "pushy" descriptions for the heavily used Office skills (updated Nov 2026, with trigger lists and "Do NOT use for"). They depart from the rules in four places: description limit (claude-api is 1,068 characters, over the 1,024 that `quick_validate.py` enforces), person (first, second and third person all occur; none of the newest skills uses "This skill should be used when"), emphasis (caps words survive in older skills, and `claude-api`'s description shouts "TRIGGER", "BEFORE", "SKIP only"), and bundle naming (`reference/`, root-level `FORMS.md`, language folders, `core/`, `templates/`, `examples/`). Short pointer-style descriptions and 6-line SKILL.md files also exist.

### Method
My own measuring script `tools/measure.py` (run with `python3 -I`, reads files only, nothing from the repositories executed) over (a) anthropics/skills checked out from skills_hist at HEAD c82f95b (2026-12-04), 19 skills; (b) the 14 skills in the installed synced directory. Description length = characters of the stripped YAML `description`. Emphasis = case-sensitive standalone words MUST/NEVER/ALWAYS/CRITICAL/IMPORTANT/DO NOT/REQUIRED/MANDATORY/WARNING in the body. "Last change" = `git log -1` date for that skill folder in skills_hist. I re-implemented the validator's checks in my own script (did not run the repository's `quick_validate.py`).

### Cited Findings: table (anthropics/skills at c82f95b, 15 of 19)
| Skill | Last change | Desc chars | Description pattern | SKILL.md lines / words | Bundle | Emphasis words in body |
|---|---|---|---|---|---|---|
| docx | 2026-11-16 e4bb5d9 | 835 | "Use this skill whenever the user wants to..." + "Triggers include:" quoted phrases + "Do NOT use for PDFs, spreadsheets, Google Docs, or general coding tasks" | 92 / 1,062 | `scripts/` (61 files total, includes OOXML schemas) | none |
| xlsx | 2026-11-16 e4bb5d9 | 948 | "Use this skill any time a spreadsheet file is the primary input or output..." trigger list + negative clause | 104 / 1,497 | `scripts/` (53 files) | none |
| pptx | 2026-11-16 e4bb5d9 | 732 | "Use this skill any time a .pptx or .potx file is involved in any way..." + quoted triggers | 271 / 4,327 | `scripts/` (58 files) | NEVER x2 |
| pdf | 2026-11-14 1780c5e | 437 | "Use this skill whenever the user wants to do anything with PDF files. This includes..." | 314 / 1,006 | `scripts/`, plus `FORMS.md` and `REFERENCE.md` at the skill root (no `references/` dir) | IMPORTANT x1 |
| claude-api | 2026-12-04 c82f95b | 1,068 (over 1,024) | "Reference for the Claude API / Anthropic SDK — ..." then "TRIGGER — read BEFORE opening the target file; don't skip because it "looks like a one-liner" — whenever: ..." and "SKIP only when another provider is being worked on (overrides all triggers)" | 640 / 16,215 | 9 language folders + `shared/` (117 files) | ALWAYS x1 |
| mcp-builder | 2026-10-28 ca45fc4 | 277 | "Guide for creating high-quality MCP ... servers ... Use when building ..." (what + when) | 252 / 1,384 | `reference/` (singular), `scripts/` | none |
| doc-coauthoring | 2025-12-04 0075614 | 428 | "Guide users through a structured workflow ... Use when user wants to write documentation" + "Triggers include..." | 375 / 2,466 | none (single file) | none; no `license` key |
| frontend-design | 2026-09-03 41bbe19 | 204 | what only: "Guidance for distinctive, intentional visual design ... Helps with ..." no "when" | 71 / 1,516 | none | none |
| webapp-testing | 2026-04-20 b9e19e6 | 204 | what only ("Toolkit for interacting with and testing local web applications using Playwright") | 96 / 501 | `scripts/`, `examples/` | CRITICAL x1, DO NOT x1 |
| canvas-design | 2026-04-20 b9e19e6 | 289 | "Create beautiful visual art ... You should use this skill when ..." second person | 130 / 1,749 | 83 files (fonts) | CRITICAL x5, IMPORTANT x4, MUST x1 |
| algorithmic-art | 2026-04-20 b9e19e6 | 324 | "Creating algorithmic art using p5.js ... Use this when users request ..." | 405 / 2,761 | `templates/` | CRITICAL x8, REQUIRED x2, ALWAYS x2, MUST x1, IMPORTANT x1 |
| brand-guidelines | 2026-04-20 b9e19e6 | 236 | "Applies Anthropic's official brand colors ... Use it when brand colors or style guidelines, visual formatting, or company design standards apply." (what + vague when) | 73 / 329 | none | none |
| internal-comms | 2026-04-20 b9e19e6 | 329 | "A set of resources to help me write all kinds of internal communications... Claude should use this skill whenever asked to write some sort of internal communications (status reports, ...)" first person plus third person | 32 / 211 | `examples/` | none |
| academy-guide | 2026-08-18 0a64e39 | 993 | "Stop and check this skill before finishing any reply to a question about how to use Claude or a Claude product — ..." "Trigger on:" quoted phrases + "not when they are mid-task" (an inline negative) + "Only recommend on a strong match; never invent Academy content." | 147 / 1,209 | none | none |
| skill-creator | 2026-03-06 b0cbd3d | 319 | what + "Use when users want to..." (no negatives, no quoted triggers) | 485 / 5,205 | agents/, assets/, eval-viewer/, references/, scripts/ | ALWAYS x2, NEVER x1 |
(Other skills at HEAD: discernment-nudge 983 chars second-person "After you give a substantive answer or draft..." 209 lines; slack-gif-creator 227 chars 254 lines `core/`; theme-factory 262 chars 59 lines; web-artifacts-builder 288 chars 74 lines.) Source of every figure: my script output over `skills_hist/skills/*/SKILL.md`; dates from `git log` in skills_hist.

### Installed synced copies (14 skills, same script)
| Skill | Desc chars | Lines | Notes |
|---|---|---|---|
| docx | 934 | 98 | Differs from GitHub (835 chars, 92 lines): mentions "Word templates (.dotx)", adds a clause about preferring a dedicated skill when the user names no format |
| pptx | 960 | 272 | GitHub 732 chars |
| xlsx | 948 | 106 | trigger list plus "Do NOT trigger when ..." negative clause |
| pdf | 437 | 314 | identical measures to GitHub |
| computer-use | 934 | 82 | "Read this skill before the first step of any request to ..."; negative clause "It is not for websites" |
| built-in-browser | 817 | 48 | "Read this skill before ..." plus "It is not for Claude in Chrome" |
| chrome-browser | 751 | 64 | same pattern |
| google-workspace | 954 | 101 | trigger list, negative clause ("Do NOT use for read-only questions") |
| artifact-emulator | 733 | 299 | long what/when/"Never a step before saving" negative clauses |
| deep-research | 570 | 146 | "Use this skill when the user's prompt requires (1) ... and (2) ..." numbered conditions; subagent skill |
| morning | 339 | 152 | "Use only when the user explicitly asks" (restriction) |
| import-memory | 139 | 89 | what only, short |
| docs | 1,004 | 6 | six-line SKILL.md that is a pointer to a connector `guide` tool; description carries all the routing |
| skill-creator | 319 | 507 | Q3 |
All 14 installed descriptions are under 1,024 characters; 5 of 14 are above 900. Most use the pattern "Use this skill whenever/any time ..." (imperative to the model), a trigger list, and a "Do NOT use for ..." clause; several carry extra frontmatter keys `license` and `compatibility` (verified allowed by the current validator).

### What the measurements say about practice versus preached rules
- Description with what + when + triggers: the document skills match "pushy"; their descriptions grew over time (docx 835 chars in repo; installed copy 934). Verified rule "All 'when to use' info goes here": yes (Office skills, academy-guide). Departure: several older skills (frontend-design 204 chars, webapp-testing, brand-guidelines) have what-only descriptions. Source: table above.
- Third-person rule (best-practices page, plugin-dev, V1 creator): not followed by the newest skills; "Use this skill whenever..." (imperative to Claude) dominates (docx, xlsx, pptx, pdf), plus first person in internal-comms ("help me write") and second person in canvas-design ("You should use this skill when") and discernment-nudge ("After you give ..."). Anthropic's current creator itself no longer teaches third person.
- 1,024 limit: `claude-api` (c82f95b, 2026-12-04) is 1,068 characters, so `skill-creator`'s own `quick_validate.py` and `package_skill.py` would reject it (judgement from the code I read; I did not run it). Docs say Claude Code caps `description` + `when_to_use` at 1,536, so it works in Claude Code; the API/claude.ai 1,024 limit is the spec (code comment: "max 1024 characters per spec").
- Emphasis: Office, mcp-builder, frontend-design and doc-coauthoring have zero emphasis words (consistent with "explain the why"); older creative skills (algorithmic-art: 8 CRITICAL; canvas-design: 5 CRITICAL, 4 IMPORTANT) use them heavily; `claude-api` uses capital-letter instruction vocabulary in the description itself. The "yellow flag" rule is followed by the Office skills and not by the pre-2026 art skills.
- Size: all within 500 lines except `claude-api` (640 lines, 16,215 words; relies on 117 bundled files). `skill-creator` itself (485) is at its own limit. `pdf` (314 lines) and `pptx` (271) are in the middle.
- Bundles: only the Office skills use the `scripts/` pattern at scale; `references/` directory by that exact name is used by only one skill in the repo (skill-creator itself), not by any other production skill in the table (mcp-builder `reference/`, pdf `REFERENCE.md`/`FORMS.md` at root, claude-api language folders). `assets/` is used rarely (`templates/` in algorithmic-art; fonts in canvas-design). So the V1 taxonomy `scripts/ references/ assets/` is a convention, not what production skills follow. Judgement.
- Negative triggers ("Do NOT use for ..."): present in docx, xlsx, google-workspace, claude-api (SKIP), computer-use, built-in-browser, chrome-browser, academy-guide (inline); absent from skill-creator's own description and from the creator's guidance entirely (the optimiser's near-miss "should-not-trigger" queries are the only related advice). This is the most notable gap between practice and the creator's text.
- No README/CHANGELOG-type files in skill folders (checked `find -maxdepth 2 -iname README* -o -iname CHANGELOG*`, empty): consistent with the V2 "What to Not Include" list. LICENSE.txt is present in most skills (not on that list).
- Evals: no production skill folder in anthropics/skills contains a skill-test `evals/` directory (`find skills -type d -name evals` returns only `claude-api/shared/evals`, which is API-evaluation reference material, not tests of the skill). The blog says "Our PDF skill ... Evals isolated the failure", so Anthropic ran evals but did not publish them. Directory names used below the skill root (counted from `find -maxdepth 2`): `scripts` 8 skills, `examples` 2, `references` 1 (skill-creator only), `reference` 1 (mcp-builder), `templates`, `themes`, `core`, language folders.

### Inferences
- Production practice leads the creator on negative triggers and on description length (900+ chars) because Claude "undertriggers" (the creator itself says so); the creator's guidance has not absorbed that.
- Judgement: for `create-skill`, Anthropic's own Nov 2026 Office skill descriptions (what + "Use this skill whenever ..." + trigger list + "Do NOT use for") are a better template than the creator's own description.

### Gaps
- I did not measure body "explain the why" density; emphasis words are a proxy.

---

## Q6. Candidate shared vocabulary (exact wording and first appearance)

### Takeaway
Seven phrases from the original or Nov 2025 text are widely reusable (and appear in many derived creators), and a second set from Feb-Mar 2026 defines eval vocabulary. First-appearance dates come from `git log -S` in skills_hist (path: skill-creator and its earlier locations) and, for the plugin-only ones, from the CPO17 extract.

### Cited Findings
| Phrase or concept (exact wording) | First seen | Note |
|---|---|---|
| "onboarding guides" ("Think of them as "onboarding guides" for specific domains or tasks—they transform Claude from a general-purpose agent into a specialized agent equipped with procedural knowledge that no model can fully possess.") | V1, 2025-10-15 | framing of what a skill is; still in plugin-dev, gone from HEAD |
| "Progressive Disclosure Design Principle" and the three levels "Metadata (name + description) - Always in context (~100 words)", "SKILL.md body", "Bundled resources" ("three-level loading system") | V1, 2025-10-15 (body unit "<5k words"; "<500 lines" in V2) | core vocabulary |
| "Understanding the Skill with Concrete Examples" / "Planning the Reusable Skill Contents" | V1, 2025-10-15 | step names copied by many creators |
| "Focus on including information that would be beneficial and non-obvious to Claude" | V1, 2025-10-15 | the "non-obvious" test |
| "Bundled Resources": `scripts/`, `references/`, `assets/` with purposes "Executable code", "Documentation intended to be loaded into context as needed", "Files used in output (templates, icons, fonts)" | V1, 2025-10-15 | taxonomy, still in HEAD |
| "The context window is a public good." | V2, 2025-11-17 (not V1) | |
| "Default assumption: Claude is already very smart." / "Does Claude really need this explanation?" / "Does this paragraph justify its token cost?" | V2, 2025-11-17 | "Concise is Key" heading also V2 |
| "Set Appropriate Degrees of Freedom" with High / Medium / Low freedom and the "narrow bridge with cliffs" versus "open field" image | V2, 2025-11-17 | |
| "What to Not Include in a Skill" (no README.md, INSTALLATION_GUIDE.md, QUICK_REFERENCE.md, CHANGELOG.md) | V2, 2025-11-17 | |
| "Avoid deeply nested references - Keep references one level deep" | V2, 2025-11-17 | also on best-practices page |
| `.skill` as package extension (zip) | V2, 2025-11-17 (V1 wrote `.zip`) | |
| "Include all "when to use" information here - Not in the body. The body is only loaded after triggering" | V2, 2025-11-17 | still in HEAD as "All "when to use" info goes here, not in the body." |
| "undertrigger" and making descriptions "a little bit "pushy"" | CPO17 2026-02-17; skills repo V4 2026-02-24 | |
| "Capture Intent" and "turn this into a skill" (extract from conversation history: "the tools used, the sequence of steps, corrections the user made, input/output formats observed") | CPO17 2026-02-17; V4 2026-02-24 | |
| "Explain the why" ("Try hard to explain the **why** behind everything you're asking the model to do"); "heavy-handed musty MUSTs"; "yellow flag"; "theory of mind" | "musty MUSTs" and theory of mind in CPO17 2026-02-17; "yellow flag" and numbered "Explain the why" in V4 2026-02-24 | |
| "Generalize from the feedback"; "fiddly overfitty changes, or oppressively constrictive MUSTs" | V4, 2026-02-24 | |
| "Keep the prompt lean. Remove things that aren't pulling their weight." | V4, 2026-02-24 | |
| "Principle of Lack of Surprise" | V4, 2026-02-24 | |
| with-skill versus baseline (`without_skill`, `old_skill`); "Spawn all runs (with-skill AND baseline) in the same turn" | V4, 2026-02-24 | |
| "non-discriminating" assertions; "A passing grade on a weak assertion is worse than useless — it creates false confidence." | V4, 2026-02-24 | grader and analyzer |
| "near-misses" for should-not-trigger queries; "60% train and 40% held-out test"; `best_description` "selected by test score rather than train score to avoid overfitting" | V4, 2026-02-24 | |
| "Capability uplift skills" versus "Encoded preference skills" | blog 2026-03-03 | taxonomy for deciding when evals matter; not in SKILL.md |
| "Preserve the original name" when updating | V5, 2026-03-06 | |
| "Packaging a .skill" "Save skill" button; "The copy is not the user's skill." | INST (installed copy, undated; not on GitHub main) | |

### Inferences
- The ten most reusable items for a new creator: three-level loading, the resource taxonomy, "non-obvious to Claude", "public good" conciseness, degrees of freedom, "all when-to-use in the description", "undertrigger/pushy", "capture from conversation", "explain the why", "near-miss negatives". Judgement.

---

## Coverage matrix (Y yes, P partial, N no)
Rows: ORIG = skill-creator V1 (2025-10-15); CURR = skill-creator GitHub main (V5, 2026-03-06; HEAD 2026-12-04); PD = plugin-dev `skill-development` skill (2026-02-05); SR = plugin-dev `skill-reviewer` agent (a reviewer, not a creator; included for completeness). INST (installed copy) differs from CURR only on F20 (single-SKILL.md check) and F21.
| Code | ORIG | CURR | PD | SR |
|---|---|---|---|---|
| F01 anatomy | Y | Y | Y | N |
| F02 hard frontmatter rules | P | P | P | P |
| F03 description what + when | Y | Y | Y | Y |
| F04 trigger words / under-triggering | P | Y | Y | Y |
| F05 negative triggers | N | P | N | N |
| F06 progressive disclosure | Y | Y | Y | Y |
| F07 conciseness | P | P | P | P |
| F08 size limit | Y (<5k words) | Y (<500 lines) | Y (1,500-2,000 words) | Y (1,000-3,000 words) |
| F09 degrees of freedom | N | N | N | N |
| F10 resource taxonomy | Y | Y | Y | P |
| F11 what not to include | N | N | N | N |
| F12 requirements interview / examples | Y | Y | Y | N |
| F13 from current conversation | N | Y | N | N |
| F14 plan reusable contents | Y | P | Y | N |
| F15 scaffold script / template | Y | N | P | N |
| F16 writing-style rules | Y | Y | Y | Y |
| F17 named body patterns | N | P | P | N |
| F18 good vs bad examples | N | Y | Y | N |
| F19 anti-patterns list | N | N | Y | Y |
| F20 validation script / checklist | P | P | Y | Y |
| F21 packaging / install guidance | Y | Y | P | N |
| F22 functional testing | P | Y | P | N |
| F23 baseline comparison | N | Y | N | N |
| F24 trigger / description evaluation | N | Y | N | N |
| F25 subagents for testing / grading / review | N | Y | N | Y |
| F26 iteration from real usage | Y | Y | Y | N |
| F27 improving existing skills | P | Y | P | Y |
| F28 invocation control | N | N | N | N |
| F29 allowed-tools | N | N | N | N |
| F30 cross-agent portability | N | P (Claude.ai / Cowork / Claude Code only) | N | N |
| F31 security | N | Y | N | N |
| F32 script quality rules | N | N | P | N |
| F33 gotchas section advice | N | N | N | N |
| F34 human approval checkpoints | N | Y | N | N |
| F35 maintenance / versioning | N | P | P (version field) | N |
| F36 multi-model / model-specific | N | P (`--model` of current session) | N | N |
| F37 find before create | N | P | N | N |
Cell justifications for the hard ones, with quotes. F13 CURR: "The current conversation might already contain a workflow the user wants to capture (e.g., they say "turn this into a skill"). If so, extract answers from the conversation history first". F37 CURR: "Check available MCPs - if useful for research (searching docs, finding similar skills, looking up best practices), research in parallel via subagents if available, otherwise inline." F05 CURR: only the eval-design advice "the most valuable ones are the near-misses" for should-not-trigger queries. F28/F29: HEAD SKILL.md never mentions `disable-model-invocation` or `allowed-tools` in prose (grep of key names would confirm; I read the full file and saw none); the validator allows `allowed-tools` as a key. F31 CURR: "Principle of Lack of Surprise ... skills must not contain malware, exploit code".

---

## Convergence notes
- Inherited, not independent: plugin-dev `skill-development` is a fork of V1 (its reference file is a byte copy of V1's SKILL.md; same step names and the third-person/imperative rules). `skill-reviewer` encodes the same V1 rules. The Cookbooks notebook partly echoes the V1 resource taxonomy but with its own unit ("Under 5,000 tokens").
- Recurring across first-party artifacts: description is the trigger and must say what plus when; three-level progressive disclosure; imperative body; SKILL.md kept small and details in side files; iterate from real use. Independent agreement: the best-practices page, V2 and plugin-dev each state them in their own words (the 500-line rule appears in V2 and the best-practices page, different phrasing).
- Divergence: person (third versus imperative), size unit (words, tokens, lines), 1024 versus 500 versus 1,536 characters, emphasis (explain-why versus "MUST filter"), where tests live (`evals.json` versus case folders). The newest Anthropic text (V4+, INST) agrees with the Nov 2026 production skills on pushy, trigger-rich descriptions.

## Implications for create-skill (judgement, tied to evidence above)
1. Keep a short doctrine section in `create-skill` itself; Anthropic's creator deleted its doctrine in Feb 2026 (V4) and now relies on the docs, so a standalone creator should restate: what plus when in the description, all "when to use" in the description not the body, three-level loading, under 500 lines, non-obvious knowledge only, one-level references.
2. Use Anthropic's current production description style as the template: "Use this skill whenever ... Triggers include ... Do NOT use for ..." (docx/xlsx, Nov 2026), and warn that Claude undertriggers.
3. Copy the "capture from conversation first, then ask only for gaps and confirm" paragraph (F13) and the "explain the why, ALWAYS/NEVER is a yellow flag" rule; the owner's manual-only workflow skills may still need firm gates, so distinguish rule style by skill type (ability versus workflow). Judgement.
4. Add a find-before-create step: Anthropic's creator only says "finding similar skills" in passing and no first-party artifact does it; this is a differentiator.
5. Put validator numbers in the skill: name <=64, lowercase-hyphen, no `--`, no reserved words `anthropic`/`claude` (best-practices), description <=1024 for portability even though Claude Code allows 1,536 combined; note `disable-model-invocation` for workflow skills (docs), which Anthropic's own validator would reject.
6. Do not copy `init_skill.py`; use a template in the skill, or point at `claude plugin init`. Anthropic dropped its scaffold in V4.
7. Leave evaluation to `evaluate-skill`, but borrow: baseline run without the skill, held-out train/test split (60/40, 3 runs per query, 5 iterations, threshold 0.5, 20 queries 8-10 each), near-miss negatives, grader that critiques its own assertions.
8. Recommend a gotchas section: neither V1 nor CURR does; best-practices page does not stress it either; treat as owner's addition.
9. Cross-agent: Anthropic's creator is Claude-only (`claude -p`, Cowork); portability to Codex and Pi must come from the owner's design.
10. Warn the agent not to follow stale first-party numbers (skill-reviewer's 50-500 char description, "when_to_use deprecated", plugin-dev's 1,500-2,000 words).

## Not found / unverified
- Star or install counts for anthropics/skills and the plugin.
- Blog URL slug (blog title and date "March 3, 2026" are from the local text file; the URL is taken from the docs page link `claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills`, which I saw in `docs/skills.md`, not fetched live).
- Exact date INST diverged from GitHub; nothing on GitHub contains the case-folder format.
- Commit-message rationale for the V2 and V4 rewrites; no public changelog.
- `agent-creator`, `plugin-validator`, `create-plugin` bodies, `cookbook-audit` skill body, `example-skill` samples: located but not read.
- Page dates for the fetched docs (`docs/bp.md`, `docs/skills.md`, `docs/plugin-evals.md`); copies have no dates, only today's fetch (2026-12 pass).
- `/skill-creator` was not found as a built-in slash command in `docs/commands.md` (checked the bundled skills table by grep: not listed); `/skill-doctor` and `/doctor prompt-audit` exist and are cost/instruction audits.
- A first-party "skill-reviewer" in anthropics/skills: none found.
- Notes length exceeds the 4,500-word guideline because of version quotes.

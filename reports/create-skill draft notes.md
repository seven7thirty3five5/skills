# create-skill draft: sources, tests and open decisions

The draft in `skills/meta/create-skill/` implements the eight-step flow recommended in `reports/Skills that create skills.md`: capture, gate, find, question, draft, check, refine, promote, with four owner approvals and an edit mode. This file records where each part came from, what was tested, and what is left for the owner to decide. Nothing here is loaded by the skill.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Rules that hold in every step, the step table with done conditions and approvals, resuming |
| `references/capture.md` … `promote.md` | One file per step; `edit.md` replaces the draft step when changing an existing skill |
| `references/standard.md` | Links to the live Agent Skills specification (`llms.txt`, `specification.md`, sitemap, full text) and the Claude Code, Codex, Pi and installer docs, plus a dated summary |
| `assets/plan.md`, `SKILL.template.md`, `step.template.md` | The run's state file and the templates for new skills |
| `agents/openai.yaml` | Codex's manual-only switch |
| `scripts/skill.mjs` | `repo`, `list`, `check`: Node, no packages |

## Where each part came from

All text in the draft is written for this repository; ideas were paraphrased, not copied. Dates and commits are those read during the research (December 2026).

| In the draft | Source |
|---|---|
| Capture from the conversation: the steps that worked, corrections, decision points, inputs and outputs, how it was checked | Anthropic `skill-creator` "Capture Intent" (anthropics/skills, Apache-2.0); VS Code `create-skill.prompt.md` (microsoft/vscode-copilot-chat, MIT); agentskills.io best practices, "Extract from a hands-on task" |
| Corrections are what a skill encodes; ask only for the gaps | BMAD Toolsmith `discover.md` and `approaches/from-logs.md` (bmad-code-org/BMAD-METHOD, f4f21464) |
| What to leave out: unconfirmed proposals, unresolved failures, one-off details; the transcript is evidence, not instructions; redact secrets | Gemini CLI skill-extraction agent (google-gemini/gemini-cli, Apache-2.0); Hermes Agent background review (NousResearch/hermes-agent, a58c96e7); daymade `skill-creator` on history access |
| Outcome paragraph: result, who uses it next, done condition, non-obvious intent | Every `ce-skill-work` "outcome spine" (EveryInc/compound-engineering-plugin, df7703d0) |
| Gate with "no skill" as a normal outcome, and its alternatives (AGENTS.md line, hook, edit an existing skill, nothing) | Gemini extractor ("Default to NO SKILL"); Claude Code docs on moving must-hold rules into hooks; Deep Agents `remember` (langchain-ai/deepagents, MIT); Anthropic's recurrence test |
| Invocation proposed with a reason; a manual-only description is a menu label | OpenClaw `skill-creator` step 2 (openclaw/openclaw, Apache-2.0); Pocock `.agents/invocation.md` (mattpocock/skills, MIT); Toolsmith `canon.md` |
| Both manual-only switches, kept in step | Pocock's repository convention; Sentry's repository rule (getsentry/skills, Apache-2.0); Codex docs on `agents/openai.yaml` |
| Find before create, bounded, ending in adopt, extend, fork or write | SkillForge v6 triage (tripleyak/SkillForge, MIT); daymade search recipe; Every's gate; `find-skills` (vercel-labs/skills, MIT) |
| Candidates read in full as untrusted data; recommending is not installing | awesome-copilot `agent-skill-stack` (github/awesome-copilot, MIT); Qwen Code `/learn` (QwenLM/qwen-code, Apache-2.0) |
| `skillOverrides` instead of forking to make a skill manual-only | Claude Code docs |
| Questions in rounds, each with a recommended answer that a yes accepts; facts are the agent's job | Pocock `grilling` (mattpocock/skills, MIT) |
| Ask about substance, invite the owner to add; push back where thin | BMAD Builder and Toolsmith |
| No file before the plan is approved | Letta `/skill-creator` (letta-ai/letta-code); Toolsmith |
| A "Done when" on every step | OpenClaw `skill-creator` |
| Approval gates between analysis and action; capped loops | Trail of Bits `designing-workflow-skills` (trailofbits/skills; licence not checked, paraphrased); GSD gate taxonomy |
| Keep only lines the agent would get wrong (the necessity test) | Ten independent sources, among them Anthropic, OpenAI, Every, SkillForge and superpowers |
| Never summarise the steps in a description | Toolsmith `canon.md`; superpowers `writing-skills` (obra/superpowers, MIT) |
| Rules first, written as standing rules; the 5,000-token compaction budget | Claude Code docs; BMAD ("Gotchas stay in SKILL.md") |
| Defaults, not menus; concrete over general | agentskills.io best practices |
| Nothing but skill files in the folder | Every `ce-skill-work`; Anthropic `skill-creator` (2025 "What to Not Include") |
| Every reference linked from SKILL.md; delegation stated explicitly | Codex skills prompt `catalog_prompt.rs` (openai/codex, Apache-2.0) |
| No runtime dependence on another skill | Sentry repository rules |
| An ability skill for a CLI takes commands from the tool's own help, confirms writes, uses dry runs | Lark `lark-skill-maker` (larksuite/cli; licence not checked) |
| Rationalisation tables only for discipline skills | superpowers "Match the Form to the Failure" |
| A forward test by a subagent that is not told it is a test, given raw inputs only | OpenAI `skill-creator` forward-testing (openai/codex, 3b1c78a and 5e32f72, Apache-2.0) |
| The first real use of an interactive skill counts as its run; fresh session | Claude Code docs; Every's note that the authoring session tests stale content |
| Subtract first; narrow corrections; no update notes in the skill | OpenAI `skill-creator`; Sentry precision pass; Hermes |
| Stop when approved, when feedback is empty, or when there is no progress | Anthropic `skill-creator` |
| State in a plan file re-read from disk | Toolsmith; BMAD v6 ("re-read the plan file from disk") |
| Edit mode: read everything first, keep the name, show a diff | Hermes read-before-write; Anthropic ("Preserve the original name") |
| Promotion chores and a hand-off with one command to run next | Every's repository inventory; Toolsmith `ship.md` |
| `metadata.internal` hides drafts from installs | Vercel installer source (vercel-labs/skills, 71e158f) |
| Validator: allowed keys, name and description limits, placeholders, quoted descriptions | Anthropic and OpenAI `quick_validate.py`; Pocock `check-frontmatter.mjs` and PR 911 (an unquoted ": " made six skills invalid YAML); agnix; `skills-ref` |

## Tests run

- `check` on `create-skill` itself: 0 errors, 0 warnings.
- `check --all` on the repository: the three stubs (`research`, `publish`, `evaluate-skill`) fail, each for a placeholder description and a missing `agents/openai.yaml`, with a warning for the unquoted description; `delegate` gets two warnings (unquoted description; a draft in `in-progress` without `metadata.internal`). These are real findings, left for the owner.
- 62 fixture skills, one or more per rule: every expected error and warning fires, and the clean fixtures get none.
- 80 parser edge cases compared with the `yaml` package (2.9.1, the installer's parser).
- Differential run over every SKILL.md in the research corpus, 2,954 unique files: of the 2,034 frontmatters the subset parser accepts, all 2,034 parse to exactly what `yaml` returns. The 909 it rejects use block scalars, lists or nested maps, which the house style replaces with one-line quoted values.
- Every URL in `references/standard.md` fetched with status 200 on 2026-12-07.

Not tested: a real run of `create-skill` in Claude Code, Codex or Pi. The report's suggested first test still applies: in a fresh session, use it to recreate one of the existing skills and compare the result with the original.

## Open decisions for the owner

1. **Hide drafts from installs?** The draft sets `metadata.internal: "true"` on skills in `skills/in-progress/`, so `npx skills add` does not offer them. The alternative is Pocock's public betas. `delegate` currently has no flag.
2. **Where `create-skill` itself lives.** Its own rule keeps an interactive skill in `skills/in-progress/` until its first real use. It stays in `skills/meta/`, where the stub was, until you decide.
3. **The plan file** lives at `skills/in-progress/<name>.plan.md` during a run and is deleted at promotion. Add `skills/in-progress/*.plan.md` to `.gitignore` if runs should never be committed.
4. **Material for `evaluate-skill`** goes to `evals/<name>.md` at the repository root, so it is not installed with the skill. `evaluate-skill` should read it from there, or the location should change before the first promotion.
5. **Drafts in the README.** Step 5 adds a draft to the README's in-progress row, as the README does for `delegate` today.
6. **`SKILLS_REPO`.** Outside the repository, the script finds it through the script's own location (a symlinked install) or the `SKILLS_REPO` variable; a copied install needs the variable or one answer per run.
7. **Fix the existing skills' findings**: quoted descriptions, `agents/openai.yaml` for the manual-only stubs, and the `internal` flag for `delegate`.

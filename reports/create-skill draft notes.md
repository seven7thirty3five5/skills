# create-skill draft: sources, tests and open decisions

The draft in `skills/meta/create-skill/` is a workflow skill: the owner brings a rough idea, as text or as the work in the conversation, and the agent works with them until they approve a skill. It has five steps (understand, plan, draft, refine, finish) and three owner approvals (direction, plan, finished skill). This file records where each part came from, what was tested, and what is left for the owner to decide. Nothing here is loaded by the skill.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | Rules that hold in every step, the step table, resuming: 41 lines, about 650 words |
| `references/UNDERSTAND.md`, `PLAN.md`, `REFINE.md`, `FINISH.md` | One file per step. Step 3, Draft, has no file of its own: it reads the standard and one type file |
| `references/IMPROVE.md` | What differs when the run changes an existing skill instead of drafting a new one |
| `references/WORKFLOW-SKILL.md`, `references/ABILITY-SKILL.md` | Everything specific to each of the two types: direction, what the plan must settle, how to write it, how to try it |
| `references/STANDARD.md` | Links to the live Agent Skills specification (`llms.txt`, `specification.md`, sitemap, full text) and the Claude Code, Codex, Pi and installer docs; the one exception to the standard; a dated summary; the house rules for every skill; the check list |
| `agents/openai.yaml` | Codex's manual-only switch |

There are no scripts and no assets. An earlier version had a 900-line checking script, `scripts/skill.mjs`, and three templates; they are in the history at commit 2240f71.

## The owner's preferences, and how they were applied

1. **`create-skill` is itself a workflow skill.** SKILL.md says so, and it is built as `references/WORKFLOW-SKILL.md` prescribes, so it serves as the worked example.
2. **Type instructions live in `references/WORKFLOW-SKILL.md` and `references/ABILITY-SKILL.md`.** Each holds only what differs by type. What applies to every skill is in `references/STANDARD.md` once, instead of twice.
3. **Plain language before scripts.** The checking script is gone. Its checks are a ten-item list in `references/STANDARD.md`, and the one check prose cannot do, whether the YAML parses, is done by the installer itself: `npx skills add <skill folder> --list --skill <name>`. The house rules tell every new skill to bundle a script only when the same code must be exactly right every time and could not reliably be rewritten from a description.
4. **`disable-model-invocation` is the one exception to the standard**, stated under its own heading in `references/STANDARD.md`. One correction: Codex does not honour the frontmatter key. It reads the setting from `agents/openai.yaml`, which is why a manual-only skill carries both.
5. **Rough idea in, refinement with the owner, approval out.** The eight steps and four approvals of the first draft became five steps and three approvals. Capture, gate and search merged into one step with one approval; step 4 is an open-ended loop that the owner ends.

A second round of notes from the owner changed these parts:

6. **Willing to say no.** Step 1 judges whether the idea should be a skill at all and recommends against one when an AGENTS.md line, a hook, an MCP server, a CLI, a subagent or nothing fits better, even though the owner asked for a skill. The owner can overrule.
7. **One skill or several.** Step 1 also judges the split: one skill by default; several only when a part needs its own session, has different side effects or permissions, or is wanted outside the workflow. It judges the reverse too, an idea that is really a step of an existing skill.
8. **The conversation is evidence, not the design.** Step 1 cleans up what it captured: detours dropped, steps reordered, this run's particulars generalised, each step questioned. Every change from what actually happened is listed as a proposal and confirmed in step 2, so neither the mess nor an unseen improvement reaches the skill.
9. **Grilling.** Rule 7 and step 2: facts are researched; decisions, taste and discretion are the owner's and are never settled silently. Questions come in rounds with a recommended answer, vague answers get follow-ups, and anything the owner hands back is recorded as delegated.
10. **Concrete examples first.** Step 1 collects two or three real uses with what a good result looks like; the plan, the ability skill's trigger list and the trial in step 4 all start from them.
11. **Descriptions** are in the third person everywhere. "The description is the trigger" holds for model-invoked skills only: the model never chooses a manual-only skill, so a workflow skill's description is a menu line for the owner.
12. **Prescriptiveness matches fragility**, and folders are split by job (`references/` documentation, `assets/` output templates, `scripts/` code). Two of the notes pull against the preference for plain language: "scripts handle repeated work" and "validate mechanically". The draft resolves them this way: repetition alone does not earn a bundled script, and the mechanical checks (name pattern, lengths, YAML) are run with one-off commands and the installer, not with a script kept in the skill.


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
| Check list: name, keys, quoted description, placeholders | Anthropic and OpenAI `quick_validate.py`; Pocock `check-frontmatter.mjs` and PR 911 (an unquoted ": " made six skills invalid YAML); agnix; `skills-ref` |
| Check list: the installer as the YAML check | Installer docs (`--list`), and a test with a broken and a hidden skill |
| `$0` to `$9`, and the names `ship`, `ship-local`, `steward`, `synced`, `anthropic-skills` | Claude Code skills docs ("Available string substitutions", "Resolve skills that share a name", reserved names) |
| An invalid `agents/openai.yaml` loses its policy; a nested SKILL.md is a second skill in Codex | Codex source, `codex-rs/ext/skills/src/loader/metadata.rs` (ignores a file it cannot parse) and `discovery.rs` (recursive scan) (openai/codex, Apache-2.0) |
| "All three follow symlinked skill folders" | Claude Code docs; Codex docs ("Build skills") and `codex-rs/ext/skills/src/loader/host.rs`; Pi `packages/coding-agent/src/core/skills.ts` (badlogic/pi-mono, main as fetched on 2026-12-07) |
| Hand-over install from the local repository, `-g` for every project | Installer docs, `docs/commands.md` (vercel-labs/skills, MIT), and a test install into a throwaway home folder |

## Tests run

On the current draft:

- Its own check list, by hand: every reference file is linked from SKILL.md, every path it names exists, both switches agree, and nothing but SKILL.md, `references/` and `agents/` is in the folder.
- The installer reads it: `npx skills add <skill folder> --list --skill create-skill` finds the skill. The same command reports a skill with an unquoted ": " in its description as skipped, and shows a hidden draft only when it is asked for by name.
- The removed checking script, run once more from the history: no errors.
- The hand-over command, `npx skills add <repository path> -g --skill create-skill`, run against a throwaway home folder: it installs to `~/.agents/skills/create-skill` with a Claude Code symlink.
- In a scratch git repository: `mv` of an untracked draft (where `git mv` fails), and `git add -N` before `git diff` so that new files show.
- Links in `references/STANDARD.md`: all fetched with status 200 earlier on 2026-12-07. A recheck after the restructure got 200 from nine and a "Vercel Security Checkpoint" page (403, retry later) from five on agentskills.io and learn.chatgpt.com, after many fetches from one address. The addresses are unchanged.

Not tested: a real run of `create-skill` in Claude Code, Codex or Pi. The report's suggested first test still applies: in a fresh session, use it to recreate one of the existing skills and compare the result with the original.

## Independent review

A separate agent dry-ran three scenarios against the first draft (eight steps, with the checking script), fact-checked it against the saved sources and tried to break the script. It reported 10 defects and 8 judgement calls. Each claim was checked before it was acted on. The fixes to the steps carried over into the current draft; the fixes to the script went with the script, and what it had learned is now in the check list and the summary in `references/STANDARD.md`.

Fixed (step numbers in this list are those of the first draft):

- A trial run could push, publish or deploy for real. Step 4 now records a safe target for trials, step 7 runs only against it (or treats the skill as interactive), and rule 8 asks before anything that leaves the machine or cannot be undone.
- A single-project skill had no path through the steps. Rule 3 now covers skills and plan files, other writes need the owner's approval of the text, and the gate, draft and promote steps describe the project branch.
- The hand-over command installed nothing new before a push, and into the current project. It now installs from the local repository with `-g`.
- False errors: a path in backticks that is not in the skill folder (it may name a file in another project) and a TODO mentioned in prose are now warnings; a `../` link from a reference file that lands inside the skill is no longer called outside it.
- Missed problems: dot files were not scanned (a `.env` with a token passed); `ship`, `ship-local` and `steward` were not flagged; `$1` in SKILL.md was not flagged; an `agents/openai.yaml` that no parser can read passed; `list` exited 0 without a repository.
- `git mv` fails on an untracked draft; edit mode's diff hid new files; edit mode promised a comparison with the previous version that no step made (step 7 now runs both, through `git worktree`); a draft edited in `skills/in-progress/` could not finish.
- Forking copied files before the plan was approved; it now waits for step 5.
- The repository path given once was not carried forward; the plan file now has a Repository line.
- The skill broke its own rules: its description summarised the steps, and its step files did not name the plan file's path.
- Status values for a stopped run and for a trial the owner has not yet run; a one-line topic for runs started without text; a Codex note to start replies to approvals with `$create-skill`; a fallback where no subagent can be spawned; `git log` is fair evidence in step 1; the edit mode keeps a skill's settings unless asked to change them; adopting a skill to use by hand works only in Claude Code.
- Messages: `anthropic-skills` is reserved only as an exact name; the claim about claude.ai uploads was replaced with what Anthropic's documentation says; a nested SKILL.md is now described as a problem in Codex, which scans recursively; `npx skills check` reports local edits only for project installs.

Not changed:

- "Pi follows symlinked folders" was called unsupported. Pi's loader source follows symlinked folders, so the sentence stays, with the source recorded above.
- Name clashes with installed skills from elsewhere are caught when the name is chosen in step 1, not in the check: a copy of the owner's own skill is installed too, and a check cannot tell a copy from a clash.

## Open decisions for the owner

1. **Hide drafts from installs?** The draft sets `metadata.internal: "true"` on skills in `skills/in-progress/`, so `npx skills add` does not offer them. The alternative is Pocock's public betas. `delegate` currently has no flag.
2. **Where `create-skill` itself lives.** Its own rule keeps an interactive skill in `skills/in-progress/` until its first real use. It stays in `skills/meta/`, where the stub was, until you decide.
3. **The plan file** lives at `skills/in-progress/<name>.plan.md` during a run and is deleted at promotion. Add `skills/in-progress/*.plan.md` to `.gitignore` if runs should never be committed.
4. **Material for `evaluate-skill`** goes to `evals/<name>.md` at the repository root, so it is not installed with the skill. `evaluate-skill` should read it from there, or the location should change before the first promotion.
5. **Drafts in the README.** Step 3 adds a draft to the README's in-progress row, as the README does for `delegate` today.
6. **`SKILLS_REPO`.** Started outside the repository, `create-skill` finds it through the `SKILLS_REPO` variable, or asks once per run.
7. **Fix the existing skills' findings**: quoted descriptions, `agents/openai.yaml` for the manual-only stubs, and the `internal` flag for `delegate`.
8. **Project skills.** Step 1 can place a single-project workflow in that project's `.agents/skills/`, written only with your approval. Remove that branch if `create-skill` should only ever write to this repository.
9. **`evaluate-skill` is a stub.** The last step names it as the next command and says that it is not written yet.
10. **Ability skills and the README.** The README allows a model-invoked skill in two cases only: a step promoted out of a workflow, or a cross-domain capability in `misc`. `references/ABILITY-SKILL.md` holds to that; an ability that fits neither is steered into a workflow's reference files.

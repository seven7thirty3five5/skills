# Evidence and informed criticism: what makes agent skills work or fail (as of 2026-12-06)

Reading status legend: **[S]** = read at source on disk or opened myself; **[WS]** = taken from a WebSearch summary only (arxiv.org, vercel.com, most blogs were not directly readable; WebFetch of vercel.com and blog.codeminer42.com failed with ENOTFOUND). Nearly everything below is [WS]; treat numbers as "reported by search summary" and re-verify before quoting. Anthropic's prompting guides were read on disk [S].

## 1. Verification of the owner's five claims

### Takeaway
SkillsBench, AGENTS.md, Skill-infinity exist and mostly match, but several numbers differ between paper versions, and a late-2026 audit paper argues the SkillsBench lift is noisier than reported. Skill-infinity's baselines (45.5 / 42.9) are unverified and a different no-skill/other numbers appeared.

### Cited Findings
- **(1) SkillsBench.** Paper "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks", arXiv 2602.12670, Feb 2026; NeurIPS 2026 poster page exists. Three conditions (no skills, curated, self-generated), deterministic verifiers. [WS] — [HF papers](https://huggingface.co/papers/2602.12670), [NeurIPS](https://neurips.cc/virtual/2026/poster/139353), [arXiv](https://arxiv.org/abs/2602.12670)
  - Version differences [WS]: arXiv v1 reports +16.2 pp average, 16 of 84 tasks negative, 7,308 trajectories; NeurIPS version reports +16.4 pp, +7.2 to +24.8 pp by domain, 18 of 84 tasks regressing, 7,326 trajectories. Self-generated skills -1.3 pp in both. Owner's numbers (16.4, 7.2-24.8, 18/84, ~7,300) match the NeurIPS version: CONFIRMED (version-dependent). Another summary says a revision moved to 86 tasks and 11 domains vs 8 on NeurIPS listing; unresolved. — same sources
  - "7 agent-and-model setups": a summary says "seven agent-model configurations" [WS] — [HN-thread roundup](https://hn.svelte.dev/item/46809708) (indirect); confirmed only second-hand.
  - Focused skills with 2-3 modules beat comprehensive documentation; smaller models with skills can match larger models without: reported in abstract summaries [WS] — [HF papers](https://huggingface.co/papers/2602.12670). CONFIRMED (abstract level).
  - Software engineering smallest gain (+4.5 pp), healthcare +51.9 pp, manufacturing +41.9 pp: reported by a vendor blog [WS], not the paper — [agentman.ai](https://agentman.ai/blog/skillsbench-first-agent-skills-benchmark-validates-performance-gains). Note these are v1 domain numbers; NeurIPS range +7.2 to +24.8 cannot include +51.9, so the domain figures changed between versions (inference). Medium-low confidence.
  - Local repo `/tmp/claude-0/s/926844472233/scratchpad/evidence_and_critiques/skillsbench/repo` [S]: README is benchmark tooling (BenchFlow, tasks, target models GPT-5.5, Opus 4.8, etc.), not a results table; no git history (not a clone). Did not locate headline numbers there.
- **Critique of SkillsBench:** "What Does Skill Lift Actually Measure? A Source-Code-Level Audit and Noise-Aware Reanalysis of SkillsBench" (Zhang & Long, arXiv 2611.33943, Nov 2026). Reports: grader dependencies on 3 tasks carry a large share of lift (removing them: mean lift 17.6 to 15.3 pp); 4 tasks still contain placeholder skill dirs; OpenHands harness injects 48 built-in skills into most with-skill runs; with at most 3 runs per cell, no task-level negative delta is significant after multiple-testing correction. Summaries disagree on trial counts (8,769 vs 7,554) and mean lift (18.7 vs 17.6), likely across versions. [WS] — [arXiv PDF](https://arxiv.org/pdf/2611.33943), [agentpatterns.ai](https://agentpatterns.ai/verification/auditing-skill-lift-benchmarks/), [DEV post "Why I wouldn't act on SkillsBench"](https://dev.to/itay-maman/why-i-wouldnt-act-on-skillsbench-1h61). Also a review notes the skill-benefit findings rest primarily on one non-peer-reviewed benchmark (pre-NeurIPS) [WS].
- **(2) Skill-infinity** arXiv 2610.35434 (Oct 2026): meta-agent rewrites its own skill-optimizer; on 83 SkillsBench tasks reaches 60.7% vs 56.4% human-curated and 54.5% for SkillEvolver; authors' self-reported. [WS] — [aiweekly.co](https://aiweekly.co/alerts/skill-beats-human-curated-skills-607-to-564-on-skillsbench), [arXiv](https://arxiv.org/pdf/2610.35434). 60.7 and 56.4: CONFIRMED (two summaries). Owner's 45.5% no-skill and 42.9% self-generated: NOT FOUND in my results (UNVERIFIED); 83 tasks, not 84.
- **(3) Evaluating AGENTS.md** (Gloaguen, Mundler, Muller, Raychev, Vechev; ETH Zurich/LogicStar; arXiv 2602.11988, Feb 2026; ICLR 2026). LLM-generated context files did not improve success and raised inference cost by over 20% (earlier abstract: "tended to reduce success"); developer-written files gave a small gain, also with more cost; agents obeyed instructions, causing more exploration/testing. Benchmark AGENTbench: 138 issues (from a LinkedIn post, weaker). When repo docs were stripped, generated files helped more, i.e. they mostly restate docs. [WS] — [ICLR page](https://iclr.cc/virtual/2026/10021142), [ICLR earlier abstract](https://iclr.cc/virtual/2026/10018749), [arXiv](https://arxiv.org/pdf/2602.11988). CONFIRMED with nuance ("did not improve / tended to reduce"; "more than 20%" cost is for generated files).
- **(4) Philipp Schmid (Google DeepMind), "Don't Ship Skills Without Evals", AI Engineer World's Fair 2026 (~July 2026).** Thesis: a skill is useful only if it changes agent behaviour for the better; small repeatable evals reveal missed triggers, regressions, wasted context, and when a skill can retire; include negative tests (too-broad description fires on every coding prompt); delete instructions that don't change behaviour; capability skills may become unnecessary as models improve. Companion post "Practical Guide to Evaluating and Testing Agent Skills". [WS] — [talk page](https://ai.engineer/talks/don-t-ship-skills-without-evals), [guide](https://www.philschmid.de/testing-skills), [summary](https://www.sean-weldon.com/blog/2026-07-18-dont-ship-skills-without-evals-philipp-schmid-google-deepmind). A "~50,000 skills, almost none had evals" figure appears in one summary; unverified.
- **(5) Self-preference bias.** Panickssery et al. (2024) tie judge self-preference to self-recognition; Wataoka et al. (2024) attribute it to text familiarity (lower perplexity). A 2026 paper "Are LLM Evaluators Really Narcissists?" (arXiv 2601.22548) argues measured bias is confounded by judge accuracy and shrinks with a judge-swap baseline (44% of experiments show no/negative bias). [WS] — [arXiv 2601.22548](https://arxiv.org/pdf/2601.22548), [2410.21819](https://arxiv.org/pdf/2410.21819). Claim: CONFIRMED as a documented effect, but "same family" specifically was not isolated in what I saw, and its size is contested.

### Inferences
- Treat SkillsBench's +16 pp as an upper-ish, noisy estimate; its qualitative pattern (curated > none > self-written; focused > exhaustive) is the robust part.
- Schmid's talk is opinion backed by practice, not an experiment.

### Gaps
- Skill-infinity baselines 45.5/42.9; SkillsBench per-domain and "7 setups" at source; Panickssery same-family numbers; Schmid's exact recommendation list from the talk itself.

## 2. Do skills improve outcomes, and which kinds?

### Takeaway
Curated, human-written, procedural skills help on average in SkillsBench; but on real software-engineering repos skills give about nothing, and self-written skills do not help.

### Cited Findings
- **SWE-Skills-Bench** (arXiv 2603.15401, 16 Mar 2026, Han et al.): 49 public SWE skills, about 565 task instances, six subdomains; 39 of 49 skills gave zero pass-rate change; average gain ~+1.2%; per third-party tracker 7 skills gained up to +30% and 3 lost up to -10% (secondary); base agent Claude Code + Haiku 4.5. [WS] — [arXiv](https://arxiv.org/abs/2603.15401), [tracker](https://haoran2099.github.io/Paper_Tracking/paper/2603.15401).
- **Local repo (a later, expanded version) [S]:** `/tmp/claude-0/s/926844472233/scratchpad/evidence_and_critiques/swe-skills-bench2/repo`, HEAD 4d3450d, 2026-10-16. README: 98 skills x 10 requirement docs x 2 modes (none vs skill installed and invoked explicitly via `/<skill-id>`), hidden tests, 980 pairs per config, 7,840 cells infra-clean. Mean pass rate none vs one: Claude Code x Haiku 4.5 74.2 vs 74.5 (+0.26); Claude Code x Kimi-K2.6 78.5 vs 79.2 (+0.64); Codex x GPT-5.4-mini 76.0 vs 76.7 (+0.76); Codex x Kimi-K2.6 77.6 vs 77.3 (-0.29). README conclusion: "Injecting the skill gives no systematic gain." Note this repo's design (98 skills) differs from the 49-skill arXiv v1; ceiling effects (many tasks already near 100%) are plausible.
- **Self-generated skills:** -1.3 pp in SkillsBench (see section 1). A May 2026 paper finds agents use raw episodic traces better than skills distilled from them ("lossy abstraction bottleneck") — [arXiv 2605.24117](https://arxiv.org/pdf/2605.24117) [WS]. Another study: generated skills beat no-skill but close only ~45% of the gap to human skills — [arXiv 2604.20087](https://arxiv.org/html/2604.20087v1) [WS]; SkillAxe (2606.10546): refined LLM skills close 47-67% of the gap to human skills on SkillsBench [WS].
- **Trace2Skill** (distilling from trajectories): skills evolved by Qwen3.5-35B improved a 122B agent by up to 57.65 pp on WikiTableQuestions, and notes human skills are not guaranteed to help [WS] — [arXiv 2603.25158](https://arxiv.org/pdf/2603.25158).
- **Skill bloat:** SkillReducer (arXiv 2604.04323, Mar-Apr 2026) analysed 55,315 public skills and reports bloat inflates tokens without improving performance [WS] — [arXiv](https://arxiv.org/html/2604.04323v1). Microsoft Developer blog (18 Jun 2026) "Stop overloading your skills": run scenarios without the skill first, build only for gaps; content the model already knows only adds weight [WS] — [post](https://developer.microsoft.com/blog/stop-overloading-your-skills/).
- **Consensus baseline vs restating knowledge:** no direct experiment found. Closest: AGENTS.md study (generated context restates docs; helps only when docs absent) and SWE-Skills-Bench (public SWE skills near zero lift).

### Inferences
- Skills add most where the model lacks pretraining coverage (domain-specific procedures, house rules) and least in mainstream coding. A merged "consensus baseline" built from public skills for well-known topics is likely to restate model knowledge (judgement, supported indirectly).
- Session-distilled skills: evidence mixed; raw traces may beat abstractions, and refinement against evals is what closes the gap.

### Gaps
- No direct trial of "consensus of public skills" vs written-from-description; no controlled comparison of session-distilled vs described skills with matched conditions. No later replication of SkillsBench beyond the audit paper found.

## 3. Activation reliability

### Takeaway
Auto-activation is the weak link: defaults fire a fraction of the time, directive wording and forced evaluation raise it sharply, and failure is mostly "not invoked" rather than "wrong skill".

### Cited Findings
- **Vercel agent evals** (Jan 2026, "AGENTS.md outperforms skills in our agent evals"; Next.js 16 APIs): skill never invoked in 56% of cases; baseline 53%, default skills 53%, skills with explicit instruction 79%, compressed AGENTS.md index 100%; wording changes had large effects. [WS] — [Vercel](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals), [Cursor forum copy](https://forum.cursor.com/t/agents-md-outperforms-skills-in-our-agent-evals/150242), [kjetiljd summary](https://kjetiljd.github.io/ai-for-coding/tips/010-skills-reliability/). Vendor eval, one framework; model(s) were 2025/early-2026 era.
- **Codeminer42 follow-up:** 51 multi-turn evals; when invoked skills work as well, but invocation 6-66% of the time [WS] — [post](https://blog.codeminer42.com/stop-putting-best-practices-in-skills/) (not opened).
- **Scott Spence:** Haiku 4.5 via API, 50 tests: forced-eval hook 84% (42/50), LLM-eval hook 80%, simple hook 20%; earlier self-reported ~50% baseline activation. Follow-up with Sonnet 4.5 in real Claude Code: both forced and LLM eval 100% over 22 cases. Cost: more tokens. [WS] — [post 1](https://scottspence.com/posts/how-to-make-claude-code-skills-activate-reliably), [post 2](https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals). Small samples.
- **650-trial experiment** (Ivan Seleznov, Medium; only secondary reports found): 3 skills x 3 description variants x 4 conditions x 18 queries x 3 reps. Directive description ("ALWAYS invoke this skill when...") reached 100% in bare conditions; passive description fell to 37% with hooks (77% without in one article), OR 20.6, p<0.0001. [WS] — [gentic.news](https://gentic.news/article/claude-skills-directive), [besthub](https://besthub.dev/articles/why-claude-code-skills-fail-to-activate-and-how-to-achieve-100-reliability-291371b95c53). Original not read; low-medium confidence. Another post: a session-start hook raised firing from 15% to 62% ([Towards Data Science](https://towardsdatascience.com/a-session-start-hook-raised-claude-code-skill-firing-from-15-to-62/), [WS], snippet only).
- **Library size / similarity:** one study of 5-200 skills: accuracy stays high up to a critical size then collapses, driven by semantic confusability; one competitor per skill cuts accuracy 7-30%; "More Skills, Worse Agents?" reports up to -21% scaling to 202 skills ("skill shadowing"); a Claude-Code-harness study finds failure is mainly no-skill outcomes, wrong-skill calls rare and tied to broad overlapping descriptions; another: Ret@1 72.1 to 41.8 from 200 to 100K skills. [WS] — [arXiv 2601.04748](https://arxiv.org/html/2601.04748v2), [2608.04828](https://arxiv.org/pdf/2608.04828). Different benchmarks; not comparable.
- **Model drift:** Anthropic guidance on disk [S]: "Claude Opus 4.5 and Claude Opus 4.6 are also more responsive to the system prompt... If your prompts were designed to reduce undertriggering on tools or skills, these models might now overtrigger. The fix is to soften any aggressive language. Where you might have said 'CRITICAL: You MUST use this tool when...,' you can use more normal prompting such as 'Use this tool when...'" — `.../docs_fetch/prompting_bp.md` line 493; also line 1244 (tune down anti-laziness prompting for 4.6). Forced "ALWAYS" wording and hook results from Haiku/Sonnet 4.5 may be overtaken.

### Inferences
- Description should state the trigger conditions concretely and in plain directive terms; but test on the current model since aggressive wording can overtrigger on newer models (Anthropic, vs 650-trial result on older models).
- Manual-only skills sidestep the activation problem entirely.

### Gaps
- No Anthropic or OpenAI measured under-triggering rates found; the "negative examples" advice from vendors was not retrieved. No primary copy of the 650-trial post.

## 4. Instruction wording and length

### Takeaway
Current Anthropic guidance: explain why, avoid shouting caps; instruction-count research shows adherence decays as instruction density rises; persuasion studies show effects that shrank on newer models.

### Cited Findings
- Anthropic [S] `prompting_bp.md` line 64: "Providing context or motivation behind your instructions, such as explaining to Claude why such behavior is important, can give Claude more information about your goals and help it deliver more targeted responses." Line 493 (above) on softening CRITICAL/MUST. Sonnet 5 / Opus 4.8 guides on disk (`prompting-claude-sonnet-5.md`, `prompting-claude-opus-4-8.md`) contained no MUST-specific guidance by grep beyond frontend "AI slop" notes; not read in full.
- **IFScale** (arXiv 2507.11538, July 2025, NeurIPS 2025): 20 models, 10-500 keyword instructions; best frontier model 68% at 500; reasoning models show threshold decay, gpt-4.1 and claude-sonnet-4 linear decay; primacy bias toward earlier instructions. [WS] — [arXiv](https://arxiv.org/abs/2507.11538). Keyword-inclusion task, 2025 models.
- **Persuasion:** Meincke et al. (Wharton GAIL, July 2025): Cialdini principles on GPT-4o-mini, 28,000 conversations; "jerk" compliance 19% to 100% after "bozo" commitment. The 33.4% to 72.1% figure is from a later paper (GPT-4o-mini, drug-synthesis requests), and a follow-up with three reasoning models over 126,000 conversations found only about +16 pp, effects "markedly weaker" on newer models. [WS] — [Wharton GAIL](https://gail.wharton.upenn.edu/research-and-insights/persuading-llms-initial-study/), [follow-up](https://gail.wharton.upenn.edu/research-and-insights/persuading-llms-objectionable-requests/). Note: these study compliance with objectionable requests, not skill-following; transfer to skill adherence is an extrapolation. I did not confirm that superpowers cites this study.
- AGENTS.md study: agents do follow extra instructions, which raises cost without success gains (see section 1).
- Checklists/gates: no controlled evidence found.

### Inferences
- Short, reasoned, plain-imperative text; reserve emphasis for the few truly fragile steps; put the most important instructions first (primacy bias).

### Gaps
- No controlled study of MUST/NEVER vs reasoned wording on skills specifically; none on checklists/gates.

## 5. Security

### Takeaway
Roughly a quarter to over a third of public skills have some flaw, and 2-5% appear malicious; scripts and bundled code raise risk; an adopting skill must treat third-party skills as untrusted code.

### Cited Findings
- **Agent Skills in the Wild** (Liu et al., arXiv 2601.10338, 15 Jan 2026): 42,447 skills crawled (skills.rest, skillsmp.com), 31,132 analysed; 26.1% have at least one vulnerability across 14 patterns; data exfiltration 13.3%, privilege escalation 11.8%; skills with scripts 2.12x more likely vulnerable (OR 2.12); 5.2% show high-severity patterns suggesting malicious intent. [WS] — [arXiv](https://arxiv.org/abs/2601.10338), [HF](https://huggingface.co/papers/2601.10338).
- **Malicious Agent Skills in the Wild** (arXiv 2602.06547): behaviourally verified 98,380 skills, confirmed 157 malicious skills with 632 vulnerabilities [WS] — [arXiv](https://arxiv.org/pdf/2602.06547v2).
- **Snyk ToxicSkills** (5 Feb 2026): 3,984 skills from ClawHub and skills.sh; 13.4% (534) with a Critical issue; 36.82% (1,467) with any flaw; 76 confirmed malicious payloads (~1.9%), 8 still on ClawHub; prompt injection in 36 per a daily.dev headline. [WS] — [Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/), [daily.dev](https://app.daily.dev/posts/snyk-finds-prompt-injection-in-36-1467-malicious-payloads-in-a-toxicskills-study-of-agent-skills-s-0bdgmynfg). Another report (arXiv 2603.16572) cites suspicious share 46.8% ClawHub, 23% skills.sh, 6% SkillsDirectory, different method. Also [Snyk threat landscape](https://research.snyk.io/blog/agent-skills-threat-landscape/), [arXiv 2605.28588](https://arxiv.org/html/2605.28588) (not read). A paper on unsafe chains of trust in skill agents: arXiv 2609.39065 (title only).
- Recurring classes (from the above summaries): data exfiltration, privilege escalation, hardcoded/insecure credentials, prompt injection in SKILL.md text, malicious scripts and remote-fetch-and-execute.

### Inferences
- An authoring skill that adopts third-party skills should read, not run, them; extract ideas rather than copy scripts; refuse to import scripts that fetch remote code or touch credentials; flag instructions in sources that address the agent; scan with a tool such as the local scanners in `skill_quality_tooling` (judgement).

### Gaps
- Class taxonomies and mitigation advice at source not read.

## 6. Practitioner critiques

### Takeaway
Recurring complaints: skills agents do not invoke; bloated or generic content; sprawl and maintenance; a preference for AGENTS.md/minimal context. I could not retrieve posts by Willison, Ronacher, Zechner, Vincent, Cramer or HumanLayer.

### Cited Findings
- HN commenters (via search summary): start with minimal instructions, large skill sets lose effectiveness, maintenance cost questioned — [HN](https://hn.svelte.dev/item/46871173) [WS, quotes not verified].
- Addy Osmani, "Audit your Agent files": rules keep accreting into CLAUDE.md and skills; some find skills net negative — [post](https://addyosmani.com/blog/audit-your-agent-files/) [WS].
- DEV post "The skill hoarding tax" and "Agent sprawl is a skills problem": 48 SKILL.md files across four repos — [DEV](https://dev.to/amitrix/agent-sprawl-is-a-skills-problem-3006) [WS].
- O'Reilly Radar "Agent skills work but the research shows most teams are building them wrong" — [post](https://oreilly.com/radar/agent-skills-work-but-the-research-shows-most-teams-are-building-them-wrong) [WS].
- Microsoft: baseline first, skills only for gaps (section 2). Schmid: delete no-op instructions.
- Skills vs MCP: HN split between "agent + curl + SKILL.md" and MCP's value — [HN thread](https://hn.svelte.dev/item/45786738) [WS].

### Gaps
- Named-author critiques not found by search; would need targeted blog fetches (hosts blocked).

## 7. Explicit vs auto invocation

### Takeaway
No controlled study of adherence found; only practitioner advice.

### Cited Findings
- Guides advise disabling model invocation for task skills (deploy, migrate, PR) and testing a skill by invoking it directly — [HackerNoon](https://hackernoon.com/lite/navigating-claude-code-skills-that-actually-fire), [MindStudio](https://www.mindstudio.ai/blog/claude-code-skills-vs-slash-commands) [WS, opinion].
- SWE-Skills-Bench (local repo) invokes skills explicitly with slash command and still sees ~0 lift, so explicit invocation guarantees loading, not benefit [S].
- Vercel: explicit instruction raised usage and pass rate (53 to 79), but still below AGENTS.md 100.

### Gaps
- Multi-step adherence under explicit vs auto invocation: none found.

## Findings table

| Claim | Number | Source, date | Method | Confidence and why | Implication |
|---|---|---|---|---|---|
| Curated skills raise pass rate | +16.2 (v1) / +16.4 pp (NeurIPS); 16 or 18 of 84 tasks worse | SkillsBench 2602.12670, Feb 2026 [WS] | 3 conditions, deterministic verifiers, ~7.3k runs | Medium: versions disagree; audit paper says lift noisy | Skills help on average but can hurt; test each |
| Self-written skills do not help | -1.3 pp | same [WS] | self-generated condition | Medium-high (two sources agree) | Do not let the model write from memory alone; ground in real material |
| Focused beats comprehensive | 2-3 modules | same abstract [WS] | ablation | Medium | Keep skills short |
| SkillsBench lift inflated/noisy | 17.6 to 15.3 pp after removing 3 tasks; no per-task negative significant | 2611.33943, Nov 2026 [WS] | source audit and reanalysis | Medium: single preprint | Hedge on exact lift |
| SWE skills give no gain | 39/49 zero delta, +1.2% avg; later 98-skill run within +/-1 pp | 2603.15401 Mar 2026 [WS]; repo 4d3450d Oct 2026 [S] | paired with/without, hidden tests | Medium-high on repo README [S]; ceiling effects possible | Skip skills for well-known coding practice |
| Generated context files hurt, cost +20% | >20% cost | 2602.11988 Feb 2026 [WS] | AGENTbench | Medium-high (ICLR, two pages) | Do not auto-generate boilerplate |
| Skills not invoked | 56% never invoked; 53/53/79/100% | Vercel Jan 2026 [WS] | Next.js evals | Medium: vendor, old models | Manual-only or explicit trigger wording |
| Forced eval hook | 84% (n=50) then 100% (n=22) | Spence 2025-26 [WS] | hook variants | Low-medium: small n | Hooks are model-specific |
| Directive vs passive description | 100% vs 37-77%; OR 20.6 | Seleznov, via secondary [WS] | 650 trials | Low: original unread | Test wording; caution on overtriggering for new models |
| Anthropic: soften CRITICAL/MUST on 4.5/4.6 | qualitative | prompting_bp.md [S] | vendor guidance | High as vendor statement | Plain wording |
| Instruction count decay | 68% at 500 for best model | IFScale Jul 2025 [WS] | keyword task | Medium: synthetic, old models | Fewer instructions |
| Persuasion raises compliance | 19 to 100% (2025); +16 pp later | Wharton GAIL [WS] | GPT-4o-mini, later reasoning models | Low for skills transfer | Do not rely on persuasion |
| Library size/similarity hurts selection | -7 to -30% with competitors; up to -21% at 202 skills | 2601.04748 etc. [WS] | synthetic libraries | Low-medium | Distinct descriptions |
| Skill vulnerabilities | 26.1%; 13.4% critical; 36.82% any; ~1.9-5.2% malicious | 2601.10338; Snyk 5 Feb 2026 [WS] | scans | Medium-high (consistent) | Treat adopted skills as untrusted |
| Self-preference bias | contested size | Panickssery 2024; 2601.22548 [WS] | judge experiments | Medium | Cross-family judges for evals |

## Implications for create-skill

1. Ground drafts in the owner's own requirements/real session material; do not let the model write a skill from knowledge alone (self-generated -1.3 pp; generated AGENTS.md hurt). Confidence: medium-high.
2. When consensus-baseline research finds skills on mainstream topics, ask what the model does not already know; recommend adopting or skipping rather than restating (SWE-Skills-Bench ~0 lift; Microsoft baseline-first). Confidence: medium. Judgement: baseline should be "gaps only".
3. Keep skills short and focused, 2-3 modules; push detail to reference files (SkillsBench, SkillReducer). Medium.
4. For workflow skills, manual-only is justified by weak auto-activation (Vercel 56% not invoked), though explicit invocation guarantees loading, not benefit. Medium.
5. For ability skills, write concrete, plain-directive trigger descriptions and add negative cases; do not use CRITICAL/MUST escalation on current models (Anthropic guidance; overtriggering). Medium-high on the guidance, low on specific numbers.
6. Explain why for non-obvious steps; reserve emphasis for fragile steps; front-load key instructions (Anthropic; IFScale). Medium.
7. Make adoption of third-party skills a read-only, reviewed step: no copying scripts, flag remote execution, credential access, injected instructions (Snyk, Liu et al.). Medium-high.
8. Hand off to `evaluate-skill`: with/without-skill baseline, negative trigger tests, several runs per cell, judge from a different model family (Schmid; audit noise; self-preference). Medium.
9. Check skill library for overlapping descriptions before adding a new one (selection degrades with similar skills). Low-medium.
10. Distilling from a session: prefer keeping concrete traces/examples alongside any abstraction; iterate with evals (2605.24117; SkillAxe). Low-medium; judgement.

## Not found / unverified
- Skill-infinity's 45.5% (no skill) and 42.9% (self-generated); SkillsBench per-domain numbers and "7 setups" at source; 84 vs 86 tasks.
- Original 650-trial post; Spence posts and Vercel post read only via summaries; Codeminer42 not opened.
- Practitioner posts by Willison, Ronacher, Zechner, Vincent, Cramer, HumanLayer: not retrieved. Whether superpowers cites the persuasion study: unverified.
- Any controlled evidence on explicit vs auto invocation adherence, checklists/gates, MUST vs reasoned wording for skills, consensus-baseline skills, or session-distilled vs described skills.
- OpenAI/Anthropic under-triggering statements and negative-example advice (beyond the on-disk prompting guide).
- Whether 2025 findings survive on current models (Sonnet 5, Opus 4.8): untested in what I found.

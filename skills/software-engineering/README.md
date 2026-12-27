# Software engineering

A workflow that takes a piece of work from a rough idea to merged code. I talk to one agent, [Pi](https://pi.dev). It makes a clear small change by itself. For anything riskier or bigger it starts other vendors' coding agents in terminal panes beside it: one builds, and one from another vendor reviews.

> **Status, 2026-12-26:** tried on more than forty live builds, none of them on a real git host yet. See [What has been tried](#what-has-been-tried).

## Commands

I type `/skill:swe` and what I want, or nothing to pick up work that stopped. Each command offers the next one when it is done, so `swe` is the only one I have to remember.

| Command | What it does |
| --- | --- |
| [`swe`](swe/SKILL.md) | Looks for unfinished work first. Then it says what will be true when mine is done, chooses the steps, and starts them |
| [`swe-setup`](swe-setup/SKILL.md) | Prepares a project, once: the check command, the agents, the git host. Run it again after an update |
| [`swe-align`](swe-align/SKILL.md) | Settles with me what to build, and writes it up as one issue, or as a spec with tickets |
| [`swe-apply`](swe-apply/SKILL.md) | Builds what I approved, has it reviewed, and hands me one pull request |
| [`swe-retro`](swe-retro/SKILL.md) | Looks back at what was merged, and proposes better checks, instructions and skills |

[`swe-eval`](swe-eval/SKILL.md) isn't part of the workflow. It tests it on real projects.

## The flow

```mermaid
flowchart TD
    want(["I say what I want"]) --> swe["swe: chooses the steps"]
    swe -- "clear and safe" --> alone["Pi builds it alone and shows me"]
    swe -- "costly if it's wrong" --> yes{"I say yes to a written issue"}
    swe -- "something is open, or it's big" --> align["swe-align: we settle it, and it is written up"]
    align --> launch{"I say launch"}
    yes --> build
    launch --> build["swe-apply: a builder for each ticket"]
    build --> review["A reviewer from another vendor"]
    review -- "changes" --> build
    review -- "a spec, when all its tickets are in" --> final["Final check of the whole"]
    final -- "fails" --> build
    review -- "a single issue" --> merge{"I review and merge"}
    final -- "passes" --> merge
    alone --> look{"I say merge"}
    look --> next
    merge -- "a single issue" --> next(["The next piece of work"])
    merge -- "a spec" --> retro["swe-retro: I pick what changes"]
    retro --> next
```

Each step has a rule that says whether it runs. I can add or drop a talk or a review.

| Step | It runs |
| --- | --- |
| Talk | When a choice is open that changes what gets built, and I couldn't simply judge it from a first version |
| Review | When a fault would be costly, and neither the checks nor my own look would show it: sign-in, permissions, money, stored or personal data, deleting, things that run at once, names and formats others rely on, major upgrades, or more than about 300 lines of new logic |
| Tickets and a final check | When it is too big for one reviewer, which is about 500 changed lines |
| Retro | After a spec, after about ten smaller changes, or when I ask |

## What I decide

- **Before a build:** a clear small change starts without a question. Everything else waits for my yes, or for my "launch" after a talk.
- **During a build:** it stops for me only when it has to, for example for a question the spec can't answer, a credential, anything live, or a ticket that failed twice.
- **The merge:** always mine. For a small change I say "merge", and Pi merges exactly what it showed me.

## Who does what

These are the defaults. They are named in one file, `~/.config/swe/settings.md`, and I change them there.

| Job | Agent |
| --- | --- |
| Main agent: talks with me, makes small changes, leads a build | Pi, on GPT-6.2 Sol |
| Builder | Claude Code, on Opus 5.6 |
| Reviewer, and stand-in when another agent is out of usage | Codex, on GPT-6.2 Sol |
| Second reviewer | None, until I ask for one |
| Final checker | Antigravity, on Gemini 4 Neon |

Whoever reviews or does the final check comes from a different vendor than every agent that wrote the code.

Pi is always the left pane, one per project. Up to six agents share the right side.

## Where things are

Specs, tickets and reviews are kept outside the project, so nothing in it shows this workflow.

| Folder | What is in it |
| --- | --- |
| `~/agents/workflow/<repo>/` | The record: settings, specs, issues, reviews and retros. It exists only there, unless I give it a private remote |
| `~/agents/worktrees/<repo>/` | The agents' copies of the code |
| `~/agents/references/<repo>/` | Read-only clones of other projects that I want something from. To update, move or delete one, run `chmod -R u+w` on it first |

Tools such as mise should trust `~/agents/worktrees` and not all of `~/agents`, because `references` holds other people's code.

## Install

It needs Herdr or Rex, a git host where I am an admin, and the `handoff` and `multiplex` skills.

```bash
pi install git:github.com/seven7thirty3five5/skills
```

Then run `/skill:swe-setup` in each project. After an update, run `pi update --extensions`, and the setup again in each project.

## What has been tried

- **Worked:** more than forty builds between 2026-12-23 and 2026-12-26, two of them whole projects from an idea to merged code, and three of four SWE-bench Verified tasks. A plain repository on the same machine stood in for the git host.
- **Not tried yet:** GitHub or GitLab, a spec with several tickets since the record moved out of the project, and a look back over ten changes in real use.
- **The limits are first guesses,** such as 300 and 500 lines. About thirty tickets are too few to tune them from.

The reasons behind each decision and the results of every run are in [the long version of this page](https://github.com/seven7thirty3five5/skills/blob/77b146b/skills/software-engineering/README.md), which still uses the old names `swe-explore` and `swe-implement`.

## Credits

The base is Matt Pocock's skills. The way of restating a request and parts of the retro come from Lauren Tan's pstack. It also takes from obra's superpowers, Addy Osmani's agent-skills and factory, gstack, ponytail, Compound Engineering, HumanLayer's research-plan-implement, and OpenAI's Symphony.

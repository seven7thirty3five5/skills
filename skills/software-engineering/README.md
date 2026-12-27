# Software engineering

A workflow that takes a piece of work from a rough idea to merged code. I talk to one coding agent, the main agent. It makes a clear small change by itself. For anything riskier or bigger it starts other agents in terminal panes beside it: one builds, and one from another vendor reviews. Which agents those are is found out on each machine. The skills name none.

> **Status, 2026-12-27:** tried on more than forty live builds, none of them on a real git host yet. See [Why it is built this way](#why-it-is-built-this-way) and [What has been tried](#what-has-been-tried).

## Commands

I start `swe` with what I want, or with nothing to pick up work that stopped. Each command starts the next one, after asking me unless I have already said yes, so `swe` is the only one I have to remember.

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
    swe -- "clear and safe" --> alone["A fresh agent builds it alone and shows me"]
    swe -- "costly if it's wrong" --> yes{"I say yes to a written issue"}
    swe -- "something is open, or it's big" --> align["swe-align: we settle it, and it is written up"]
    align --> launch{"I say launch"}
    yes --> build
    launch --> build["swe-apply: a builder for each ticket"]
    build --> review["A reviewer from another vendor"]
    review -- "changes" --> build
    review -- "a spec, when all its tickets are in" --> final["Final check of the whole"]
    final -- "fails: a fix ticket" --> build
    final -- "fails twice: with the failures shown" --> merge
    review -- "a single issue" --> merge{"I review and merge"}
    final -- "passes" --> merge
    alone --> look{"I look at it"}
    look -- "review" --> build
    look -- "merge" --> next
    merge -- "a single issue" --> next(["The next piece of work"])
    merge -- "a spec" --> retro["swe-retro: I pick what changes"]
    retro --> next
```

Each step has a rule that says whether it runs. I can add or drop a talk or a review, and an issue whose review I dropped goes from the builder straight to me.

| Step | It runs |
| --- | --- |
| Talk | When a choice is open that changes what gets built, and I couldn't simply judge it from a first version |
| Review | When a fault would be costly, and neither the checks nor my own look would show it: sign-in, permissions, money, stored or personal data, deleting, things that run at once, names and formats others rely on, major upgrades, or more than about 300 lines of new logic |
| Tickets and a final check | When it is too big for one reviewer, which is about 500 changed lines without the tests |
| Retro | After a spec, or when I ask. It is offered after about ten smaller changes |

## What I decide

- **Before a build:** a clear small change starts without a question, unless it comes from somebody else's issue. A talk or a review waits for my yes, and what came out of a talk for my "launch".
- **During a build:** it stops for me only when it has to, for example for a question the spec can't answer, a credential, anything live, a ticket on which two builders failed, or one that can't be undone.
- **The merge:** always mine. For a small change I say "merge", and the agent merges exactly what it showed me. Where the host asks for my approval, I approve and merge there.

## Who does what

| Job | Who gets it |
| --- | --- |
| Main agent: talks with me, makes small changes, leads a build | The agent I open |
| Builder | The one I choose |
| Reviewer | One from another vendor, on a model at least as strong as the builder's |
| Second reviewer | None, until I ask for one from a third vendor |
| Final checker | One from another vendor than the builder, the third where there is one |
| Stand-in, when another agent is out of usage | Whichever fits the rule about vendors |

The first setup on a machine looks for the agents there, asks me which to use, learns from each one's own help how it is started, and tries it. The answer is one file, `~/.config/swe/settings.md`, where I change it later. The vendor is whoever makes the model, so one agent that runs several vendors' models can have every job. Where there is only one vendor, the setup asks me whether it may review its own work.

The main agent is always the left pane, one per project. Its agents open on the right, or in tabs of their own when there is no room.

## Where things are

Specs, tickets and reviews are kept outside the project, so nothing that is committed shows this workflow.

| Folder | What is in it |
| --- | --- |
| `~/agents/workflow/<repo>/` | The record: settings, specs, issues, reviews and retros. It exists only there, unless I give it a private remote |
| `~/agents/worktrees/<repo>/` | The agents' copies of the code |
| `~/agents/references/<repo>/` | Read-only clones of other projects that I want something from. To update, move or delete one, run `chmod -R u+w` on it first |

Tools such as mise should trust `~/agents/worktrees` and not all of `~/agents`, because `references` holds other people's code.

## Install

It needs a terminal multiplexer that the `multiplex` skill knows, a git host where I am an admin, and the `handoff` and `multiplex` skills.

Install the skills into the agent I talk to, as [the repository's page](../../README.md#install-my-skills) says or in that agent's own way. The agents it starts need none of them. Then run `swe-setup` in each project, and again after an update.

## Why it is built this way

It started from four conditions, and most decisions follow from them:

- **It works with any vendor's agents.** All it assumes is a terminal multiplexer, where one agent can open a pane and start another, and a git host. No job depends on one vendor's sub-agents, hooks or plan mode, and no skill of the workflow names an agent, a model or an extension.
- **My attention is the scarce thing.** I decide what gets built and what gets merged, and am asked for little in between.
- **I shouldn't have to remember the flow.** Each command knows what comes next.
- **It improves itself,** from what happened in real builds and with my yes.

Numbers marked *(here)* come from my own small tests between 2026-12-23 and 2026-12-27. The others come from papers and other projects' reports, and weren't reproduced.

### The steps

- **One line of steps with a rule for each, not a full, a light and a trivial path.** A path ties together questions that have nothing to do with each other. Five lines about who may delete something need a review and no talk, and a nicer page needs neither. The three paths existed until 25 December. Eight agents that didn't know the design ranked rules like these above them *(here)*.
- **Small work stays with one agent.** Adding a full process to a strong model cut its solve rate from 65.5% to 54.8% at almost three times the cost (Olson's benchmark of superpowers).
- **A clear small change starts without my yes.** I had just asked for it, so the yes decided nothing. The merge still needs my word. A change that comes from somebody else's issue does wait for my yes, because I may not have read it closely.
- **Review only what is risky.** Reviews found one real fault in 20 ordinary changes, and three in 8 risky ones *(here)*. An ordinary mistake is undone by a revert, and the retro counts such repairs to see whether the rule is too loose.
- **Talk only about what I can't judge from a first version.** Showing me one version costs less of my time than asking what I mean by "nicer".
- **A bug goes straight to a builder.** One builder alone fixed four of four planted bugs at the root. Starting a debugger first took more than three times as long for the same fix *(here)*. If the bug can't be brought about, the builder stops and asks, because agents otherwise fixed a guess and reviewers passed it.
- **One change is an issue, and only bigger work is a spec.** A spec costs a final check and a retro. Its tickets are as few as one reviewer can read whole: two tiny tickets took 18 minutes where one agent took 74 seconds *(here)*. The 500 lines are a guess at what a reviewer can read. The builder isn't the limit: one wrote a thousand lines in under six minutes *(here)*.

### The commands

- **Five commands, one for each phase.** Debugging, reviewing, prototyping and writing the spec are steps inside them. Seven agents from three vendors, asked without knowing the design, mostly divided the work the same way *(here)*. Writing the spec was a command of its own, `swe-spec`, until 25 December. Runs with and without it were equally reliable *(here)*, so it went.
- **The commands that do the work begin with the same three tables.** `swe`, `swe-align`, `swe-apply` and `swe-retro` each say what they do with every input (nothing, my words, an issue, or a piece of work in each state it can have), what they need and what happens without it, and every way they can end. The rows are the same and in the same order in all four, and only the answers differ. Before, each said this in its own prose, and I kept finding conditions that one of them had forgotten. A new condition gets a row in all four. `swe-setup` and `swe-eval` aren't given pieces of work, so they stay as they are.
- **`swe` is the one place to start and to resume.** It looks for unfinished work before anything new, so nothing is forgotten or built twice. It works at any moment, with or without text, in a new session or in the middle of a step. Only I type it: no step opens a session on it, because such a session would only open another. A step that needs a request routed does that itself, by the same file. It isn't loaded into every session, which cost other projects tokens for no gain.
- **Instructions, and no script.** Three scripts, 1,600 lines, kept the record, opened the panes and looked for what a test run had left, until 27 December. Plain instructions, no longer than before, did as well in simulated builds, four of each. They did slightly better in small tasks, 24 of 24 against 22, and in finding planted leftovers, 84 of 84 against 83 *(here)*. A fourth woke the main agent when another had stopped. The multiplexer's own command does that now.
- **My words are passed on unchanged,** with the agent's own reading marked as its own, because a rewritten request drifts.
- **Every command starts the next in a fresh session.** The old conversation costs tokens on every request, and what matters is in the record. It doesn't leave the command typed for me to press Enter, because not every multiplexer can do that and I have already said yes.

### The agents

- **The reviewer comes from another vendor.** This is my rule, since working across vendors is the point. The evidence is mixed: one study found more planted errors that way, another saw correct work made worse. So a builder may decline a finding, and there are two reviews at most, because accuracy hardly rises after the second.
- **One reviewer, and a second on request.** Of seven faults in risky changes one reviewer found five, and two from different vendors all seven. On small changes one was enough *(here)*.
- **A finding has to matter.** Told to report everything, reviewers used up both rounds on cases nobody would meet *(here)*. The rest is passed on to me as notes.
- **Any agent can have any job, and the setup finds out how.** Until 27 December the settings' template named four agents with their start commands, because they had been tried. But machines differ in what they have, and new agents come out all the time. So the template is empty now, and the setup reads each agent's help and tries it as a build would use it. No agents were compared for any job. One benchmark saw no loss outside a vendor's own agent: Opus 5.5 solved 63.6% in Pi and 58.6% in Claude Code (Vals AI).
- **In a build the main agent only leads, and writes no code.** It reads its whole conversation again after every wait, so that has to stay small. It keeps nothing in memory and reads the record instead, so a crash loses nothing, and a fresh session takes over after every third ticket.
- **It waits in the background where it can, and nothing types into its pane.** Reports typed by agents, and lines typed by a script, went out together with what I had half written *(here)*. With a tool that runs a command in the background and wakes it, I can talk to it all along. Without one it waits in its turn, and to say something I interrupt it first. An agent that doesn't tell the multiplexer its state is looked at every two minutes instead. After its own usage limit I have to tell it to go on.
- **It hears of my review or merge from the host,** where the host has a command for that, so I don't have to say it twice. What it hears only tells it to look at the pull request.
- **Only the `multiplex` skill knows any multiplexer.** The others say in words what should happen in a pane, so another multiplexer is one more section there.
- **A fresh builder for each ticket, three agents at work at most, and only on separate code.** On tasks that conflict, agents side by side passed 16% and one after the other 54% (ParallACT). Two to four did best in another study, and eight did worse (CAID).
- **Live sessions in panes, not one-shot runs.** I can watch them and type into them, and a builder answers its review with what it knows intact.
- **One main agent and one build per project.** With two, I had to know which one a sentence of mine was for.
- **Agents and models are named only in the machine's settings,** so that changing a plan or a vendor is one edit. It was a table in every project at first.

### Quality

- **On trial: a fresh reader for each spec.** Before I say "launch", an agent that knows only the text says what a builder would still have to ask. I get what is left in one round, never a second. The idea is [superpowers'](https://github.com/obra/superpowers), and the proof is thin: one clear catch there, and an earlier, more general reviewer that brought nothing. It goes again unless `swe-eval` shows that it saves builds from stopping or going wrong. Tried on three finished specs, it found questions their builders had guessed at, but not what stopped the one build that did stop, because that showed only in the code *(here)*.
- **A test has to be seen failing without the change.** The builder writes one test at a time and sees it fail, never all of them up front, which tests what was only imagined. Test-first as a fixed ritual showed no gain in gstack's 183 fixes, so what counts is the proof. The reviewer checks that the tests could fail.
- **A final check of the whole spec.** Each review sees only one ticket. The check counts only for the exact code it ran on, so it runs again when the default branch moves. After two failures I get the branch as it is, so that it doesn't go round for ever.
- **What wasn't run is said, not passed.** A reviewer answers `unverified`, and that waits for me.
- **One merge per spec, always by me.** Merging every ticket would interrupt me each time and make the others queue. Where the host's plan has merge rules, the pull request comes from an account of the agents' own, because a host can't require my approval of my own.
- **Accepted risk:** agents run on my machine in their automatic mode and could reach my own login. The rules stop accidents, not an agent that goes looking. A container or a separate user on the machine would, and I haven't set one up.

### The record

- **State is in files, never in a session.** No multiplexer can tell a restarted session what was approved. Decisions in a talk are saved as I make them, too.
- **Files, not GitHub issues.** Every agent can read them without a login, and my plans don't become public. The first version offered both, and its GitHub half was longer and never ran. What I give up is answering from GitHub, and others following the work.
- **Outside the project.** Committed, a spec would differ on every branch. Ignored by git inside the project, npm and pnpm would have published it *(here)*, and deleting the project would lose it.
- **Three states that say whose move it is:** `draft`, `ready-for-agent` and `needs-a-human`. Then a piece is `closed` or `dropped`. There is no state for "being built", because after a crash it would be wrong. The build notes show that.
- **The project gets only what serves everybody:** `AGENTS.md`, `GLOSSARY.md`, lasting decisions in `docs/adr/`, and where they are missing a check script, a CI workflow and `CODEOWNERS`. A project with its own ways keeps them.
- **Clones of other projects are outside mine and read-only.** Inside, an agent obeyed the instructions it found in them *(here)*. A feature is taken over only where the licence allows it.

### The retro

- **It proposes, and I pick.** Agents that edited their own setup foresaw only 11% of what they broke (AHE), and untested skills written by models did worse than none (SkillsBench).
- **It prefers a check to more text,** and removing something to adding it.
- **It also covers small changes,** and is offered after about ten of them. Most work has no review, and a later repair is the only sign that one was missing.

## What has been tried

- **Worked:** more than forty builds between 2026-12-23 and 2026-12-27, two of them whole projects from an idea to merged code, and three of four SWE-bench Verified tasks. Pi or Claude Code led them, and Claude Code, Codex and Antigravity had the other jobs. A plain repository on the same machine stood in for the git host. The last four ran without the workflow's scripts, three in one multiplexer and one in another, where the wait has become a shorter command since, tried only in short runs. The same goes for waiting in the background, tried with a stand-in for the tool that does it, and for the spec's reader, run once in a real talk.
- **Worked with agents that no skill can know:** two made-up ones, each with a command, flags and rules of its own. One of them takes no prompt when it starts, shows no state and has no list of its sessions. The setup found that out from their help and its trials, asked me twice, and a change with a review then went from a sentence to merged code. On a machine with one vendor, the build started nothing until I allowed that vendor to review its own work. For the real agents, a setup led by Pi found start commands much like those that had been tried for days before.
- **Rehearsed, not built:** more than a hundred inputs to `swe`, `swe-align`, `swe-apply` and `swe-retro`, on a practice record with a stand-in for GitHub. Fresh agents said what they would do with each, and in ten cases also wrote the record. The first rounds found an approved spec that would have been built without my new words, and a stranger's issue that could have started without my yes. The last six corrections were only read, not rehearsed again.
- **Not tried yet:** GitHub or GitLab, any other real agent, hearing of a merge from the host, a wait for an agent's usage to come back, and a look back over ten changes in real use.
- **The limits are first guesses,** and only a retro should change them: 300 and 500 lines, four questions at a time, two failed builders, two final checks, three merged tickets for each main session, ten quiet minutes, ten changes before a retro. About thirty tickets are too few to tune them from.

The full evidence and the results of every run are in [the long version of this page](https://github.com/seven7thirty3five5/skills/blob/77b146b/skills/software-engineering/README.md), which still uses the old names `swe-explore` and `swe-implement`.

## Credits

The base is Matt Pocock's skills. The way of restating a request and parts of the retro come from Lauren Tan's pstack. It also takes from obra's superpowers, Addy Osmani's agent-skills and factory, gstack, ponytail, Compound Engineering, HumanLayer's research-plan-implement, and OpenAI's Symphony.

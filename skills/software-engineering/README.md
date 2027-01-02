# Software engineering

This workflow takes work from a rough idea to merged code. I talk to one coding agent, the main agent. It makes a clear small change by itself. For riskier or bigger work, it starts other agents in terminal panes next to it. One agent builds, and an agent from another vendor reviews. The setup finds out which agents a machine has. The skills name none.

> **Status, 2026-12-27:** more than forty live builds ran with this workflow. None of them used a real git host. See [Why it is built this way](#why-it-is-built-this-way) and [What has been tried](#what-has-been-tried).

## Commands

I type `/swe` with what I want. If I type it alone, it continues work that stopped. Each command offers what follows. I decide before a new main session opens. For everything else, such as new work or the end of a build, I type `/swe` with my words. So I have to remember only `/swe`.

| Command | What it does |
| --- | --- |
| [`swe`](swe/SKILL.md) | Looks for unfinished work first. Then it says what will be true when my request is done, chooses the steps, and starts them |
| [`swe-setup`](swe-setup/SKILL.md) | Prepares a project, once: the check command, the agents, the git host. I run it again after an update |
| [`swe-align`](swe-align/SKILL.md) | Decides with me what to build. Then it writes a spec, and splits it into tickets if it is big |
| [`swe-apply`](swe-apply/SKILL.md) | Builds what I approved, gets it reviewed, and gives me one pull request |
| [`swe-retro`](swe-retro/SKILL.md) | Reflects with me, with or without a merge, and proposes improvements |

[`swe-eval`](swe-eval/SKILL.md) is not part of the workflow. It tests the workflow on real projects.

## Words

The skills use one word for one thing. These are the words that a new reader needs:

| Word | Meaning |
| --- | --- |
| Main agent | The agent that I talk to. During a build it also starts the other agents |
| Pane | One terminal in a terminal multiplexer, the program that shows several terminals side by side |
| Worktree | A second folder of the same repository, with its own branch. Each agent that has to change code or test it works in one |
| Spec | A change, written down so that a reviewer can check the result against it. Each has a number and a folder |
| Ticket | One part of a spec that is too big for one reviewer. It has its own builder and review |
| Small change | A change that one agent makes alone. It has no spec |
| Draft | A spec that I did not approve yet |
| Issue | Only an issue on the git host or in another tracker |
| Workflow folder | `~/agents/workflow/<repo>/`, with a project's settings and specs |
| Progress file | `PROGRESS.md`, in which the main agent keeps how far a build is |
| Review file | `review.md`, in which the builder and the reviewer write to each other |
| Talk | The conversation in `swe-align` in which I decide what to build |
| Launch | The word that I say to approve what a talk wrote, and to start its build |
| Finding | A fault that a reviewer wants fixed |
| Hand-over | The step in which I get the finished branch as a pull request |
| Wipe | Stop a build, and delete its panes, worktrees and branches |
| Vendor | The company that makes the model |

## The flow

```mermaid
flowchart TD
    want(["I say what I want"]) --> swe["swe: chooses the steps"]
    swe -- "clear and safe" --> alone["A new agent builds it alone and shows me"]
    swe -- "a fault would cost much" --> yes{"I say yes to a written spec"}
    swe -- "a decision is open, or it is big" --> align["swe-align: I decide, and it writes the result down"]
    align --> launch{"I say launch"}
    yes --> build
    launch --> build["swe-apply: a builder for each ticket"]
    build --> review["A reviewer from another vendor"]
    review -- "changes" --> build
    review -- "with tickets, when all are merged" --> final["Final check of the whole"]
    final -- "fails: a fix ticket" --> build
    final -- "fails twice: with the failures shown" --> merge
    review -- "without tickets" --> merge{"I review and merge"}
    final -- "passes" --> merge
    alone --> look{"I look at it"}
    look -- "review" --> build
    look -- "merge" --> offer{"After cleanup"}
    merge --> offer
    offer -- "Skip" --> done(["Stop"])
    offer -- "Start retro" --> retro["swe-retro: we reflect"]
    retro -- "I am done" --> next(["Recommend next work"])
```

Each step has a rule that says whether it runs. `swe` applies the rules, and I can change the result. I can add or remove a talk or a review. If I refuse the review of a spec without tickets, the builder's work comes directly to me.

| Step | It runs |
| --- | --- |
| Talk | When an open choice changes what gets built, and I could not simply judge it from a first version |
| Review | When a fault would cost much, and neither the checks nor my own look would show it. Examples: sign-in, permissions, money, stored or personal data, deletion, and things that run at once. More examples: names and formats that others use, major upgrades, and more than about 300 lines of new logic |
| Tickets and a final check | When the change is too big for one reviewer. That is more than about 500 changed lines without the tests |
| Retro | On request. Each merge gets one offer. At ten merged changes, the next accepted retro covers the whole interval |

## What I decide

- **Before a build:** I agree to each handoff once, even for small work. After a talk, “launch” approves the displayed permissions and starts that build.
- **During a build:** it stops for me only when it must. Examples are a question that the spec does not answer, a credential, or extra access outside the agreement. It also stops for a ticket on which two builders failed, and for one that nobody can undo.
- **Review:** the pull request explains the agreement, changes and verification for each criterion. Chat gives me the link, gaps and decisions.
- **The merge:** always my decision. For a small change I say "merge", and the agent merges exactly what it showed me. If the host asks for my approval, I approve and merge there.

## Who does what

| Job | Who gets it |
| --- | --- |
| Main agent: talks with me, makes small changes, leads a build | The agent that I open |
| Builder | The agent that I choose |
| Reviewer | An agent from another vendor, with a model at least as strong as the builder's |
| Second reviewer | None, until I ask for one from a third vendor |
| Final checker | An agent from another vendor than the builder. If there is a third vendor, it comes from there |
| Backup agent, when another agent has no usage left | Any agent that fits the rule about vendors |

The first setup looks for the agents on the machine and asks me which ones to use. It reads each agent's own help to learn how to start it, and then tries it. It writes the result into the project's `settings.toml`, which I can change later. The setup of the next project proposes the same agents. One agent that runs models from several vendors can have every job. If there is only one vendor, the setup asks me whether that vendor may review its own work.

The main agent always has the left pane, and each project has one. Its agents open on the right, one above the other, so that their status lines stay readable. If there is no room, they open in tabs of their own.

## Where things are

Specs, tickets and reviews are outside the project, so no commit in the project shows this workflow.

| Folder | What is in it |
| --- | --- |
| `~/agents/workflow/<repo>/` | The workflow folder: settings, specs, reviews and retros. There is no other copy, unless I give it a private remote |
| `~/agents/worktrees/<repo>/` | The worktrees of the agents |
| `~/agents/references/<repo>/` | Read-only clones of other projects from which I want something. Before I update, move or delete one, I run `chmod -R u+w` on it |

A worktree holds only the project's code. Everything else that has to last has one place in the workflow folder:

    ~/agents/workflow/<repo>/
    ├── settings.toml
    ├── rules/                       what every command follows: the rules for this folder, what comes next, the templates
    ├── open/
    │   ├── 007-csv-export/          a spec with tickets
    │   │   ├── spec.md
    │   │   ├── PROGRESS.md          how far the build is. Only the main agent writes it
    │   │   ├── review.md            the review of the whole
    │   │   └── 01-export-button/
    │   │       ├── ticket.md
    │   │       └── review.md        the builder and the reviewer, in turns
    │   └── 008-keep-header-row/     a spec without tickets
    │       ├── spec.md
    │       ├── PROGRESS.md
    │       └── review.md
    ├── closed/                      the same folders, when the work is done or dropped
    └── retros/                      retros over more than one spec

If there is something to put in them, a spec also has `research/`, `evidence/` and `retro.md`.

[`TRACKER.md`](swe-setup/references/TRACKER.md) has the whole list and the rules. What does not have to last, agents say in their panes.

Tools such as mise should trust `~/agents/worktrees` and not all of `~/agents`, because `references` holds other people's code.

**Numbers.** Each project counts its specs, and never uses a number again. `7` is a spec, `7/02` is its second ticket, and `#123` is an issue or a pull request on the git host.

## Install

The workflow needs a terminal multiplexer that the `multiplex` skill knows, a git host where I am an admin, and the `handoff` and `multiplex` skills.

Install the skills into the agent that I talk to. [The repository's page](../../README.md#install-my-skills) says how, or use that agent's own way. The agents that it starts need none of the skills. Run `swe-setup` in each participating project. After installing these skills, use `/swe-setup update the rules` in existing projects between builds. The router and phase commands require matching rules.

## Why it is built this way

It started from four conditions. Most decisions follow from them:

- **It works with the agents of any vendor.** It assumes only a git host and a terminal multiplexer, in which one agent can open a pane and start another agent. No job depends on one vendor's sub-agents, hooks or plan mode. No skill of the workflow names an agent, a model or an extension.
- **My attention is limited.** I decide what gets built and what gets merged. The workflow asks me for little between these two.
- **I should not have to remember the flow.** The agent recommends the next step. I decide when to start.
- **It improves itself,** from what happened in real builds and with my yes.

Numbers with *(here)* come from my own small tests between 2026-12-23 and 2026-12-27. The other numbers come from papers and from other projects' reports. I did not reproduce them.

### The steps

- **One line of steps with a rule for each step, and not three paths (full, light and trivial).** A path connects questions that have nothing to do with each other. Five lines about who may delete something need a review and no talk. A nicer page needs neither. The three paths existed until 25 December. Eight agents that did not know the design ranked rules like these above the paths *(here)*.
- **Small work stays with one agent.** A full process around a strong model reduced its solve rate from 65.5% to 54.8%, at almost three times the cost (Olson's benchmark of superpowers).
- **Only risky changes get a review.** Reviews found one real fault in 20 ordinary changes, and three in 8 risky ones *(here)*. A revert undoes an ordinary mistake. The retro counts such fixes, to show whether the rule is too loose.
- **A talk covers only what I cannot judge from a first version.** One version costs less of my time than a question about what I mean by "nicer".
- **A bug goes directly to a builder.** One builder alone fixed the cause of four out of four planted bugs. With a debugger first, the same fix took more than three times as long *(here)*. If the builder cannot reproduce the bug, it stops and asks. Without that rule, agents fixed a guess, and reviewers passed it.
- **Every written change is a spec, and only a big one gets tickets.** Tickets cost a final check. There are as few as one reviewer can read whole. Two very small tickets took 18 minutes, and one agent did the same in 74 seconds *(here)*. The 500 lines are a guess about what a reviewer can read. The builder is not the limit: one wrote a thousand lines in less than six minutes *(here)*.

### The commands

- **Five commands, one for each phase.** Debugging, review, prototypes and the writing of the spec are steps inside them. Seven agents from three vendors, which did not know the design, mostly divided the work the same way *(here)*. Until 25 December, a separate command, `swe-spec`, wrote the spec. Runs with it and without it were equally reliable *(here)*, so I removed it.
- **Only `swe` works out what I mean.** The other commands take only the work that is meant for them: a draft, an approved spec, a merged spec. For everything else they change nothing, and give me the `/swe` line to type. For one day, all four working commands had the same three tables for every possible input. That made each of them longer by about a thousand words, for inputs that I hardly ever give them. The cost is that I sometimes type one more line.
- **Only `rules/next.md` knows the order of the commands.** No command names the one that follows it. Each saves its result and uses that file to offer what follows. `swe` reads the same file to continue work that stopped, so the normal way and the way after a crash cannot differ. A change of the flow is a change of one file.
- **A skill reads only its own files, and the project's rules.** Before, the other commands read pages inside `swe` in 14 places. Whoever changed `swe` could break them. What several commands need is in the project's `rules/` now. Those are copies, so each project needs an update after such a change. `swe` sees that a copy is old by the line `Rules version:` in `tracker.md`, and gives me the line to type. Whoever changes a file that the setup copies has to raise that number there and in step 1 of `swe`. The rule for reviews is there, in `swe`, and with the agent that works alone, because small work also runs in a project without a setup.
- **`swe` is the one place to start and to continue.** It looks for unfinished work before anything new, so nobody forgets work or does it twice. It works at any moment, with or without text, in a new session or in the middle of a step. Only I type it. No step starts a session with it, because such a session would only start another one. Agents do not load `swe` in every session, because that cost other projects tokens and gained nothing.
- **Instructions, and no script.** Until 27 December, three scripts with 1,600 lines wrote the workflow folder, opened the panes, and looked for what a test run left behind. Plain instructions of the same length did as well in simulated builds, four of each. They did slightly better in small tasks, 24 of 24 against 22. They also found slightly more planted leftovers, 84 of 84 against 83 *(here)*. A fourth script woke the main agent when another agent stopped. The multiplexer's own command does that now.
- **Simplified Technical English.** On 27 December I read the skills for the first time and could not follow them. The sentences were long, and one thing had several names. All skills now follow [a skill for that standard](https://github.com/danyuchn/asd-ste100-skill): short sentences, one instruction in each, and one word for one thing. Its checker finds long sentences and semicolons. It does not find a rule that a rewrite lost, so somebody has to compare the old and the new text.
- **My words stay unchanged.** The agent marks its own reading as its own, because the meaning of a request changes a little with every rewrite.
- **A handoff replaces my main session.** The agent asks before it calls `handoff`, even for an idle pane. Starting a worker for approved work is different. It leaves my session in place.

### The agents

- **The reviewer comes from another vendor.** This is my rule, because the workflow should work across vendors. The evidence is mixed. One study found more planted errors that way. In another, good work became worse. So a builder may decline a finding. There are two reviews at most, because accuracy hardly rises after the second.
- **One reviewer, and a second one on request.** One reviewer found five of seven faults in risky changes. Two from different vendors found all seven. For small changes one was enough *(here)*.
- **A finding has to matter.** When reviewers had to report everything, they used both reviews for cases that nobody would meet *(here)*. They give me the rest as notes.
- **Any agent can have any job, and the setup finds out how.** Until 27 December, the settings template named four agents with their start commands, because I had tried those four. But each machine has other agents, and new ones appear all the time. So the template is empty now. The setup reads each agent's help, and tries the agent as a build would use it. I compared no agents for any job. One benchmark saw no loss outside a vendor's own agent: Opus 5.5 solved 63.6% in Pi and 58.6% in Claude Code (Vals AI).
- **In a build, the main agent only leads, and writes no code.** It reads its whole conversation again after every wait, so the conversation has to stay small. It reads the workflow folder and relies on nothing that it remembers, so a crash loses nothing. The same session continues while it can safely lead the build.
- **It waits in the background if it can, and nothing types into its pane.** Reports from agents and lines from a script were sent together with my own half-written text *(here)*. If the main agent has a tool that runs a command in the background and wakes it, I can talk to it during the wait. Without such a tool it waits in its turn, and I interrupt it before I say something. If an agent does not show its state to the multiplexer, the main agent looks at it every two minutes. After its own usage limit, I have to tell the main agent to continue.
- **The host tells it about my review or merge,** if the host has a command for that. Then I do not have to say it twice. The message only tells the main agent to look at the pull request.
- **Only the `multiplex` skill knows a multiplexer.** The other skills say in words what should happen in a pane. So support for another multiplexer is one more section in that skill.
- **A new builder for each ticket, at most three agents at work, and only on separate code.** On tasks that conflict, agents side by side passed 16%, and agents one after the other passed 54% (ParallACT). In another study two to four agents did best, and eight did worse (CAID).
- **Live sessions in panes, and not commands that print one answer.** I can watch the agents and type to them. A builder still knows its work when it answers its review.
- **One main agent and one build for each project.** With two, I had to know which of them should hear what I said.
- **Only the project's `settings.toml` names agents and models.** For a while, one file did this for the whole machine. I prefer one file for each project, with everything in it. The cost is that a new plan or vendor is one edit in each project. The file is TOML, because it is data. A start command stands there exactly as it is typed. Everything that this workflow keeps on a machine is under `~/agents`.

### Quality

- **On trial: a spec reader for each spec with tickets.** Before I say "launch", an agent that knows only the text says what a builder would still have to ask. I get the open questions once, and never a second time. The idea comes from [superpowers](https://github.com/obra/superpowers), and the evidence is thin. There, it made one clear catch, and an earlier, more general reviewer brought nothing. I will remove it unless `swe-eval` shows that it prevents stopped or wrong builds. I tried it on three finished specs. It found questions at which their builders had guessed. It did not find what stopped the one build that did stop, because only the code showed that *(here)*.
- **A test has to fail without the change.** The builder writes one test at a time and sees it fail. It never writes all of them first, because that tests what it only imagined. Test-first as a fixed ritual showed no gain in 183 fixes of gstack, so only the proof counts. The reviewer checks that the tests can fail.
- **A final check of the whole spec.** Each review sees only one ticket. The final checker runs the same check command as the builders and CI, and verifies the spec's acceptance criteria. After a rebase with a conflict, a new final checker reviews the result. After a clean rebase, rerun the check command and the spec's Verify steps without another final review. After two failures I get the branch as it is, so that the loop ends.
- **The agents say what they did not run.** A reviewer then answers `unverified`, and that waits for me.
- **One merge for each spec, always by me.** A merge for every ticket would interrupt me each time, and the other tickets would wait. Agents open the pull request with my login, and only their instructions stop them from merging. The host cannot require my approval, because nobody can approve their own pull request.
- **Accepted risk:** agents run on my machine in their automatic mode, and could reach my own login. The rules stop accidents. They do not stop an agent that looks for a way. A container or a separate user on the machine would do that, and I did not set one up.

### The workflow folder

- **The state is in files, never in a session.** No multiplexer can tell a restarted session what I approved. A talk also saves each decision as I make it.
- **Files, and not GitHub issues.** Every agent can read files without a login, and my plans stay private. The first version offered both, and its GitHub half was longer and never ran. The cost is that I cannot answer from GitHub, and others cannot follow the work.
- **Outside the project.** A committed spec would differ on every branch. If git ignored it inside the project, npm and pnpm would publish it *(here)*, and it would go when somebody deletes the project.
- **No workflow file in a worktree.** Everything that has to last goes straight to its place in the workflow folder, written by the agent that it comes from. Everything else is said in the pane. Until 2026-12-27, each agent worked on copies in its worktree, because I assumed that it could not reach further. The agents that I tried can. Some need an option for one more folder, which the setup finds. Agents could now change each other's files. So only the main agent saves, and it undoes what was not an agent's to change.
- **Three states that say who acts next:** `draft`, `ready-for-agent` and `needs-a-human`. A finished spec is `closed` or `dropped`. There is no state for "somebody builds this now", because it would be wrong after a crash. The progress file shows it.
- **A worktree only for work that changes or tests code.** A researcher, a code reader and a spec reader only read, so they work in the main folder. A debugger and a prototyper get a worktree. Until 2026-12-27, every helper got one, and each had to be prepared and removed for nothing. The cost is that only the instructions keep a reader from changing my files. So the main agent compares `git status` before and after.
- **Few files, and the same ones for every spec.** Until 2026-12-27, a build could leave more than ten kinds of file, and a small change had other files than a big one. I could not find my way in them. Now there is the spec, the progress file in capitals, and one review file in which the builder and the reviewer take turns. Tickets are the only difference. The cost is that two agents write in one file. So the main agent compares it with the last save after each turn.
- **The project gets only what helps everybody:** `AGENTS.md`, `GLOSSARY.md`, and lasting decisions in `docs/adr/`. If they are missing, it also gets a check script and a CI workflow. A project that has its own ways keeps them.
- **Clones of other projects are outside mine and read-only.** Inside, an agent obeyed the instructions that it found in them *(here)*. The workflow takes over a feature only if the licence allows it.

For changes to the checkpoints, run `python3 skills/software-engineering/swe-eval/scripts/check_checkpoints.py` from this repository's root. Then use the [offline rehearsals](swe-eval/references/CASES.md#offline-checkpoint-rehearsals).

### The retro

- **It proposes, and I pick.** Agents that changed their own setup foresaw only 11% of what they broke (AHE). Untested skills that models wrote did worse than no skills (SkillsBench).
- **It prefers a check to more text,** and it prefers to remove something.
- **What I accept for one project becomes one spec.** Until 2026-12-27, each accepted change was a build of its own, also a change of one line. The cost is that a revert takes all of them back. A change that I may want to undo alone gets its own spec.
- **A change to these skills has to help every project.** In the build of 2026-12-27, the only proposal was a rule about file permissions for the page on writing specs. It came from one project, and it would have cost every other project tokens. Now such a rule goes into that project.
- **Small changes count too.** A quiet build can still leave me with feedback. Skip ends the conversation. Skips and individual retros do not reset periodic coverage. Count my changes and the workflow's, not commits or outside contributions.
- **I decide when we finish.** The agent asks what I noticed before proposing changes. Unrelated ideas stay in conversation unless I ask to save them. Approved retro improvements precede ordinary queued specs, not urgent or unfinished work.
- **These skills can change by direct pull request.** Developing them does not require setting up this workflow on the skills repository.

## What has been tried

- **Worked with one router and `rules/next.md`:** one spec in the night of 2026-12-27, from the first sentence to the retro. It got a third ticket from the first final check. Each command opened the next session, and after my "launch" nothing asked me whether to continue. The build moved to a new session after three tickets. The second final check failed too, so the build stopped and showed me why. After I accepted that, a rebase without a conflict needed no other final check. The retro put two changes into one spec. Old rules stopped `swe`, and the update replaced them. Before that, two agents went through 56 inputs, and one through 11 more.
- **Worked with the few files:** three builds in the evening of 2026-12-27, one after the other. The first was a build without tickets that had stopped, with a fault that I had put into it. The reviewer found the fault, another builder fixed it, and the second review passed, all in one `review.md`. The second had two tickets. The default branch moved with a conflict, so a rebase, its review and the final check went into one file too. The third was a small change of a text, and all its agents started from `settings.toml`. I had filled in that file by hand.
- **Worked:** more than forty builds between 2026-12-23 and 2026-12-27. Two of them were whole projects, from an idea to merged code. Three of four SWE-bench Verified tasks also passed. Pi or Claude Code led the builds, and Claude Code, Codex and Antigravity had the other jobs. A plain repository on the same machine took the place of the git host. The last four builds ran without the workflow's scripts, three in one multiplexer and one in another. In the second one, the wait is a shorter command now, which ran only in short tests. The wait in the background ran only with a replacement for the real tool. The spec reader ran once in a real talk.
- **Worked with agents that no skill can know:** two invented ones, each with its own command, flags and rules. One of them takes no prompt when it starts, shows no state, and has no list of its sessions. The setup learned that from their help and its trials, and asked me twice. Then a change with a review went from one sentence to merged code. On a machine with one vendor, the build started nothing until I allowed that vendor to review its own work. For the real agents, Pi led one setup. It found start commands much like those that I had used for days.
- **Worked without a workflow file in a worktree:** an earlier build of 2026-12-27, and the first one with the text in Simplified Technical English. It was a spec with two tickets, from the start of the build to the retro. The builder, the reviewer and the final checker each wrote straight into the workflow folder, and no worktree held a file of the workflow. A researcher did the same, and a spec reader gave its questions on its screen. A reviewer that was not allowed to write there showed its verdict on its screen. Later, two researchers worked in a main folder with unsaved changes. Both measured what they had to, and left the folder as it was.
- **Rehearsed, not built:** more than a hundred inputs to the four working commands, on a practice folder with a replacement for GitHub. New agents said what they would do with each input. In ten cases they also wrote the files. The first rounds found an approved spec that would start without my new words. They also found another person's issue that could start without my yes. After the rewrite in Simplified Technical English, new agents went through 64 inputs again, and each ended as intended.
- **Not tried yet:**
  - Claude Code as a builder with the workflow folder opened to it. It asks whether to trust that folder, in every new session. The setup now finds this question and tells me how the answer lasts
  - GitHub or GitLab. The setup of both changed on 2026-12-27
  - agents that stack the panes of their helpers without being told by me
  - any other real agent
  - a message from the host about a merge
  - a wait until an agent has usage again
  - a general retro over ten real changes.
- **The limits are first guesses,** and only a retro should change them. They are 300 and 500 lines, four questions at a time, two failed builders, and two final checks. The others are ten quiet minutes and ten merged changes before a periodic retro. About thirty tickets are not enough to tune them.

[The long version of this page](https://github.com/seven7thirty3five5/skills/blob/77b146b/skills/software-engineering/README.md) has the full evidence and the results of every run. It still uses the old names `swe-explore` and `swe-implement`.

## TODO

- A second GitHub account for the agents, so that GitHub itself requires my approval before a merge.

## Credits

The base is Matt Pocock's skills. The way to restate a request and parts of the retro come from Lauren Tan's pstack. Other ideas come from obra's superpowers, Addy Osmani's agent-skills and factory, gstack, ponytail, Compound Engineering, HumanLayer's research-plan-implement, and OpenAI's Symphony.

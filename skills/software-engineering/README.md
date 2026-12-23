# Software engineering

A workflow that takes a piece of work from a rough idea to merged code, then improves itself from what happened. I talk to one agent, [Pi](https://pi.dev). Pi starts other vendors' coding agents in terminal tabs beside it, and they do the building and the reviewing.

> **Status, 2026-12-23: these skills were rewritten today, and none has run a real build yet.** See [What is not proven yet](#what-is-not-proven-yet).

| Command | I run it when | It ends with |
| --- | --- | --- |
| `prepare-repo` | Once per project | A settings file: where specs and tickets are kept, the check command, and which agent does which job |
| `explore` | I have an idea, a bug or an issue that still needs deciding | Decisions made in conversation, ready to write down |
| `to-spec` | The exploring is done | A spec with its tickets, and my word to launch |
| `implement` | A spec is launched, or one issue already says what done means | One reviewed branch for me to merge |
| `retro` | I have merged it | Proposed changes to checks, instructions and skills, which I pick from |

It assumes one thing: my agents run in a terminal multiplexer, so one agent can open a tab and start another. Today that is Herdr and Rex. Nothing else is assumed. No job depends on one vendor's sub-agents, hooks or plan mode, and any vendor's agent can do any job except the main agent's, which stays Pi. That is the reason to use this instead of one vendor's desktop app.

## Three ways to do a piece of work

- **Full.** Decisions are still open. I run `explore`, then `to-spec`, and the rest follows.
- **A single issue.** One issue already says what done means. I run `implement` on it. If it turns out to need decisions, the build ends and sends me to `explore`.
- **No workflow.** A typo, a docs fix, a dependency bump. I ask an agent for the change and review what comes back. Process costs more than it returns on easy work (see [Decisions](#decisions)).

I choose by the command I run. Nothing chooses for me.

## Words used here

| Word | What it means |
| --- | --- |
| Spec | What will be built, and how I will know it works |
| Ticket | One slice of a spec: an hour or two of work, built by one agent |
| Single issue | One piece of work that needs no spec |
| The record | Where specs, tickets, notes and reviews are kept: GitHub, or files in the project |
| Main agent | The agent I talk to, which is Pi |
| Orchestrator | The main agent while it runs `implement`. It starts and follows the other agents and writes no code |
| Builder, reviewer, final checker | The three jobs other agents do |
| Verdict | A reviewer's result: `pass` or `changes` |
| The spec's branch | The branch that finished tickets are merged into. I merge it into the default branch |
| Check command | The one command that runs everything a change must pass |
| Build notes | The orchestrator's notes in the record. A new session reads them and carries on |

## The flow

```mermaid
flowchart TD
    setup["prepare-repo, once per project: GitHub or local, the check command, the agents"] --> idea
    idea(["An idea, a bug or an issue"]) --> pick{"Which command I run"}
    pick -- "none: I just ask an agent" --> plain(["A small change, no workflow"])
    pick -- "explore" --> explore["explore: Pi questions me, researches, prototypes"]
    pick -- "implement, on a single issue" --> build
    explore --> tospec["to-spec: Pi writes the spec and its tickets"]
    tospec --> launch{"I say launch"}
    launch -- "edit" --> tospec
    launch -- "launch: the next tab opens by itself" --> build["implement: Pi orchestrates"]
    build --> ticket["Builder: one ticket, one worktree, one branch"]
    ticket --> review["Reviewer from another vendor, two reviews at most"]
    review -- "changes" --> ticket
    review -- "something only I can decide" --> wait{"I answer"}
    wait --> ticket
    review -- "pass" --> merged["The orchestrator merges it into the spec's branch"]
    review -- "pass, on a single issue" --> merge
    merged -- "the spec's branch fails its checks: a fix ticket" --> ticket
    merged --> more{"Tickets left?"}
    more -- "yes" --> ticket
    more -- "no" --> final["Final check by a third vendor: every acceptance criterion run, the whole change read"]
    final -- "fails: fix tickets, then a fresh final check" --> ticket
    final -- "fails twice: handed over with the failures shown" --> merge
    final -- "passes" --> merge{"I review and merge"}
    merge -- "I ask for changes" --> ticket
    merge -- "merged, after a spec" --> retro["retro: scores the last one, proposes changes"]
    retro --> choose{"I pick"}
    choose -- "each accepted change" --> issue["An issue, which I build with implement"]
```

## Who does what

`prepare-repo` writes one settings file in the project, `.scratch/workflow.md`. It is the only place that names an agent, its command or its model. To change who does what, I edit that file. These are the defaults:

| Job | Agent | Vendor |
| --- | --- | --- |
| Main agent and orchestrator | Pi, on GPT-6.2 Sol | OpenAI, for its model |
| Builder | Claude Code, on Opus 5.6 | Anthropic |
| Reviewer | Antigravity, on Gemini 4 Neon | Google |
| Final checker, and stand-in when another agent is out of usage | Codex, on GPT-6.2 Sol | OpenAI |

Three rules decide who may do a job:

1. A reviewer and the final checker come from a different vendor than every agent that wrote the code they check.
2. The session that wrote a spec doesn't build it, and a session that reviews did neither.
3. At most two vendors build any one spec, so that one is left for the final check.

If the rules can't be met, the build starts nothing and tells me.

## Where specs and tickets are kept

`prepare-repo` asks, once per project. Local means no GitHub at all.

| | On GitHub | Local |
| --- | --- | --- |
| A spec | An issue labelled `spec` | `.scratch/<number>-<name>/spec.md` |
| A ticket | A sub-issue of the spec | `.scratch/<number>-<name>/tickets/<nn>-<slice>.md` |
| A single issue | An ordinary issue | `.scratch/<number>-<name>/issue.md` |
| A ticket's work | A pull request into the spec's branch | Commits on the ticket's branch |
| A review | A comment on the pull request | A section in the ticket's file |
| The checks | CI | The check command, run by the builder, the reviewer and the orchestrator |
| Agents act as | A second GitHub account of mine | Me |
| I merge | The spec's pull request | The spec's branch, with `git merge --ff-only` |
| What keeps agents off the default branch | A rule on GitHub that needs my approval | Only their instructions |

Local is for trying the workflow, for a project with no GitHub remote, and for keeping planning tickets out of a public repository. `.scratch/` is kept out of git through `.git/info/exclude`, so nothing in the repository changes. Only the orchestrator writes there. Each other agent gets copies in its own worktree and writes its result there, because agents ask questions or are refused when they reach outside their folder.

Worktrees are at `~/worktrees/<repo>/<spec or issue number>/<slice>`, away from the project. Spec 45 with a ticket that adds an export button gives `45/export-button` for its builder, `45/export-button-review` for its reviewer, and `45/final` for the spec's branch and the final check. A ticket's branch is named for its slice alone, `export-button`. The spec's branch is `spec/45-csv-export`. A single issue uses branch `issue/52-<slug>` and worktrees `52/build` and `52/review`. A prototype has no number yet, so it uses `proto-<slug>/1`.

## What happens in a build

1. The orchestrator makes the spec's branch and works out which tickets are free to start.
2. It starts a builder for each, three at most at once, and only side by side when they don't touch the same code. A builder works in its own worktree, proves its change with a test that fails without it, and reports when the checks pass.
3. It starts a reviewer from another vendor on that commit. The reviewer runs the checks itself and gives a verdict. `changes` goes back to the builder, who fixes or declines each finding. There are two reviews at most.
4. On `pass`, the orchestrator merges the ticket into the spec's branch as one commit and checks that branch again. A failure there becomes a fix ticket.
5. When every ticket is merged, a final checker from a vendor that built none of it runs every acceptance criterion and reads the whole change. Failures become fix tickets. After a second failed final check, the branch comes to me with the failures shown.
6. I review and merge. If I ask for changes, each becomes a fix ticket.
7. The orchestrator cleans up and opens `retro` in a new tab.

The orchestrator keeps nothing in memory. Each time something wakes it, it reads the record from the top, does what is needed, and ends its turn. So a session that dies loses nothing.

### What waits for me

- A ticket I set to need my OK is ready to be merged, or a reviewer says a change can't be undone.
- The builder still declines a finding after the second review.
- A question the spec can't answer, whose answer changes what the product does.
- Two builders have failed on a ticket, or the spec's branch still fails after three fix attempts.
- The final check fails twice.
- Something only I can do: a credential, a sign-in, a change to a CI workflow, a question on an agent's screen that the orchestrator may not answer.
- No agent is left that the rules allow for a job.

Every ticket that doesn't depend on the waiting one keeps moving.

## How agents are started and heard from

- **Started.** The orchestrator opens a new tab in the agent's worktree and starts the agent with its instructions and its task as the first prompt. The instructions are files beside the skill, one per job.
- **Heard from.** An agent's task ends with a command that types a line into the orchestrator's tab. That line only tells the orchestrator to look. What happened is read from the record.
- **Woken anyway.** A crashed or hung agent types nothing. So while agents are working, one more tab runs a loop that types a wake-up line to the orchestrator every 30 minutes.
- **Questions on an agent's screen.** Nobody watches the agents' tabs. The orchestrator may answer three narrow questions by pressing Enter: trust for the worktree it just made, reading a file inside that worktree, and running the agent's own report command. It never picks an "always" choice. The settings file says for which agents it may do this, and Claude Code's questions are always mine. Everything else waits for me.
- **Typed to.** Agents stay open. A builder answers its review in the same session, with what it knows intact.

## What I decide

| Decision | Where | What holds it |
| --- | --- | --- |
| Answers while exploring | The `explore` session | |
| The spec and its tickets: launch or edit | The `to-spec` session | The approval line, which is a record and not a lock |
| Anything on the list above | GitHub, or the orchestrator's tab | |
| The merge | GitHub, or my own terminal | On GitHub, a rule that needs my approval. Locally, only the agents' instructions |
| Which retro changes get built | The `retro` session, then a merge each | The same |

On GitHub the merge is enforced. Agents act as a second GitHub account that I create. Nobody can approve their own pull request, so a rule on the default branch can require my approval of the exact commit, and a new push throws the approval away. Three things limit it, and `prepare-repo` reports which apply: GitHub can't stop the agent account pressing merge on a pull request I have already approved, unless I add a stricter rule; rules exist only on public repositories and paid plans; and any other admin can bypass them as I can.

Locally nothing is enforced. Agents are told never to touch the default branch, and I read the branch before I merge it.

## Limits

Starting numbers, kept in `implement` and changed only through a retro.

| Limit | Value |
| --- | --- |
| Reviews per ticket | 2 |
| Builders that may fail on a ticket before it waits for me | 2 |
| Agents working at once (one waiting on its review doesn't count) | 3 |
| Fix attempts per failing check | 3 |
| Final checks before the branch comes to me with the failures shown | 2 |
| Quiet time before the orchestrator looks at its agents | 30 minutes |
| Builds per project at once | 1 |

## Decisions

The research behind these was gathered by research agents on 2026-12-22 from papers, vendor posts and source code. Much of it is first-party or read from abstracts, and none was reproduced here.

**No short path inside the workflow.** Randal Olson's benchmark found that adding the superpowers process to GPT-6.2 Sol cut its solve rate from 65.5% to 54.8% at about 2.9 times the cost (December 2026, 42 issues). gstack's own tests found its full workflow matched plain prompting on easy tasks at 7 to 11 times the cost. So small work stays outside, and no router skill decides: Addy Osmani demoted his after it showed no routing gain for about 3,500 tokens a session.

**State in a record, never in a session.** No multiplexer can tell a restarted session what was finished or approved. So everything a build knows is written down: on GitHub, or in files under `.scratch/`. The losses people report are uncommitted code and deleted worktrees, which is why builders commit in small steps and nothing is force-removed.

**One merge per spec.** My attention is the scarce thing in a build. Merging every ticket would interrupt me once per ticket and leave tickets queueing behind me, which is what stacking exists to work around. Merging reviewed tickets into the spec's branch removes both the queue and the stacking. The cost is one larger pull request at the end, which is why it arrives as one commit per ticket with the final check's summary on top, and why risky tickets can be set to wait for my OK first.

**The spec holds decisions, not code.** superpowers went back from full code in plans to decisions only. A study of spec files found 77.6% carried implementation detail, which decays as code changes (arXiv 2608.25202).

**An orchestrator that is an agent, with no memory.** Orchestrators that hold the run in their context are what others moved away from: pstack's author built one and removed it, superpowers measured its controller at about half the run's cost, and gstack found 69% of a conductor's spend went on re-reading. This one is woken by each report, starts from the top, reads the record, and can be replaced at any moment.

**The orchestrator chooses the order, with the evidence in front of it.** On pairs of tasks chosen to conflict, two agents working in sequence passed 54% and two working side by side passed 16% (ParallACT, arXiv 2611.00314). A Carnegie Mellon study found two to four workers best and eight worse, with cost always higher and little time saved (CAID, arXiv 2603.21489). So side by side is for tickets that don't touch the same code, three at most.

**A fresh builder per ticket, sized at an hour or two of skilled work.** No agent is told how full its context is, and the usual thresholds are rules of thumb nobody has measured. Ticket size is the control that works everywhere.

**The reviewer always comes from a different vendor.** This is a rule because vendor neutrality is what the workflow is for. The evidence is mixed. For: one same-model review plus one other-model review found 56.7% of planted errors against 42.7% for two same-model reviews (arXiv 2610.01471), and gstack measured gains of 14.4 and 10.0 points. Against: Codex reviewing Opus drafts lowered correctness from 91.4% to 82.8% (arXiv 2607.21656). Three guards follow from that: a builder checks each finding before acting and may decline it, the reviewer is never a weaker tier than the builder, and every verdict names the model that gave it. Revisit this if retros show more wrong findings than right ones.

**Two reviews at most.** Measured accuracy was 62.7%, 65.6% and 66.1% after one, two and four rounds (arXiv 2610.34577), and reviews left to run don't converge: one pull request at Anthropic passed fifty rounds. Reaching the limit in disagreement waits for me. It is not a pass.

**A final check over the whole spec.** Ticket reviews each see one slice. Something has to run the acceptance criteria against the finished whole and read across tickets, and it should not be me finding out at merge time.

**On GitHub, agents act as their own account.** If agents open pull requests as me, I can't be required to approve them. "Cannot merge" is not a permission a token can lack. Only a ruleset makes it so. The account's token can't push workflow files, so a CI change is always mine to make.

**Agents run on my machine in each one's automatic mode.** This is an accepted risk. An agent in a tab can reach my own `gh` login, so the agent account stops accidents and binds agents that follow their instructions. It does not stop one that goes looking. A container or a separate operating-system user would.

**Live sessions, not one-shot runs.** A live session can be watched, typed into and given a second turn, which is how a builder answers its review with its context intact. The price is that "finished" and "stuck" are harder to detect than a process exiting, which is why completion is read from the record and a stuck screen waits for me.

**Handoffs start the next command.** I first pictured the next command typed in and waiting for Enter. Rex can do that. Herdr can't: it types a line only with Enter attached, and its single key presses can't produce a colon. Starting the command works the same in both, where Pi began a skill command given as its first prompt, and my word in the old tab already was the approval.

**Tests are proof.** Writing tests first showed no gain in bugs fixed (gstack, 183 fixes), and in a small trial it brought no quality gain for at least three times the tokens (Böckeler). What does hold up is a test shown to fail without the change, and asking builders to declare what they skipped: with an escape route and an explicit rule, test gaming fell from 23.6% to 5.3% (arXiv 2608.29460), and agents disclosed 55 of 55 shortcuts when asked and none of 52 when not (arXiv 2611.23335).

**Scope: the whole ticket and nothing optional.** Agents add unrequested work unless told what class it falls in, and telling a model it owns the codebase widens its changes. So builder rules sort work into needed, standing and optional, and never tell a builder it owns anything.

**The retro runs once per spec, prefers checks to prose, and I pick.** Agents editing their own setup predicted 51% of an edit's fixes and 11% of its regressions (AHE). Skills written by models and never tested scored 8 to 11.5 points below having none (SkillsBench). Removing a bad skill later won back only 17% of the loss (arXiv 2608.05810), so I choose before anything is built.

**Agents are named in one place.** I want to swap a model, a command or a whole vendor without reading the skills. So only the settings file that `prepare-repo` writes names them, and the skills speak of jobs: builder, reviewer, final checker. Pi is the one fixed choice: the main agent has to be a harness I control, not a vendor's.

**A neutral main agent.** A strong model in a neutral harness does fine: Opus 5.5 scored 63.6% in Pi against 58.6% in Claude Code (Vals AI, December 2026). Every other job runs a vendor's model in that vendor's own agent, which is the pairing each vendor tunes for.

## What is not proven yet

- **No skill here has run a real build.** Skills written by a model and never tested are the kind that score below having none. The first real run is the test: a small spec, kept in local files.
- **Local tracking is untried.** It was designed and written on 2026-12-23. Nothing has yet merged a ticket locally, carried files into an agent's worktree, or run a final check that way.
- **The GitHub rules come from the docs.** No rule here has been applied to a live repository, and no agent has pushed as the agent account.
- **Trials covered how agents are started and heard from, not a build.** On 2026-12-22 and 2026-12-23, in Herdr and in Rex, Claude Code, Codex and Antigravity each started in a git worktree with a task, did it, typed a report into another tab, and took a typed second task. Pi ran toy builds of a few one-line tickets and was woken by reports and by the wake-up loop. A real build, an agent that dies and a day-long run are untried.
- **Each agent asks different questions when it starts.** Claude Code and Codex ask to trust a repository once. Antigravity asks for every new worktree, and before running its report command. Until I allow that command for good in its own settings, each of its reports can wait for the next wake-up.
- **The skills were read by another vendor's model twice, before this rewrite.** It found twenty-five problems, all fixed. Nobody has read the rewrite.
- **Every limit is a first guess.**

## Where it came from

The base is Matt Pocock's skills: wayfinder, to-spec, to-tickets, implement-spec and retro. It also takes from obra's superpowers, Addy Osmani's agent-skills and factory, Lauren Tan's pstack, gstack, ponytail, Compound Engineering, HumanLayer's research-plan-implement, and OpenAI's Symphony.

The closest existing system is Andon, which runs a similar shape on Herdr. After seven weeks its worker skill alone was 78 KB. The first kind of fix the retro here reaches for is removing something.

## Files

```
software-engineering/
├── prepare-repo/
│   ├── SKILL.md                       asks GitHub or local, writes the settings file
│   └── references/GITHUB.md           the agent account, the merge rule, the exact commands
├── explore/
│   ├── SKILL.md
│   └── agents/PROTOTYPER.md           instructions for a prototype agent
├── to-spec/
│   └── SKILL.md                       with the spec and ticket formats
├── implement/
│   ├── SKILL.md                       the orchestrator's steps, and how it starts agents
│   ├── agents/
│   │   ├── BUILDER.md                 instructions for a builder
│   │   ├── REVIEWER.md                instructions for a reviewer
│   │   └── FINAL-CHECKER.md           instructions for the final checker
│   └── references/
│       ├── GITHUB.md                  where everything is, and the commands, on GitHub
│       ├── LOCAL.md                   the same for local files
│       ├── SINGLE-ISSUE.md            building one issue that has no spec
│       └── TROUBLE.md                 quiet or failed agents, conflicts, a vendor running out
└── retro/
    └── SKILL.md
```

All five are commands I start myself. None loads another skill. Pi gets them as a Pi package installed from this repository: `pi install` once per machine, and `pi update` after a change to them is merged.

They are written to the house rules of my `make-skill` skill: each states its prerequisites and what done is, keeps a progress checklist, ends every step with a state that can be checked, and keeps the instructions it hands to other agents in `agents/`.

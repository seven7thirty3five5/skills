# Workflow settings of this machine

Written by /swe-setup on YYYY-MM-DD, for every project here whose own `settings.md` in `~/agents/workflow/` names this file. Nothing else in the workflow names an agent, its command or its model. Edit it by hand: every command of the workflow reads it when it starts.

- The workflow's skills: OWNER/REPO, the user's own, developed in FOLDER
- Reviews by the builder's own vendor: no

## How a command is typed

    FORM

This is the main agent's own form for what the skills write as `/NAME TEXT`, as it was tried here. In another form a command can arrive as plain text, and the agent then does whatever it reads into it. If another agent becomes the main agent below, write its form here.

## Agents

| Job | Agent and model | Vendor | Start command | Orchestrator may answer its questions |
| --- | --- | --- | --- | --- |
| Main agent and orchestrator | AGENT, MODEL | VENDOR | `START` | |
| Builder | AGENT, MODEL | VENDOR | `START` | no |
| Reviewer | AGENT, MODEL | VENDOR | `START` | no |
| Second reviewer | none | | | |
| Final checker | AGENT, MODEL | VENDOR | `START` | no |
| Stand-in | AGENT, MODEL | VENDOR | `START` | no |

- The vendor is whoever makes the model. One agent can have several rows, each with another vendor's model.
- A start command is complete: copy it character for character, and add nothing but the agent's first prompt as its last argument. An agent that is started without a prompt gets the command without a `--` or a flag at its end that only introduces one. It stays open as a live session, so it has no flag that prints one answer and exits.
- A start command is run by `sh` in the agent's worktree, so `$PWD` in it is that worktree.
- The stand-in takes a job when that job's agent is out of usage or can't start. When the stand-in is the one that is out, another agent from this table takes it, the main agent's row aside, by the rules in `swe-apply` for who may do which job.
- With a second reviewer, both do the first review of everything that gets one, at the same time and each alone. It comes from a vendor that is neither the builder's nor the reviewer's.
- A helper that a talk starts, which is a researcher, a debugger, a prototyper, a porter or a reader, is the builder's agent. To give one of them to another agent, add a row for it to the table.
- The last column goes with the agent, not with the job: move it along when another agent takes a job.

## What to know about each agent

An entry for each agent: what each flag in its start command is for, and what it asks when it starts, once for a repository or in every worktree. Two more things only where they are so: it takes no prompt in its start command, and the multiplexer shows no state for it, with how its screen then shows that a turn has ended.

- AGENT: WHAT TO KNOW

## Where sessions are found

<The user's tool that records the sessions of every agent, with the command that lists those of a folder and the one that shows a session. Without such a tool, a line for each agent: the command or the files that list its sessions, and where the folder, the start, the end and the tokens of each stand. What can't be found is `unknown`.>

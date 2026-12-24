# Triage labels

Every spec, ticket and single issue is in one state at a time. The workflow's skills name a state by its role, and this file gives the label that this project uses for each one. The five roles and their names are the ones Matt Pocock's skills use, so that his `triage` skill and this workflow can share one set of labels in a project.

| Role | Label in this project | What it means here |
| --- | --- | --- |
| `needs-triage` | `needs-triage` | Written down. The user hasn't decided anything about it yet |
| `needs-info` | `needs-info` | Waiting for whoever asked to say more |
| `ready-for-agent` | `ready-for-agent` | The user approved it. A build starts on this state and on no other |
| `ready-for-human` | `ready-for-human` | The next step is the user's: a question to answer, an OK to give, or a branch to merge |
| `wontfix` | `wontfix` | Will not be done |

- Something with no state at all counts as `needs-triage`.
- Only the user's word puts a spec or a single issue into `ready-for-agent`: their "launch" of it, a change they asked for in their own words, a change they picked in a retro, or the label set by their own hand. A spec's tickets take the state with their spec, and a fix ticket is opened in it.
- `issue-tracker.md` says how a state is read and set here, and how something finished is closed.
- Edit the middle column to match labels this project already has.

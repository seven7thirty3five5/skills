# Work that is already under way

For a request that names a spec or an issue by its number, a request to resume or recover work or to say where things stand, and an invocation with no request. It takes the place of steps 2 to 4 of `SKILL.md`: you end with a command to hand over in step 5, or with nothing to hand over.

A build can always be picked up, because everything it knows is in the record and its command reads that afresh every time it starts. A retro is the same. An exploration, and a spec that isn't published yet, keep their decisions in their conversation alone.

## 1. Where each piece stands

Take the open specs and issues from step 1, or only the one the request names, and read each as the tracker notes say. Of the merged ones, look only at the last, unless the request names another.

| What the record shows | Where it stands | What carries it on |
| --- | --- | --- |
| `needs-triage`, and it says what done means | A draft that waits for the user's launch | `swe-spec NUMBER` |
| `needs-triage`, and it doesn't | Raw: decisions are still open | `swe-explore`, with the number in its prompt |
| `ready-for-agent`, with no build notes | Approved and never started | `swe-implement NUMBER` |
| `ready-for-agent`, with build notes | Being built. The list at the top of the notes says how far, and their lines say whether a ticket waits for the user | Item 2 decides |
| `ready-for-human` | The next move is the user's. The build notes say what for: a question, an OK, or the finished branch to merge | Tell them what is asked. Then item 2 |
| Merged, and its retro record is unfinished or missing | The retro stopped part-way, or never ran | `swe-retro NUMBER` |
| `needs-info`, `wontfix`, or merged with a finished retro | Nothing to carry on | Say so |

Find whose move it is and what carries it on, and stop there. Which ticket is in which state is for `swe-implement` to work out when it starts.

## 2. Whether a build still has its session

Two sessions must never run one build. The build notes name the tab of the build's main agent. See with the skill this session has for its multiplexer whether that tab is there, and what state the agent in it is in.

- **The main agent is still in that tab.** The build has its session. Tell the user the tab and what it shows, and hand nothing over: what they want to say to the build, they say there. If the build isn't moving, offer to wake it. Read the tab first, because a question on it is the user's to answer. On their yes, type the plain words `swe-implement NUMBER wake` into it and press Enter, and see that its turn starts. That line only makes it read the record again, so it does no harm when nothing was wrong.
- **The tab is gone, or the main agent has left it.** Hand over `swe-implement NUMBER`. The new session takes the build over itself: it closes what is left of the old one, starts the wake-up loop again, and tells the agents that are still open where to report.

After the user's merge it is the same: the build's session cleans up and opens the retro once it hears of the merge, in its own tab or in a new session.

## 3. What a session left behind

Look for what belongs to no open piece of work: `git worktree list`, the branches `spec/*`, `issue/*` and `proto/*`, the folders under `~/worktrees/REPOSITORY/`, and tabs whose names start with the repository's name. Name each to the user, with what it seems to belong to. Remove nothing: a build's command cleans up after its own build, and anything else is the user's to remove.

## 4. What the record doesn't hold

If the user says an exploring session or a spec in the making was lost, the record has nothing of it. Where `.scratch/workflow.md` names a session history, find the session there: the tool's own help says how to list sessions by folder and time, and how to show one. Take the last list of decisions it showed, and what was still open. Hand over `swe-explore` with the user's request, then that list, marked as taken from an earlier session's last reply and to be confirmed with the user before anything is built on it. With no session history, say that it can't be brought back, and that `swe-explore` starts again from what they remember.

If `swe-setup` stopped part-way, so that the project has its settings file without the tracker notes or the notes without the file, tell the user to run it again: it reports what is there before it does anything.

## 5. Tell the user, and carry on

Give one line for each piece: its number and title, where it stands, whose move it is, and what would carry it on. Put first what waits for them. Then ask which one to carry on, unless the request already named it, and go to step 5 of `SKILL.md` with its command. The number goes alone after the command.

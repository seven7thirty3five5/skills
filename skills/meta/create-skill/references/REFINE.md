# Step 4: Refine

Goal: the owner approves the skill. This step is a conversation: show, listen, change, and show again, for as many rounds as the owner wants. What keeps it honest is a real run: talking about a draft tests the conversation, not the skill, and the agent that wrote the skill fills its gaps from memory.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first, including the examples and the safe target from step 2. Re-read "Try it" in the type file, `references/WORKFLOW-SKILL.md` or `references/ABILITY-SKILL.md`.

1. **Show the draft.** Tell the owner where it is and how it differs from the plan, if it does. Take their first reactions before spending a run on it.
2. **Try it on a real task.**
   - If it can run unattended and you can spawn subagents: spawn a fresh subagent and give it one of the plan's examples, in the owner's words, with the absolute path of the draft's SKILL.md: "Read `<path to SKILL.md>` and follow it to <request>." Do not tell it that it is a test, and do not give it your notes, your conclusions or the plan file. If the skill writes files, run it on a scratch copy or a throwaway branch. If it can act beyond its working folder (push, publish, deploy, send, delete), point it only at the safe target the owner approved; with none, treat the skill as interactive. Collect what it produced, not its opinion of the skill.
   - When improving an existing skill, also run the previous version on the same request: `git worktree add <scratch folder> <baseline commit>`, give a second fresh subagent the SKILL.md in that copy, compare the two results, then `git worktree remove <scratch folder>`.
   - If it is interactive, or you cannot spawn subagents: the real run is the owner's own first use in a fresh session. Give the owner the request to try ("Read `<path to SKILL.md>` and follow it to <request>"), log it in the plan file, set the Status to `4 Refine: waiting for the owner's trial`, and stop. When they return, or a later session resumes at this Status, ask for the results and continue from here.

   Ask the owner before any long or costly run.
3. **Compare the results with what the plan called a good result.** List what went wrong, was slow or was skipped, and for each the smallest change that would fix it.
4. **Change it, subtracting first.** Replace, narrow, move or delete a line before adding one. Prefer a narrow correction to a new general rule, and do not turn one example or one preference into a requirement for every case. Then go through the check in `references/STANDARD.md` again.
5. **Show the owner** the results and what you removed, replaced and added, and ask for approval or feedback. Log the round in the plan file: what was tried, what changed, what is still open. Repeat from step 2 or step 4, whichever the feedback calls for.

**Approval 3.** The owner decides when it is done. If they approve a skill that has had no real run, say plainly that it is untried, and recommend leaving it in `skills/in-progress/` until its first use.

Done when: the owner has approved the skill, the check passes, and the plan's Status reads `5 Finish`.

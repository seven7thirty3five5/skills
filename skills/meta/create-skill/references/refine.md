# Step 7: Refine

Goal: the draft has done real work at least once, and the owner approves it. Talking about a draft tests the conversation, not the skill, and the agent that wrote the skill fills its gaps from memory.

Re-read the plan file first, including the realistic requests from step 4.

1. **Try it on a real task.**
   - If it can run unattended, with no questions for the owner mid-run: spawn a fresh subagent and give it one realistic request, in the owner's words, with the absolute path of the draft's SKILL.md: "Read `<path to SKILL.md>` and follow it to <request>." Do not tell it that it is a test, and do not give it your notes, your conclusions or the plan file. If the skill writes files, run it on a scratch copy or a throwaway branch, and clean up between runs. Collect what it produced, not its opinion of the skill.
   - If it is interactive, with questions or approvals for the owner: the real run is the owner's own first use in a fresh session. Give the owner the request to try ("Read `<path to SKILL.md>` and follow it to <request>") and stop. When they return with the results, continue from here.

   Ask the owner before any long or costly run.
2. **Compare the results with the plan's success criteria.** List what went wrong, was slow or was skipped, and for each the smallest change that would fix it.
3. **Edit by subtracting first.** Replace, narrow, move or delete a line before adding one. Prefer a narrow correction to a new general rule, and do not turn one example or one preference into a requirement for every case. In each round, report what you removed or replaced as well as what you added.
4. **Check again** with `node scripts/skill.mjs check <skill folder>` after each round.
5. **Approval 4.** Show the owner the results and the changes, and ask for approval or feedback. Log the round in the plan file: what was tried, what changed, what is still open.

Stop when the owner approves, when their feedback is empty, or after two rounds without progress; in the last case, say so and ask how to proceed.

Done when: at least one real run (or the owner's first use) has informed the draft, the check passes, the owner has approved, and the plan's Status reads `8 Promote`.

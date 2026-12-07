# Step 2: Gate

Goal: decide with the owner whether this should be a skill at all and, if it should, what kind, who starts it, its shape, its place and its name. No skill is a normal outcome.

Re-read the plan file, `skills/in-progress/<name>.plan.md` in the skills repository, first.

1. Test the candidate against the alternatives in this order, and recommend the first that fits. Run `node scripts/skill.mjs list` to see the owner's skills.

   | If | Recommend |
   |---|---|
   | The agent already does it well with no skill | Nothing; say what it already does |
   | It is seen once, with no sign it will recur | Nothing yet; the notes stay in the plan file |
   | It is a rule or fact needed on most tasks, in one project or everywhere | A line in that project's or the global AGENTS.md or CLAUDE.md; draft the line |
   | It must hold every time and needs no judgement: a format, a forbidden command, a check before commit | A hook, script or CI check; draft or describe it |
   | One of the owner's skills already covers this kind of task | A change to that skill, in edit mode |
   | Otherwise | A new skill |

2. For a skill, propose each of these with one reason. In edit mode, keep the skill's current settings unless the request is to change them, and ask the owner to confirm them.
   - **Type.** A workflow skill sets the steps, gates and exit criteria of a job; it is always the owner's own. An ability skill teaches a tool, API or procedure; a vendor's version may exist, so step 3 searches harder.
   - **Invocation.** Manual-only by default. Model-invoked only for a step the owner wants used outside its workflow, or for a skill that applies across domains, which then lives in `misc`. A skill with side effects, or one that runs other work, stays manual-only.
   - **Shape.** Router: SKILL.md holds the rules and a step table, and each step has its own reference file; the default for multi-step workflows. Single file: the whole workflow in SKILL.md, when the agent must know every step before it starts or the workflow is short. Split into two skills only when part of the work needs its own session, different side effects or different permissions.
   - **Location.** A domain: `software-engineering`, `deep-research`, `meta` or `misc`; drafting happens in `skills/in-progress/`. A workflow that only makes sense inside one project can instead live in that project's `.agents/skills/<name>/`, with a `.claude/skills/<name>` symlink to it for Claude Code, if the owner agrees. A project skill is drafted in place, gets no `internal` flag and no README entry, and is committed in the project; its plan file stays in the skills repository.
   - **Name.** Short, lowercase, hyphens, one per capability, and not already used in the repository or by an installed skill from elsewhere (`node scripts/skill.mjs list --installed`). The text after the invocation carries the details: `/browser <task>`, not `/fetch-page-with-browser`.
3. **Approval 1.** Put the recommendation to the owner in one message. Record the decision and the reasons in the plan file, and rename the plan file if the confirmed name differs from the working name.

Done when: the owner has confirmed a skill with its type, invocation, shape, location and name, and the plan's Status reads `3 Find` (or `4 Question` in edit mode, where the search is skipped unless the change adds a new capability). Or: the alternative has been delivered (the AGENTS.md line or the hook, written once the owner approved its text, or a note of why nothing is needed), the plan file has been deleted, or kept with Status `Stopped` if the owner wants the notes, and the run has stopped.

# Ability skills

An ability skill is loaded by the model itself when a task calls for it, so its description is in context all the time and decides whether it is ever used. It carries no `disable-model-invocation`. Most are knowledge that the agent applies inside whatever task it is doing, such as a CLI, an API, a schema or a convention. Some fix a procedure that a plain request or another skill calls on: those also follow `references/PROCEDURE.md`.

In step 2, look hard for the skill that the tool's own vendor publishes. Where one exists, it is usually the one to use.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| A1 | What is the gap? | What the agent does wrong, or cannot do, without the skill. No gap, no skill |
| A2 | When should it load, and when not? | A few requests that should load it, in the owner's words, and a few near misses that should not. Where other skills rely on it, also the plain words they would ask in. These start the trigger test below |
| A3 | Where do its facts come from? | The tool's own help, schema or documentation, not memory |
| A4 | What sits next to it? | Other skills the model could confuse it with, and how the description keeps clear of them |

## Write it

- **Description:** the trigger, and the only part of the skill the model sees before loading it. The standard has a page on writing and testing one: https://agentskills.io/skill-creation/optimizing-descriptions.md. Fetch it before writing the description, and write it the way the page says, within the house rule on descriptions in SKILL.md.
- **SKILL.md** holds the rules that must always be followed and the most common path. Detail that only some tasks need goes in reference files by topic.
- **Prerequisites and done** are short here: what must be installed or reachable, which the agent checks before relying on the skill, and how it can tell that the thing worked.
- **Facts** come from the source settled in A3. What the tool can describe itself (`--help`, a schema) stays with the tool, as the house rules in SKILL.md say.
- **Changes:** confirm before a change that cannot be undone, and use the tool's dry run where it has one.
- **Examples** only where an input or output format matters, and short.

## Test the trigger

A light test, in step 5, that the description loads the skill when it should and stays quiet when it should not. The method is on the page linked above, and is not repeated here: fetch the page and follow it. Full optimisation is a separate evaluation, so the light version stops short of the page in the two places marked below.

1. **Write the queries** the page asks for, in the numbers it gives, starting from the answers to A2. Show them to the owner before running them.
2. **Run them** as the page says, in fresh sessions of a harness the skill is for, with the skill in place. Each query is a real request to a live session, so run them where nothing can be changed, and stop each run as soon as it is clear whether the skill loaded. Write whatever script this takes when you run it. Light: use all the queries together, without the page's split into sets.
3. **Revise the description for the failures**, the way the page says to, and run again. Light: stop when everything passes, or after three revisions.
4. **Confirm** with fresh queries, as the page describes for its final check.
5. **Report** to the owner: the results before and after, the queries that still fail, and the queries themselves, which are the start of any later evaluation. Keep them out of the skill folder.

If you cannot start fresh sessions with the skill in place, say so, give the owner the queries to try by hand, and report the trigger as untested. Do not report a result that was not measured.

# Ability skills

An ability skill is domain expertise and nothing more: specialised knowledge that the agent applies inside whatever task it is doing, such as a CLI, an API, a schema or a convention. It fixes no procedure of its own. The model loads it by itself when a task calls for it, so its description is in context all the time and decides whether it is ever used. It carries no `disable-model-invocation`.

A skill with side effects, or one that runs other work, is not an ability: make it a workflow skill, started by hand.

In step 2, look hard for the skill that the tool's own vendor publishes. Where one exists, it is usually the one to use.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| A1 | What is the gap? | What the agent does wrong, or cannot do, without the skill. No gap, no skill |
| A2 | When should it load, and when not? | A few requests that should load it, in the owner's words, and a few near misses that should not. These start the trigger test below |
| A3 | Where do its facts come from? | The tool's own help, schema or documentation, not memory |
| A4 | What sits next to it? | Other skills the model could confuse it with, and how the description keeps clear of them |

## Write it

- **Description:** the trigger, and the only part of the skill the model sees before loading it. What it does, then "Use when" with the situations and words that should load it, main use first. Add "Not for" only if a neighbouring skill could be confused with it. Fetch https://agentskills.io/skill-creation/optimizing-descriptions.md before writing it.
- **SKILL.md** holds the rules that must always be followed and the most common path. Detail that only some tasks need goes in reference files by topic, each linked from SKILL.md with when to read it.
- **Prerequisites and done** are short here: what must be installed or reachable, which the agent checks before relying on the skill, and how it can tell that the thing worked.
- **Facts** come from the source settled in A3. Where the tool can describe itself (`--help`, a schema), tell the agent to ask it instead of copying its output into the skill: copied output drifts.
- **Changes:** confirm before a change that cannot be undone, and use the tool's dry run where it has one.
- **Examples** only where an input or output format matters, and short.

## Test the trigger

A light test, in step 5, that the description loads the skill when it should and stays quiet when it should not. The page linked above has the full method, with a train and validation split and an optimisation loop; follow it over anything here, and leave the full loop for a separate evaluation.

1. **Write about 20 queries**, as a person would really type them, with the detail and mess of real requests: 8 to 10 that should load the skill and 8 to 10 that should not. Start from the answers to A2. The useful should-load queries are those where the link to the skill is not obvious from the wording. The useful should-not queries are near misses, which share words with the skill but need something else. Show the list to the owner before running it.
2. **Run each query three times**, each in a fresh session of a harness the skill is for, with the skill in place, and record whether the skill was loaded. Write whatever script this takes when you run it. A should-load query passes if the skill loaded in more than half of its runs; a should-not query passes if it loaded in fewer than half.
3. **Revise the description for the failures**: broaden it where should-load queries fail, and say what the skill does not do where should-not queries load it. Address the kind of request a failed query stands for, not its words: adding its keywords fits the description to the test. Run again. Stop when everything passes, or after three revisions.
4. **Confirm with 5 to 10 fresh queries** of both kinds that were not used above.
5. **Report** to the owner: the pass rates before and after, the queries that still fail, and the queries themselves, which are the start of any later evaluation. Keep them out of the skill folder.

If you cannot start fresh sessions with the skill in place, say so, give the owner the queries to try by hand, and report the trigger as untested. Do not report a result that was not measured.

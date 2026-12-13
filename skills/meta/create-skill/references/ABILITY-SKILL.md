# Ability skills

An ability skill teaches a capability the agent lacks: a CLI, an API, a schema, a procedure. The model loads it by itself when a task calls for it, so its description is in context all the time and decides whether it is ever used. It carries no `disable-model-invocation`.

A skill with side effects, or one that runs other work, is not an ability: make it a workflow skill, started by hand.

In step 2, look hard for the skill that the tool's own vendor publishes. Where one exists, it is usually the one to use.

## Design

Ask these after the questions in SKILL.md, wherever the owner has not already answered.

| # | Question | Notes |
|---|---|---|
| A1 | What is the gap? | What the agent does wrong, or cannot do, without the skill. No gap, no skill |
| A2 | When should it load, and when not? | A few requests that should load it, in the owner's words, and a few near misses that should not |
| A3 | Where do its facts come from? | The tool's own help, schema or documentation, not memory |
| A4 | What sits next to it? | Other skills the model could confuse it with, and how the description keeps clear of them |

## Write it

- **Description:** the trigger, and the only part of the skill the model sees before loading it. What it does, then "Use when" with the situations and words that should load it, main use first. Add "Not for" only if a neighbouring skill could be confused with it. For more, fetch https://agentskills.io/skill-creation/optimizing-descriptions.md
- **SKILL.md** holds the rules that must always be followed and the most common path. Detail that only some tasks need goes in reference files by topic, each linked from SKILL.md with when to read it.
- **Facts** come from the source settled in A3. Where the tool can describe itself (`--help`, a schema), tell the agent to ask it instead of copying its output into the skill: copied output drifts.
- **Verification:** say how the agent can tell that the thing worked.
- **Changes:** confirm before a change that cannot be undone, and use the tool's dry run where it has one.
- **Examples** only where an input or output format matters, and short.

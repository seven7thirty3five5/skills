# Ability skills

An ability skill teaches a capability the agent lacks: a CLI, an API, a schema, a procedure. The model loads it by itself when a task calls for it, so its description is in context in every session and decides everything.

Steps 1 to 4 of `create-skill` each use one section below. `references/STANDARD.md` holds the rules that apply to every skill.

## Direction (step 1)

- **Invocation.** Model-invoked: no `disable-model-invocation`, and no `agents/openai.yaml` unless something else needs one.
- **Place.** In this repository a model-invoked skill is one of two things. A step promoted out of a workflow, because the owner wants it used elsewhere too, lives in that workflow's domain. A capability that applies across domains lives in `misc`. If the idea is neither, say so: it may belong inside one workflow, as a reference file.
- **A skill with side effects**, or one that runs other work, is not an ability: make it a workflow skill, started by hand.
- **Search.** Search properly: the tool's vendor may ship a skill, in its repository or documentation, and the vendor's own is the one to take. Adopt and fork are likely outcomes. In Claude Code, an adopted skill can be limited to manual use with a `skillOverrides` entry of `"user-invocable-only"` in the settings; Codex and Pi have no such setting.

## Settle in the plan (step 2)

- **The gap:** what the agent does wrong, or cannot do, without the skill. No gap, no skill.
- **Triggers:** five requests that should load it, in the owner's words and starting from step 1's examples, and five near misses that should not.
- **Source of truth:** where the commands or fields come from: the tool's own help, schema or documentation, not memory.
- **Access:** the authentication and permissions it needs, and where they come from. Never a secret in the skill.
- **Writes:** what needs confirmation first, and whether the tool has a dry run.
- **Neighbours:** the owner's other model-invoked skills, and how the description keeps clear of them.

## Write it (step 3)

- **Description:** the trigger, and the only part of the skill the model sees before loading it. What it does, then "Use when" with the situations and words that should load it, main use first: Codex cuts the listing at 1,024 characters and Claude Code at 1,536. Add "Not for" only if a neighbouring skill could be confused with it. For more, fetch "Descriptions for model-invoked skills" from the links in `references/STANDARD.md`.
- **SKILL.md** holds the rules that must always be followed and the most common path. Detail that only some tasks need goes in reference files by topic, each linked from SKILL.md with when to read it.
- **Commands** come from the source of truth settled in the plan. Where the tool can describe itself (`--help`, a schema endpoint), tell the agent to ask it instead of copying its output into the skill: copied output drifts.
- **Verification:** say how the agent can tell that the thing worked.
- **Writes:** confirm first, and use the tool's dry run where it has one.
- **Examples** only where an input or output format matters, and short.

## Try it (step 4)

- **Unattended run.** An ability skill can usually be tried by a fresh subagent on one of the plan's requests, against the safe target.
- **Trigger check.** Give a fresh subagent the names and descriptions of the owner's model-invoked skills, this one among them, and the ten requests from the plan, and ask which skill, if any, it would load for each. Fix the description until the five load it and the five near misses do not.

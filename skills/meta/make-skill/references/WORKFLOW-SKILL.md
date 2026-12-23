# Workflow skills

A workflow skill is started by the owner, by hand, and the model never starts it. It fixes how a job is done, so it is always a procedure: its design questions, and most of how it is written, are in `references/PROCEDURE.md`. Like every skill, it also carries what the owner knows about doing the job well.

## Write it

- **Frontmatter:** `disable-model-invocation: true`, one of the two exceptions to the standard that the house rules in SKILL.md name, so that only the owner can start it.
- **Description:** one line saying what the workflow produces, ending with "Use for /<skill-name>." The model never chooses a manual-only skill, so the description needs no trigger phrases and no optimising.
- **Other skills cannot reach it**, since only the owner starts it. What another skill should be able to call on is an ability skill.

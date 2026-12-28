# Two reviewers

For the main agent. Read this page in two cases:

- `second_reviewer` in the project settings names an agent
- the user asked for one on this spec, as its Approval says.

If the user asked and it says `none`, take another agent from the project settings, but not the main agent. Its vendor is neither the builder's nor the reviewer's. If there is no such agent, tell the user, and one reviewer does the review.

Two agents then do the first review of every ticket, or of the spec if it has none. They do the second review as this page says below. Everything that applies to one reviewer applies to each of them, with these differences:

- **Both start at the same commit,** with `agents/REVIEWER.md`.
  - The second reviewer has its own worktree, with `-second-review` or `second-review` where the first one's path says `review`. Its task also says: "You are the second reviewer."
  - Neither reviewer gets the other's verdict, or a word of it, before both verdicts are there. So the first task of each also says: "Another reviewer works at the same time. Do not read its review file, or its files in `evidence/`."
  - Where worktrees share something, the two work one after the other.
  - The two count as one agent for the limit on agents that work at the same time.
- **The two are one review.** It is finished when both verdicts are there. Until then, do nothing with the first verdict.
  - What one could not run and the other did run is verified.
  - The review says `changes` if either of them does.
  - It says `unverified` if one left something open that the other did not show either.
  - Otherwise it says `pass`.
  - A `STOP:` line in either verdict counts.
- **The builder answers both at once,** in one section. Tell the builder once, when both verdicts are there, and name both reviews.
- **The second review** is done by each reviewer whose findings were answered. The other's `pass` stays valid.
  - If the review passed and the latest commit changed since then, only the first reviewer looks again. If one reviewer worked alone, that one looks again.
  - In any second review, the other reviewer also looks again if it ran something that this one could not run.
  - A resolved rebase is also checked by the first reviewer alone.
- **When one of them cannot work,** the other does its part too, and you look for no backup agent. This is so when an agent is out of usage, cannot start, or comes from a vendor that built this. In a second review, that part includes the missing reviewer's findings: name that review in the task. Say in the progress file and in the hand-over that one reviewer worked alone.

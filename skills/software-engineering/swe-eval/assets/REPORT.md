# Workflow eval report: RUN

<!--
How to fill in this template. Remove this comment when you are done.

- Keep every heading, in this order, and every column. If a section has nothing to say, write "None." Then nobody reads a missing section as a clean one.
- Take every number from the log. Write a length of time as "18 min 31 s" and a clock time as "22:07 UTC".
- Result is one of: pass, fail, unfinished, not run.
- Mark is one of these four:
  - seen fixed
  - fixed, not seen
  - handed over
  - left
- Write a few words in a table cell. Put text that needs a sentence below the table.
- Leave out private details: account names, tokens, anything that an agent's screen showed about the user.
-->

**In one line:** N of N cases passed. N findings, N seen fixed. The machine is clean, or N things are left.

| | |
| --- | --- |
| Run | START to END, LENGTH, by SESSION |
| Skills under test | REPOSITORY at COMMIT, and at COMMIT when the run ended |
| Agents | Main: AGENT, MODEL. Builder: AGENT, MODEL. Reviewer: AGENT, MODEL. Second reviewer: AGENT, MODEL, or none. Final checker: AGENT, MODEL |
| Git host | Which one, or none: a bare repository replaced it |
| Log | FOLDER |

## Cases

| # | Case | Result | With the workflow | Given to an agent directly | Done by hand |
| --- | --- | --- | --- | --- | --- |
| 1 | WHAT THE USER DID, in PROJECT | pass | TIME to hand-over | TIME, same result or not | N things |

For each case that is not a pass, write one short paragraph: what happened, the evidence, and the cost to a user.

## Reviews

| Case | Reviews | Findings | Real faults | Time they added |
| --- | --- | --- | --- | --- |
| 1 | N | N | N | TIME |

Write one line for each important finding of a review, and one for each wrong finding.

## Findings

| # | Case | What a user would not accept | Cost | Change to the skills | Mark |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | WHAT HAPPENED | TIME, or what was lost | FILE: what it says now (COMMIT) | seen fixed |

## Not run

- CASE: why.

## Usage

Fill this in only if a tool on the machine saves agent sessions. Otherwise write "Not recorded."

| Case | Job | Agent | Sessions | Time | Output tokens |
| --- | --- | --- | --- | --- | --- |
| 1 | Builder | AGENT | N | TIME | N |

## Downloads

- WHAT, from WHERE.

## Clean-up

| | |
| --- | --- |
| In the trash | FOLDER, and what it holds |
| Search for the run's names | N found: N moved, N left |
| Compared with the starting record | N places the same, N differ |

Each thing that is left on the machine, with the reason:

- WHAT: why.

## Yours to decide

1. THE DECISION. Recommended: WHAT, and why.

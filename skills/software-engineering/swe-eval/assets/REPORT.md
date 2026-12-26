# Workflow eval report: RUN

<!--
How to fill this in. Remove this comment when you are done.

- Keep every heading, in this order, and every column. Where a section has nothing to say, write "None." so that a missing section is never taken for a clean one.
- Take every number from the log. Write a length of time as "18 min 31 s" and a clock time as "22:07 UTC".
- Result is one of: pass, fail, unfinished, not run.
- Mark is one of: seen fixed; fixed, not seen; handed over; left.
- A table cell is a few words. What needs a sentence goes under the table.
- Leave out private details: account names, tokens, anything an agent's screen showed about the user.
-->

**In one line:** N of N cases passed. N findings, N seen fixed. The machine is clean, or N things are left.

| | |
| --- | --- |
| Run | START to END, LENGTH, by SESSION |
| Skills under test | REPOSITORY at COMMIT, and at COMMIT when the run ended |
| Agents | Main: AGENT, MODEL. Builder: AGENT, MODEL. Reviewer: AGENT, MODEL. Second reviewer: AGENT, MODEL, or none. Final checker: AGENT, MODEL |
| Git host | Which one, or none: a bare repository stood in for it |
| Log | FOLDER |

## Cases

| # | Case | Result | With the workflow | Given to an agent directly | Done by hand |
| --- | --- | --- | --- | --- | --- |
| 1 | WHAT THE USER DID, in PROJECT | pass | TIME to hand-over | TIME, same result or not | N things |

One short paragraph for each case that is not a pass: what happened, the evidence, and what it would have cost a user.

## Reviews

| Case | Reviews | Findings | Real faults | Time they added |
| --- | --- | --- | --- | --- |
| 1 | N | N | N | TIME |

One line for each finding a review raised that mattered, and one for each that was wrong.

## Findings

| # | Case | What a user would not accept | Cost | Change to the skills | Mark |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | WHAT HAPPENED | TIME, or what was lost | FILE: what it says now (COMMIT) | seen fixed |

## Not run

- CASE: why.

## Usage

Only where a tool on the machine records agents' sessions. Otherwise "Not recorded."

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

Each thing left on the machine, with the reason:

- WHAT: why.

## Yours to decide

1. THE DECISION. Recommended: WHAT, and why.

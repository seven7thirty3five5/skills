# Benchmark tasks

For a case that uses a task from a public benchmark. Use only a benchmark's official source, and list what you downloaded in the log.

## A task that is a bug in a real project

SWE-bench Verified is one such benchmark: 500 tasks, published as the dataset `princeton-nlp/SWE-bench_Verified`. Each row names a repository, a base commit, the problem statement, a test patch, and two lists of tests: those that must go from failing to passing, and those that must keep passing. The row also holds the real fix. Never open it during a case.

1. **Set the project up.** Clone the repository from its official home at the row's base commit. Make it runnable: older checkouts need an older interpreter and pinned versions of what they depend on. A check command that runs the test files near the change is enough, because a whole suite can take longer than the case.
2. **Give the workflow the problem statement and nothing else:** not the fix, not the test patch, not the names of the tests. Run it as a single issue.
3. **Grade it yourself.** In a throwaway worktree of the branch that was handed over, apply the row's test patch, take the other test files from the base commit, and run the named tests. The task is resolved when every test in both lists passes. Some test names in the dataset are cut short at a space, so compare those by how they begin.
4. **Say how it was graded.** The benchmark's own harness runs each task in a container. A grade by hand, without it, is not an official score.

## The comparison

Give the same problem statement to one agent directly, in a fresh clone at the same commit, and grade it the same way. Write both times and both results in the log. Where the two results differ, look at what the workflow's reviewer caught or missed.

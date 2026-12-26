# Benchmark tasks

For a case that uses a task from a public benchmark. Use only a benchmark's official source, and list what you downloaded in the log.

## A task that is a bug in a real project

SWE-bench Verified is one such benchmark: 500 tasks, published as the dataset `princeton-nlp/SWE-bench_Verified`. Each row names a repository, a base commit, the problem statement, a test patch, and two lists of tests: those that must go from failing to passing, and those that must keep passing. The row also holds the real fix, in a column of its own. Drop that column with a script before you look at a row, so that no careless print shows it.

1. **Set the project up.** Take the repository from its official home at the row's base commit: fetch that commit alone, and remove the remote afterwards, so that no agent can fetch the real fix. Make it runnable: older checkouts need an older interpreter and pinned versions of what they depend on. A check command that runs the test files near the change is enough, because a whole suite can take longer than the case.
2. **Give the workflow the problem statement and nothing else:** not the fix, not the test patch, not the names of the tests. Say that you want a review: without that word most of these go to one agent alone, and there is nothing to compare.
3. **Grade it yourself.** In a throwaway worktree of the branch that was handed over, apply the row's test patch, take the other test files from the base commit, and run the named tests. The task is resolved when every test in both lists passes. Use the project's own test runner where the names come from one. Some test names in the dataset are cut short at a space, so compare those by how they begin, and a name can hold a path from the benchmark's own container, which never matches here.
4. **Grade the untouched base commit first.** None of the first list may pass there, and all of the second must. If that is not what you get, the fault is in your grading, and an agent would have been blamed for it.
5. **Say how it was graded, and what a failure means.** The benchmark's own harness runs each task in a container. A grade by hand, without it, is not an official score. A model may have seen the real fix before. And a named test may ask for more than the problem statement does: when a task comes out unresolved, say which test failed and whether the statement asks for what it checks.

## The comparison

Give the same problem statement to one agent directly, in a second copy of the project set up the same way, its remote removed too, and grade it the same way. Write both times and both results in the log. Where the two results differ, look at what the workflow's reviewer caught or missed.

# Benchmark tasks

Read this for a case that uses a task from a public benchmark. Use only the official source of a benchmark. List what you downloaded in the log.

## A task that is a bug in a real project

SWE-bench Verified is one such benchmark: 500 tasks, published as the dataset `princeton-nlp/SWE-bench_Verified`. Each row names:

- a repository
- a base commit
- the problem statement
- a test patch
- two lists of tests: the tests that must change from failing to passing, and the tests that must continue to pass.

The row also holds the real fix, in its own column. Before you look at a row, remove that column with a script, so that no careless print shows the fix.

1. **Set up the project.** Take the repository from its official home at the base commit of the row. Fetch that commit alone, and remove the remote afterwards, so that no agent can fetch the real fix. Make the project runnable: older checkouts need an older interpreter and fixed versions of their dependencies. A check command that runs the test files near the change is enough, because a full test suite can take longer than the case.
2. **Give the workflow the problem statement and nothing else.** Do not give it the fix, the test patch or the names of the tests. Say that you want a review. Without that word, most of these tasks go to one agent alone, and there is nothing to compare.
3. **Grade the result yourself.**
   - In a temporary worktree of the branch that was handed over, apply the test patch of the row.
   - Take the other test files from the base commit, and run the named tests.
   - The task is resolved when every test in both lists passes.

   Use the project's own test runner if the test names come from one. Some test names in the dataset are cut short at a space. Compare those by their first characters. A name can hold a path from the benchmark's own container, which never matches here.
4. **Grade the unchanged base commit first.** No test of the first list may pass there, and all tests of the second list must pass. If you get a different result, the fault is in your grading. Without this check, you would blame an agent for that fault.
5. **Say how you graded, and what a failure means.** The benchmark's own harness runs each task in a container. A grade by hand, without the harness, is not an official score. A model may have seen the real fix before. A named test may also ask for more than the problem statement. When a task is not resolved, say which test failed and whether the statement asks for what that test checks.

## The comparison

Give the same problem statement to one agent directly, in a second copy of the project. Set up the copy in the same way, with its remote also removed, and grade it in the same way. Write both times and both results in the log. If the two results differ, look at what the reviewer of the workflow found or missed.

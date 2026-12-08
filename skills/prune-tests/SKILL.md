---
name: prune-tests
description: "Cut the test suite to the smallest set that kills every mutant it kills today. Use for /prune-tests."
disable-model-invocation: true
---

Delete every test in the repo that catches no bug another test doesn't already catch. That includes the fixtures, golden files, mocks and helpers that only those tests use. Aim to cut the suite's runtime and test count by 10x without letting a single bug through that it catches today.

Start with a full kill matrix: every mutant against every test that reaches it, recording all the tests that kill it, not just the first. Most mutation tools stop at the first kill by default (PIT needs `fullMutationMatrix`), and a first-kill report can't show which tests are redundant. Where no tool exists, inject faults by hand: flip conditions, drop calls, change off-by-ones, return early. Use per-test coverage to skip pairs that can't kill, and don't mutate logging or other code no test should assert on. Build the matrix twice and drop kills that differ between runs; those come from flaky tests. Count a kill only when an assertion fails, not when the test times out or crashes.

Treat the matrix as a weighted set cover with each test's runtime as its cost. Keep the essential tests first, the ones that are the only killer of some mutant, and name that mutant for each. Cover the remaining mutants greedily, or exactly with an ILP solver if the matrix is small. When two tests kill the same mutants, keep the faster one. Delete the rest; don't rewrite them.

Some tests kill nothing because they check what the tool doesn't mutate: config, SQL, templates, concurrency, performance, real service calls. Don't delete them. List them as out of scope, not redundant.

Prove it with a before/after table of test count, runtime and mutation score over the same mutants. The score has to be equal or higher. Run the kept suite in random order and with each test alone, to catch tests that only passed because a deleted test set up their state. Some mutants survive every test; list them as gaps, marking any that look equivalent to the original, rather than writing new tests. If you can't reach 10x, say which tests are slow but are the only ones that catch their bug.

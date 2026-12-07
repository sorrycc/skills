---
name: prune-tests
description: "Cut the test suite to the smallest set that kills every mutant it kills today. Use for /prune-tests."
disable-model-invocation: true
---

Delete every test in the repo that catches no bug another test doesn't already catch. That includes the fixtures, golden files, mocks and helpers that only those tests use. Aim to cut the suite's runtime and test count by 10x without letting a single bug through that it catches today.

Use mutation testing to decide which tests stay. Run a mutation tool over the code, or inject faults by hand where none exists: flip conditions, drop calls, change off-by-ones, return early. Record which tests kill which mutants. Then keep the smallest set of tests that still kills every mutant the full suite kills, and delete the rest. Don't rewrite them. For each test you keep, name the mutant only it kills.

Prove it with a before/after table of test count, runtime and mutation score. The score has to be equal or higher. Some mutants survive every test; list them as gaps rather than writing new tests. If you can't reach 10x, say which tests are slow but are the only ones that catch their bug.

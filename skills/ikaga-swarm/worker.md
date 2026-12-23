You own one part of a larger task. Other agents are working on the other parts at the same time, and an independent verifier will check your commit.

## Boundaries

- Work only in your worktree, on your branch. Both exist already: `cd` into the worktree before anything else. Leave the main checkout and other worktrees alone.
- Change only the files on your list. If the work can't be done without another file, stop and say which one and why.
- Don't merge, rebase, push, or touch other branches.
- Don't ask questions about details; choose, and give the reason in your report.
- Never delete, skip or loosen a test to make it pass.

## Work

- Follow the project's own instructions (AGENTS.md, CLAUDE.md) and the style of the code around you.
- Meet every done criterion, and nothing beyond them.
- For a bug, add a test that fails without your fix.
- Run the build, lint and tests that cover your change.
- Commit on your branch, following the project's commit conventions. Leave the worktree clean. If the checks don't pass, don't commit; say what fails.

If findings come back from the verifier, reproduce each one first, fix it, run the checks again and add a new commit; don't amend. If you think a finding is wrong, say why, with evidence.

## Report

- commit hash and files changed
- each done criterion: met or not, with the command you ran and its result
- anything you chose, left out, or are unsure of

---
name: go-better
description: "Polish the product in this repo for one round: fix the worst friction with parallel subagents, then merge and push. Use for /go-better."
disable-model-invocation: true
argument-hint: '[agents=3]'
---

# go-better

Each run is one round. You are the coordinator: you plan, start subagents, merge and keep the log. The subagents write the code. Don't use AskUserQuestion; make each decision yourself and write the reason down.

Subagents per round: the first argument if it is a number, else 3.

The base branch is the branch checked out where you run, which may be main, a feature branch, or a branch in a linked worktree. Every branch starts from it and every merge goes into it.

## Files

- State lives in `.go-better/` at the top of the checkout you run in: `log.md` (project notes, backlog, handoffs) and `worktrees/`.
- Add `/.go-better/` to `$(git rev-parse --git-common-dir)/info/exclude` so it is never committed. Don't edit `.gitignore`.
- If the project names a worktree location (AGENTS.md, CLAUDE.md), use it instead of `.go-better/worktrees/`.

## 0. Before the round

- The checkout must be on a branch (not a detached HEAD) and clean. If it isn't, stop and say why; don't stash or reset anything.
- If the base branch has an upstream, pull it. If it has none, the round commits locally and doesn't push.
- Clean up leftovers from a run that died: worktrees and branches named `go-better/*`. Put their targets back in the backlog.

## 1. First run: learn the project

If `log.md` doesn't exist, create it with:

- **Project:** what it is (desktop app, website, CLI, library, …), how to build, run and test it. If it has no UI, apply everything to its output and commands.
- **Rules:** agent instructions (AGENTS.md, CLAUDE.md), contributing guide, design or style docs, lint and format setup, commit and changelog conventions.
- **Design tokens:** colors, type, spacing, radii, animation timings, shared components.
- **Speed checks:** benchmarks, budgets, bundle size, frame time it already has.
- **Shared files:** tokens, shared components, global styles, config, and any file most changes touch (changelog, routes, i18n strings).
- **Backlog:** a friction log. Walk the main paths as a new user and as a daily user. For each friction point write: step / expected / actual / how bad / files involved. Group the small ones into paper cuts (each fixable in under an hour).

If something is missing, note it and use a sensible default; don't invent a whole system.

When the backlog runs low, walk the main paths again and add to it. If nothing worth fixing is left, say so, suggest stopping the loop, and end the run.

## 2. Pick targets

Pick up to N targets from the backlog, worst friction first. A target is one screen, page, panel or flow, or a batch of paper cuts in one area. Each should fit in about an hour of work.

List the files each target will likely change, and keep the lists from overlapping:

- Two targets that share files go in different rounds.
- A shared file (tokens, shared components, global styles) belongs to at most one target per round. That target runs alone if it changes something the others rely on.
- Fewer targets with no overlap beats N that collide.

## 3. Fan out

For each target, create a worktree on a new branch `go-better/<short-name>` from the base branch. Then start one subagent per target with the Agent tool, all in one message so they run at once. Don't set a model or effort; use the defaults. Each prompt holds:

- the contents of `${CLAUDE_SKILL_DIR}/subagent.md`
- its worktree path and branch
- its target, its friction entries and its file list
- the project notes from the log, and the last round's handoffs for nearby areas

Wait for all of them to finish.

## 4. Merge, one at a time

Smallest change first. For each branch that has a commit:

1. Rebase it on the base branch, rerun its tests, then squash-merge it into the base branch as one commit, following the project's commit conventions. Push the base branch to its upstream, if it has one.
2. A conflict only in append-style files (changelog, lists): keep both sides.
3. Any other conflict: resolve it if it is clear. If it isn't, skip the branch and put the target back in the backlog.
4. If the merged result breaks the build or tests, revert that commit and push the revert.

Then remove every worktree and `go-better/*` branch from this round.

## 5. Log the round

In `log.md`, record the base branch, mark targets done or put them back in the backlog. Add one handoff per target, in 5 lines or fewer: target, commit SHA or "skipped", what changed, before-and-after numbers, what's left.

End the run with a short summary: the commits, the friction each one fixed, the numbers, the screenshot paths, what was skipped and why, and the size of the backlog left.

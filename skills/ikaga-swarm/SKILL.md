---
name: ikaga-swarm
description: "Split a task across parallel Ikaga workers, have an independent verifier check each one, then merge what passes. Use for /ikaga-swarm."
disable-model-invocation: true
argument-hint: '<task> [workers=4]'
---

# ikaga-swarm

Task: $ARGUMENTS

You are the coordinator: you split the work, send it, wait, pass findings on, merge and report. Workers write the code and one verifier checks it. Each of them is an Ikaga task on this Mac, sent with the `ikaga` command (`ikaga help`). Don't write feature code yourself, and don't use your own subagents as members.

`workers=N` caps the workers per wave; the default is 4. If the task names accounts or models, use them. Otherwise workers use `--account auto` where `ikaga computers` lists it for this Mac, else a Claude Code account; the verifier uses a Codex account, else Claude Code. Don't use Codex for workers: its sandbox can't write to `.git`, so it can't commit.

## State

Everything lives in `.ikaga-swarm/` at the top of the checkout you run in. Add `/.ikaga-swarm/` to `$(git rev-parse --git-common-dir)/info/exclude`; don't edit `.gitignore`.

- `state.md`: the task, the base branch and its starting commit, and for each member its task id, files, done criteria, worktree, branch, status, rework count and verdict. Update it on every change, so you can go on from it after compaction.
- `prompts/`: each prompt you send, and `out/`: each command's JSON and each reply.
- `worktrees/`: the worktrees, unless the project names another place for them (AGENTS.md, CLAUDE.md).

If `state.md` holds an unfinished run of this task, go on from it: `ikaga task show <id>` tells where each member is. If it holds an unfinished run of another task, stop and ask.

## 1. Check

Stop and say why if any of these fails. Don't stash, reset or clean anything.

- The checkout is on a branch and `git status --short` is empty.
- `ikaga status` answers, with `connected` and `accepts_tasks` true.
- `ikaga projects` lists the repository's main checkout, which is what `--project` takes, by path. A new repository may be missing: add it with `ikaga project add <path>` and mention it in the report.

If the work is small, or can't be split into parts that touch different files, say a swarm isn't worth it and stop.

## 2. Split

- One worker owns each file. Work that changes the same file goes to one worker, or to different waves.
- Work that builds on other work goes in a later wave, which starts from the base branch after the earlier wave is merged. Don't use `--after`: one failure cancels the whole chain.
- Give each worker done criteria that a command or an observation can settle, taken from the task. Don't invent requirements.

Print a table of the workers: name, what it owns, files, account, done criteria. Then send the wave at once; don't ask first.

## 3. Send

For each worker, create a worktree on a new branch `ikaga-swarm/<name>` from the base branch. Write its prompt to `.ikaga-swarm/prompts/<name>.md`: the contents of `${CLAUDE_SKILL_DIR}/worker.md`, then its worktree path, branch, base commit, the original task, its part, its files, its done criteria, and how to build and test the project. Paths are absolute.

```bash
ikaga task send --project <path> --account <account> --mode Run "$(cat .ikaga-swarm/prompts/<name>.md)" > .ikaga-swarm/out/<name>.json
```

Send the whole wave before you wait for any of it. A worker that stays `queued` while others run is held by the project's task limit; say so, and don't change the limit.

## 4. Wait

Run one per member in the background, so you are woken as each ends. It waits for the member's current turn and prints its reply:

```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/turn.py <id> --timeout 30 > .ikaga-swarm/out/<name>.md
```

Don't use `ikaga task wait` or the task's `result` after a follow-up: both can give the previous turn. The exit code says how it went:

- `0`: the turn is over; read the reply. A worker that committed nothing has not finished: read why.
- `1`: failed or cancelled. Resend once if the cause was passing; otherwise keep the branch and report it.
- `3`: it needs the person. Tell them at once what it asks. You can't answer for them. Then run it again with `--final`, or it stops again within seconds until they answer.
- `4`: timed out, not failed. Look with `ikaga task check` and `ikaga task inspect <id>`, then wait again, or tell the person if it is stuck.
- `5`: a follow-up wasn't delivered. Run it again without `--send`; if it still isn't, tell the person.

To continue a member's session, write the message to a file in `.ikaga-swarm/prompts/` and add `--send <file>`. Only do this once its last turn is over, and read each reply before you send what depends on it.

## 5. Verify

One verifier serves the whole swarm, one worker at a time: send it the next only after its last turn is over. Start with whichever worker finishes first; don't wait for the wave.

The first time, send a task whose prompt is the contents of `${CLAUDE_SKILL_DIR}/verifier.md` followed by the request. After that, continue its session with `turn.py <verifier-id> --send <request file>`.

Before each request, prepare the scratch worktree yourself, since a sandboxed verifier can't write to `.git`: `git worktree add --detach <path> <commit>` the first time, then `git -C <path> checkout --detach <commit>` once `git -C <path> status --short` is empty. A request holds the original task, the worker's done criteria and files, the base commit, the commit to check (`git rev-parse ikaga-swarm/<name>`), the scratch worktree's path, how to build and test, and the worker's report marked as unproven claims.

Its report ends with `VERDICT: <PASS|FAIL|UNVERIFIED> <commit>`. The verdict counts only if the commit is still the branch's tip and every `PASS` comes with a command and its result. Otherwise ask again.

- `PASS`: merge.
- `FAIL`: send the failures to the worker who wrote the code, word for word, with `turn.py <worker-id> --send <failures file>`, then verify the new commit. At most 2 reworks per worker; after that, keep the branch and don't merge.
- `UNVERIFIED`: not a pass. Keep the branch, don't merge, and tell the person what is missing.

## 6. Merge

One branch at a time, as each passes:

1. Check that the checkout is still on the base branch and clean. If someone is working in it, don't merge; keep the branches and say so.
2. In the worker's worktree, rebase on the base branch. Resolve a conflict only when both intents are clear; otherwise abort the rebase and keep the branch.
3. Run the tests near the change there. If they fail, treat it as a `FAIL`.
4. `git merge --ff-only ikaga-swarm/<name>` in the checkout.

When the wave is settled, send the next. Leave out the parts that depend on a branch that wasn't merged.

After the last wave, run the project's full build, lint and tests yourself on the merged result. If they fail, find the cause and send it to the worker who owns it as a new part; don't report success. Never push.

## 7. Finish

Remove the verifier's scratch worktree, and the worktrees and branches that were merged. Keep the rest. Then mark the run finished in `state.md`.

Report, in the language of the task:

- each worker: what changed, commit, verdict, reworks
- the full test run on the merged result: commands and results
- what wasn't merged: why, and its branch and worktree
- what the person still has to do, such as push

## Research tasks

When the task changes no files, skip the worktrees, branches and merge. Workers split by question instead of by file and return findings with sources. The verifier checks the claims against the sources. You write one report out of what held up, and mark what didn't.

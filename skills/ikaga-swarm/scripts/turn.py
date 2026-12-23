#!/usr/bin/env python3
"""Wait for an Ikaga task's current turn to end, and print what its agent said.

    turn.py <task-id> [--send FILE] [--timeout MINUTES] [--final]

--send first sends FILE's text as a follow-up in the task's session, once its
last turn is over. Without it, waits for the turn going on, or gives the last
one's reply again.

`ikaga task wait` alone isn't enough after a follow-up: it can return at once
with the task as it was before, and the task's own `result` stays that of its
first turn. A follow-up's reply is in its message.

Exit codes: 0 the reply is on stdout; 1 the task failed or was cancelled;
2 bad usage or ikaga failed; 3 it needs the person (--final waits on through
that); 4 timed out; 5 the follow-up wasn't delivered.
"""

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone

OVER = ("done", "failed", "cancelled")
SETTLE = 10  # seconds after a turn ends before a follow-up is safe to send
PERSISTS = 15  # seconds a call for the person lasts before it counts: an agent starting may raise one that passes
UNDELIVERED = 240  # seconds a follow-up may wait to be given to the agent


def fail(code, text):
    print(f"turn.py: {text}", file=sys.stderr)
    sys.exit(code)


def ikaga(*args):
    return subprocess.run(["ikaga", *args], capture_output=True, text=True)


def show(task_id):
    for attempt in range(4):
        out = ikaga("task", "show", task_id)
        if out.returncode == 0:
            return json.loads(out.stdout)
        time.sleep(3 * (attempt + 1))
    fail(2, out.stderr.strip())


def current_message(task):
    """The message whose turn is the task's last, None for its prompt's."""
    for m in reversed(task.get("messages") or []):
        if m["mode"] in ("follow_up", "queue"):
            return m
    return None


def seconds_since(stamp):
    # Mon gives nanoseconds, which fromisoformat doesn't read.
    at = datetime.strptime(stamp[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    return (datetime.now(timezone.utc) - at).total_seconds()


def send(task_id, text):
    task = show(task_id)
    if task["status"] not in OVER:
        fail(2, f"task {task_id} is {task['status']}: wait for its turn to end first")
    if task.get("finished_at"):
        time.sleep(max(0, SETTLE - seconds_since(task["finished_at"])))
    out = ikaga("task", "queue", task_id, text)
    if out.returncode != 0:
        fail(2, out.stderr.strip())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("task_id")
    p.add_argument("--send", metavar="FILE")
    p.add_argument("--timeout", type=float, default=30, metavar="MINUTES")
    p.add_argument("--final", action="store_true")
    a = p.parse_args()

    if a.send:
        with open(a.send, encoding="utf-8") as f:
            send(a.task_id, f.read())

    deadline = time.monotonic() + a.timeout * 60
    needed_since = None
    while True:
        task = show(a.task_id)
        message = current_message(task)
        status = task["status"]
        if status in ("failed", "cancelled"):
            fail(1, f"task {a.task_id} {status}: {task.get('error') or 'no reason given'}")
        if status == "done":
            reply = message["result"] if message else task["result"]
            if reply:
                print(reply)
                return
            if message is None:
                fail(1, f"task {a.task_id} is done but said nothing")
        if message and not message["sent_at"] and seconds_since(message["created_at"]) > UNDELIVERED:
            fail(5, f"the follow-up to {a.task_id} wasn't delivered in {UNDELIVERED} s")
        if time.monotonic() >= deadline:
            fail(4, f"timed out: task {a.task_id} is still {status}")

        # Blocks until something changes, at most 30 s; may return early.
        args = ["task", "wait", a.task_id, "--timeout", "30s"]
        out = ikaga(*args, *(["--final"] if a.final else []))
        if out.returncode == 0 and not a.final:
            seen = json.loads(out.stdout)
            waits_go = seen["status"] == "awaiting_go"
            if seen["status"] in OVER or not (waits_go or seen.get("attention") or seen.get("requests")):
                needed_since = None
            elif needed_since is None:
                needed_since = time.monotonic()
            elif time.monotonic() - needed_since >= PERSISTS:
                print(json.dumps({k: seen.get(k) for k in ("status", "attention", "requests")}, ensure_ascii=False, indent=2))
                fail(3, f"task {a.task_id} " + ("waits for Go" if waits_go else "needs the person"))
        else:
            needed_since = None
        time.sleep(3)


if __name__ == "__main__":
    main()

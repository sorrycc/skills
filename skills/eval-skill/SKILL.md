---
name: eval-skill
description: "Eval a skill or a change to it with blind runs and cross-family judges, then promote, trim or reject. Use for /eval-skill."
disable-model-invocation: true
argument-hint: '<skill> [change to test]'
---

Eval this skill, or the change to it: $ARGUMENTS

1. **Preregister.** Decide what the skill is for and how to tell it worked. Arms: control, the change, leave-one-out ablations, a no-skill placebo, and an A/A arm (control against itself). Tasks: real past invocations where you can find them, including one where the skill could overreach; split them into dev and held-out. Use code-based graders where you can and a short pass/fail rubric for the rest. Show me the plan, wait for my edits, then freeze it.
2. **Isolate.** Run each trial in a clean sandbox: no project instructions, no sibling arms, nothing that says eval, test or judge. Stub real side effects.
3. **Run** every arm on every task, k ≥ 2 trials.
4. **Grade** the outcome with code first, then blind model graders from at least two families, with A/B order swapped. Calibrate the graders on a few of my labels. When they disagree, fix the rubric before the skill.
5. **Read** the transcripts. Confirm each trial followed its arm; failed trials count against it.
6. **Improve** on dev only. Turn failure patterns into a new variant, as principles rather than patches. Stop when the paired gain over control is inside the A/A gap.
7. **Report** held-out results once: the paired difference from control with a CI, pass^k, and tokens. Recommend promote, trim or reject, with blind before/after pairs for me. Save the suite as a regression eval to rerun on new models. If no-skill ties control, propose deleting the skill.

For text-output skills, `${CLAUDE_SKILL_DIR}/scripts/` has a ready harness. Its file headers explain how to use it.

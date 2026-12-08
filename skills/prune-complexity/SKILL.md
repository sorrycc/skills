---
name: prune-complexity
description: "Question every abstraction and cut lines and branches by 3-10x, with strict types and unions. Use for /prune-complexity."
disable-model-invocation: true
---

Treat every abstraction in the codebase as something that has to justify itself: each module, layer, interface, helper, config option and code path. For each one, ask whether the problem it solves still exists, and delete or merge it if not. Aim to cut lines of code and branches by 10x. A 3x cut is the floor. Anything less means the design hasn't been rethought yet.

Model state as discriminated unions so illegal states can't be represented. Use strict types throughout, with no `any`, casts or optional-everything structs. Wherever possible, replace conditionals with data and exhaustive matches.

Look up the current lint rules for AI-written code: duplication, dead code, needless indirection, defensive checks, comment noise. Turn on the strictest set the language supports. Fix what they flag; don't suppress it.

Before you start, measure LOC and cyclomatic complexity with a tool, and measure them again at the end. To count as proof, the change must:
- keep the existing tests passing unchanged
- pass the type checker in strict mode with zero escape hatches
- pass the linter with zero warnings
- report before and after numbers for each area

Make the changes yourself; don't just list them. Wherever an area can't reach 3x, say what blocks it, such as essential complexity or an external contract, and show the smallest version that's left.

---
name: prune-complexity
description: "Cut accidental complexity 3-10x with strict types, exhaustive unions and behavior-preserving refactors. Use for /prune-complexity."
disable-model-invocation: true
---

Remove the accidental complexity in this codebase and keep only what's essential. Every module, layer, interface, helper, option and code path has to earn its place. Inline anything that adds indirection without hiding anything. Delete speculative generality: code built for a need that never came. Aim for 10x fewer lines and 10x lower cyclomatic complexity; 3x is the floor.

Make illegal states unrepresentable. Model state as discriminated unions with exhaustive matching, and parse input into precise types once at the boundary instead of validating it everywhere. Allow no escape hatches: no `any`, casts, unchecked nulls or optional-everything structs.

Turn on the strictest lint config the language has, plus rules aimed at AI-written code: duplication, dead code, needless indirection, defensive checks, comment noise. Fix what they flag; never suppress it.

Make every change a behavior-preserving refactoring. Before you start, pin current behavior with characterization tests at the public boundary, and measure lines and cyclomatic complexity with a tool. You're done when those tests pass, the type checker passes in strict mode, the linter reports zero warnings, and you've reported before and after numbers for each area. Tests of internals you delete can go with them.

Make the changes yourself. Where an area can't reach 3x, name what blocks it, such as essential complexity or a public API that callers depend on (Hyrum's Law), and show the smallest version left.

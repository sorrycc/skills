# Skills

A collection of my custom agent skills, distributed as a Claude Code plugin marketplace.

## Install

### Via plugin marketplace (recommended)

```
/plugin marketplace add sorrycc/skills
/plugin install cc-skills@cc-skills
```

Then run `/skills` to see everything that's available.

To pick up new skills later:

```
/plugin marketplace update cc-skills
```

### Via npx

```bash
npx skills add sorrycc/skills
```

## Skills

| Skill | Description |
|-------|-------------|
| [ambition](skills/ambition/SKILL.md) | Make a task far more ambitious, then rewrite the prompt. |
| [create-skill](skills/create-skill/SKILL.md) | Scaffold a new Claude Code skill directory and SKILL.md. |
| [eval-skill](skills/eval-skill/SKILL.md) | Eval a skill or a change to it with blind runs and cross-family judges, then promote, trim or reject. |
| [first-principles](skills/first-principles/SKILL.md) | Solve a stuck or high-stakes problem from checked facts instead of copied answers. |
| [frontend-rails](skills/frontend-rails/SKILL.md) | Build or polish a frontend page with a ready-made theme, then gate it in a browser. [Demo](https://sorrycc.github.io/frontend-rails/examples/) |
| [go-better](skills/go-better/SKILL.md) | Polish the product in this repo for one round: fix the worst friction with parallel subagents, then merge and push. Repeat with `/loop 2h /go-better`. |
| [go-faster](skills/go-faster/SKILL.md) | Make an app or website 10-100x faster on every path users wait on, proven by benchmarks. |
| [ikaga-swarm](skills/ikaga-swarm/SKILL.md) | Split a task across parallel Ikaga workers, have an independent verifier check each one, then merge what passes. |
| [prune-complexity](skills/prune-complexity/SKILL.md) | Cut accidental complexity 3-10x with strict types, exhaustive unions and behavior-preserving refactors. |
| [prune-dead](skills/prune-dead/SKILL.md) | Delete everything with no live path from a real entry point. |
| [prune-tests](skills/prune-tests/SKILL.md) | Cut the test suite to the smallest set that kills every mutant it kills today. |
| [review-like-cc](skills/review-like-cc/SKILL.md) | Review a diff for bugs the way Claude Code's /code-review does, with REVIEW.md support. |

## License

MIT — see [LICENSE](LICENSE).

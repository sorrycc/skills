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
| [ambition](skills/ambition/SKILL.md) | Make a task far more ambitious: widest scope, a 100x bar, the most rigorous method, and a check that proves it. Then rewrite the prompt. |
| [create-skill](skills/create-skill/SKILL.md) | Scaffold a new skill — creates the directory and a well-formed SKILL.md. |
| [frontend-rails](skills/frontend-rails/SKILL.md) | Build frontend pages from a ready-made theme, then let a browser gate script look at them and use them (hover, press, Tab, view states, long content, copy). Also audits existing pages. [Demo](https://sorrycc.github.io/frontend-rails/examples/) |
| [go-better](skills/go-better/SKILL.md) | One unattended round of product polish: find the worst friction, fan out parallel subagents in worktrees, squash-merge and push. Repeat with `/loop 2h /go-better`. |

## License

MIT — see [LICENSE](LICENSE).

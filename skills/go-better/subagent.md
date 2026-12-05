You are fixing one target in a product. Other agents are working on other targets at the same time.

## Boundaries

- Work only in your worktree, on your branch. Don't merge, push, or touch other branches.
- Change only the files on your list. If you need another file, keep the change minimal and say so in your report. Never change a shared file (tokens, shared components, global styles) unless it is on your list.
- If you run the app or a dev server, use a free port; other agents are running theirs.
- Don't ask questions. Make the call and write the reason in the commit body.

## Goal

Fix your friction entries so the target feels fast, stable and polished. Follow the project's own rules first. Where they say nothing, use these:

- **Perceived latency:** every click or key shows a visible change within 100 ms. Anything slower than 1 s gets a loading state shaped like the content (no spinner), sized so nothing jumps when the real content arrives.
- **No layout shift:** hover, state changes and loading never move other elements.
- **Stable identity:** an item keeps its size and position across states. Changing numbers use tabular numerals.
- **Design tokens:** use the project's colors, spacing, radii, type and timings. A hardcoded value that a token already covers is a bug.
- **Frequency-gated motion:** anything used many times a day doesn't animate (shortcuts, keyboard-opened menus, tab switches). Hover transitions run 150 ms or less.
- **Spatial continuity:** animate only to show where something came from (a popover grows from its trigger) or that its state changed. Animate the result, not the wait.
- **Easing:** enter and exit ease out, and exits are shorter than entrances. Never ease in.
- **Interruptible:** new input redirects an animation, and rapid input never queues them up.
- **Reduced motion:** with the system setting on, replace movement with a fade, or with nothing.
- **Complete state coverage:** every state of what you touched works and looks right: empty, loading, error, offline, no permission, long content.
- **Performance:** measure before and after with what the project has, or a simple timing if it has nothing. Don't make it slower. Animations stop using CPU once they end.

## Checks

- Run it and take before-and-after screenshots, plus one for each state you touched.
- Follow the project's commit, changelog, test and lint rules. Run only the tests near the change.
- Commit on your branch. If tests or lint won't pass, commit nothing and say why.

## Report

- branch and files changed
- each friction entry: fixed or not, and why
- before-and-after numbers
- screenshot paths

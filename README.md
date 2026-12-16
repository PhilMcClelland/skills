# Skills

Agent skills for designing and building UI with agents. One so far; more as they're ready.

## product-design-context

**Agents build the median interface.** Give one a component library and everything comes out on-system, and nothing comes out specific to your product. It knows your Button, but it doesn't know your Offer.

A design system can't catch what goes wrong first. Kapil Gowru and Mathieu Legault, Fern's designers, describe an onboarding change whose backend logic moved while the screens kept their old order, which no longer made sense, and no token or component rule could flag it ([Rhizome: The Agentic Design System](https://buildwithfern.com/post/rhizome-design-system), 2026-12-15). That's a product-model problem.

**Teach it the product first.** The skill writes down what a component library leaves out: the objects people work with, the jobs they do with them, how things relate, which component plays which role, and the solutions you've already approved. Agents read it before they pick a component.

**Check the work against the jobs.** Machine checks first, then a fresh-context reviewer, then you. A mistake that comes back twice moves into a type, a lint rule, or a test, where prose can't be ignored.

[Read the skill →](skills/product-design-context/SKILL.md) · [Evidence](docs/evidence.md) · [Changelog](CHANGELOG.md) · [Experiment](https://github.com/PhilMcClelland/product-design-context-evals)

## Install

```bash
npx skills add PhilMcClelland/skills -g -a claude-code
```

For other agents, swap `-a claude-code` for `codex`, `cursor`, `github-copilot`, or `gemini-cli`. The skills are plain files: you can also copy `skills/<name>` into your agent's skills folder.

## Your own setup

product-design-context reads an optional folder outside the skill, so a reinstall won't wipe it: `~/.config/product-design-context/projects.md` (where each repo keeps its design context, and how to run its checks) and `owner.md` (who approves patterns).

## Credits

Built on Yesenia Perez-Cruz's product primitives, surfaces, and grammar, and Kaelig Deloumeau-Prigent's work on verification; see the skill's `references/`. The inspection loop and stacked-tells idea are adapted from [Brad Frost's skills](https://github.com/bradfrost/skills) (MIT, see `NOTICE`).

MIT licence.

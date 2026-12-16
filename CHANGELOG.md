# Changelog

## product-design-context

### Unreleased
- Review: a **NEW PATTERN** finding for additions the context doesn't cover yet (component, layout, control placement, motion, token, icon). It never blocks and feeds canonical candidates; findings carry file:line so later passes can report what was fixed. Adapted from Fern's Rhizome.
- `check_design_context.py`: a drift check. Each canonical's Source code is fingerprinted; when it changes, the entry is reported as possibly out of date until checked and acknowledged with `--ack`.
- CLAUDE.md block: the writing agent reviews its own diff before opening a pull request (the fresh-context review still runs).
- README: a motivating example from Fern of a failure only a product model catches.
- Note: the controlled experiment (product-design-context-evals) tests the version at commit b074161; these changes come after it.

### 2026-12-15
- First public release (renamed from design-memory).
- Added from a pilot experiment: Component roles in the surfaces template, a way in and out for every mode, layer tags (`[product]`, `[component]`, `[visual]`), canonicals rendered with the pieces they ship with, a named winner when rules conflict, and a reviewer whose BLOCKING findings must name a job from the brief. Evidence: `docs/evidence.md`.
- Corrected four pilot claims in the first release: where builds put the mode switch, how builders handled conflicting rules, what the model judge saw, and why the reviewer's blocks were all context rules.
- Moved the evidence out of the skill's references into `docs/evidence.md`, so agents don't load it.

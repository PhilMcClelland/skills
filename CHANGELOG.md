# Changelog

## product-design-context

### Unreleased
- `ai_tells.py` checks copy tells in Markdown too (docs, READMEs, captions), skipping code, quotes and link targets, with new rules for paired slogans, mirrored contrasts, "not X, it's Y", ", not a Y." endings, em-dash pauses, inflated vocabulary and throat-clearing. `scripts/test_ai_tells.py` holds worked examples, starting with the two phrases a design owner flagged on a README; future catches are added there first.
- New copy tell, a label with a disclaimer tacked on ("Demo, not part of the results.", a design owner's catch); two lines of the skill reworded to pass.
- Em dashes flag only as a chain (two or more in a line), as the reference list says; a single one is house style for many writers.
- Paired slogans need a contrast between two counts; plain repeated lists ("no SDK, no build step") pass.
- A lone em dash in a table cell ("nothing here") isn't flagged; two lines of the reviewer prompt reworded to pass.
- Quoted text ("…", “…”) is never flagged: direct quotes stay unaltered. The skill's own prose now passes the check ("A light needs evidence", "Report each light on its own", and two smaller rewrites; quotes untouched).
- Product-model additions from Phil, after Eric Evans's Domain-Driven Design (2003): a **Glossary** with words not to use (ubiquitous language), checked by `check_design_context.py --ui` in UI copy (JSX text, text props, locale JSON; regression test `scripts/test_check_design_context.py`); per primitive, **Actions** only where handling isn't obvious (can't be undone, needs a reason, frequent), **Saved together** only when one save spans objects (after Evans's aggregate: the rule that requires it), and **Named conditions** under Rules (after Evans and Fowler's specification). Untested: to be compared against the current template after the experiment's H3.
- `check_design_context.py`: a drift check, adapted from Kapil Gowru and Mathieu Legault's check:design-system at Fern (Rhizome). Each canonical's Source code is fingerprinted; when it changes, the entry is reported as possibly out of date until checked and acknowledged with `--ack`. Untested in a real repo so far: it addresses "hand-written agent docs rot", not a drift we've observed.
- README: a motivating example from Kapil Gowru and Mathieu Legault (Fern) of a failure only a product model catches.
- Considered and held: a reviewer category for new patterns, and a self-review before pull requests. Held until the experiment's review records show whether they're needed; the second is a prose rule of the kind agents treat as advice.
- Note: the controlled experiment (product-design-context-evals) tests the version at commit b074161; these changes come after it.

### 2026-12-15
- First public release (renamed from design-memory).
- Added from a pilot experiment: Component roles in the surfaces template, a way in and out for every mode, layer tags (`[product]`, `[component]`, `[visual]`), canonicals rendered with the pieces they ship with, a named winner when rules conflict, and a reviewer whose BLOCKING findings must name a job from the brief. Evidence: `docs/evidence.md`.
- Corrected four pilot claims in the first release: where builds put the mode switch, how builders handled conflicting rules, what the model judge saw, and why the reviewer's blocks were all context rules.
- Moved the evidence out of the skill's references into `docs/evidence.md`, so agents don't load it.

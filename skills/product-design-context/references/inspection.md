# Inspection and evals: is the design context working?

The Check step checks one change. This file checks a whole repo on a cadence, in two parts: **design-context health** (are the materials, context, entry point, gates and loop doing their job?) and **front-end health** (accessibility and contrast: real and worth knowing, but they say nothing about whether the design context works, so they get their own lights). Read it whenever someone asks to inspect, audit or health-check a repo's design context, or to eval it.

The loop is adapted from Brad Frost's `ds-inspection` skill (github.com/bradfrost/skills, MIT, read 2026-11-27; about two-thirds of the repo's commits are co-authored by Claude): "not inspected" instead of guessing, scoped claims, re-runs that gather evidence before reading the last score, and his generation test (one build to find where agents trip). His ten stations, automotive voice, course links and /100 total are left out. Revised the same day after a first run on snowlands, an arm's-length critique, and a decision to drop the controlled eval as a practice.

## Ground rules

1. **Every number has its command.** Write the exact command (grep, scan, axe run, script) behind each count into the report, so a re-run repeats it and the numbers compare. A count you sorted by hand is labelled "hand count" with the rule you used. Where a grep covers the whole tree, use it instead of sampling.
2. **Scope every claim.** "4 of the 9 Index screens I opened", not "the Index screens". End each station with what you did not look at.
3. **A light needs evidence.** A station you couldn't gather evidence for is **N/I** (not inspected), with what would unlock it. A command that fails because of this machine (a missing package, a busy port) is N/I for that check, with the fix; it doesn't count against the repo.
4. **Report each light on its own.** Red (broken or missing), yellow (drift or gaps), green (healthy). Don't add them up. A missing tool or team process alone makes a station yellow, not red; evidence of real harm found by running a tool makes it red.
5. **Judgment is labelled.** Where a light rests on model judgment rather than a command, write "judgment" beside it. A judgment-only green is at most *provisional green*.
6. **Re-runs go cold.** Gather all the evidence before opening the previous report, then compare. The change since last time matters more than the lights.
7. **Work-list items get stable IDs** (`S3-inferred-reasons`, `F1-viewport`) so the next run can diff them.
8. **A gap label must pick the fix.** Label a finding knowledge, coordination or judgment gap only when the label changes the first move (a rule or code, the CLAUDE.md block or process, a human gate). Otherwise leave it off.
9. **Look, don't touch.** Read the live board in the main checkout for card status without moving cards; use free ports for any server; change nothing in the repo.
10. **Surface, don't decide.** The inspection proposes candidates and open questions. It never promotes a canonical entry or settles a question (SKILL.md, canonical approval), and its work list becomes cards only after the design owner has seen the report.

## Part 1: design-context health

| # | Station | Asks | Evidence, best first |
|---|---|---|---|
| S1 | Materials | Is there one source of truth, and does shipped code use it? | Token lint / guard results; a grep for raw colours, radii and times in the UI source, counted in lines, excluding `var(--x, fallback)` fallbacks, tokens with alpha added, and data palettes surfaces.md names (tags, mana); a grep for raw `<button>`, `<input>`, `<select>` where a shared component exists |
| S2 | Product context | Do the product model, surfaces and canonical index cover what ships, and are they current? | `check_design_context.py` (errors, drifted citations, the `(inferred)` count); surfaces and primitives with no canonical example; whether surfaces.md has a Grammar section (recurring relationships and how each is drawn) and a Phases section; a sample of in-range citations opened by eye, since the script only catches lines past the end; each UI PR merged since the docs were last edited that changes or adds a rule and wasn't written up |
| S3 | Agent entry point | Will an agent find and follow the design context? | The CLAUDE.md block and AGENTS.md pointer: do the paths exist and the commands run, does it require lookups rather than recall, does it offer the small-change path? The repo's entry in `~/.config/product-design-context/projects.md`, if you keep one, for the repo: where it disagrees with the repo, that's a finding. Any design-tool connection (e.g. the Figma MCP): one test call, record only whether it works and whether the repo links a file it can see; never copy account details into the report |
| S4 | Gates | Which rules are enforced by code, and which are only written down? | Each rule in surfaces.md, brand.md and the product model's Rules, marked enforced (name the lint, type or test) or written-only; the written-only rules whose breaking would mislead a user are the station's top findings, each with a way to move it into code; the deterministic checks' results (CI's last runs on main count); the tells scan, reported as "ran, N hits", cross-checked against Known drift because it misses inline styles and some framework props |
| S5 | Loop health | Is judgment being captured as it happens? | Canonical entries without the owner's quoted words (`check_design_context.py` warns); open questions older than 30 days; review cards waiting more than a week; decisions.md entries since the last inspection; harvests after recent approved UI PRs (`git log`). Known drift with no card counts only from the second inspection on |
| S6 | Stumbles | Where do agents trip on the design context? | The findings log since the last inspection: count by rule and by prose vs code; prose rules that appear twice are the top findings, each with a way into code. No light: it's evidence for S2–S4, not a score |

## Part 2: front-end health

| # | Station | Evidence |
|---|---|---|
| F1 | Accessibility | A headless axe run on the stub or dev app at desktop and phone widths; a headless keyboard pass (focus visible on each tab stop). Critical findings on shipped pages make it red. Screen-reader experience is a human gate, never scored green here |
| F2 | Contrast | Contrast of each colour-token pair the UI uses for text and status, from the token source |

## Stumble test and findings log (how to know the design context works)

The question that matters here is not "does design context beat no context?" (a platform team's question, answered with controlled evals at real cost) but "which rules are agents breaking, and how do we stop that?". Two cheap sources answer it.

**Findings log** (`<design-context>/findings.md`, template `assets/templates/findings.md`). Every review on real work appends one line per BLOCKING or CONCERN finding: date, change (PR or commit), the rule, whether that rule lives in **prose** or **code**, and the fix. Over weeks this is the evidence, from real tasks: a prose rule that shows up twice is moved into code (a prop, type, lint rule or test); a rule that never shows up may not be needed.

**Stumble test.** After a substantial change to the design context, or when a repo's log is thin, run one build from a brief in the repo's `evals.md` (template `assets/templates/evals.md`; user intent, never components) in a throwaway worktree off `origin/main`, then a fresh-context review of it, and log where it tripped. It's a single build with no control arm, so it makes no claim about the memory's effect: it finds gaps, it doesn't measure. Prefer a brief with no canonical example, since that tests judgment rather than reuse. Keep outputs outside the repo, in a workspace folder of your own.

**Not a practice: the controlled eval.** Proving that design context changes agent output (a public claim, a write-up) needs several briefs, several builds per arm, a control with the docs removed, a score sheet written before building, a docs-free side-by-side judge and the reviewer's own noise measured: on the order of 20–30 builds. The 2026-11-27 trial showed that one build per arm can't separate the effect from builder and reviewer variance. Run it only as a deliberate project, once, never as part of an inspection.

## Outputs

- **Report** (`<design-context>/inspections/YYYY-MM-DD.md`, or the workspace for a trial): one line per station with its light, "judgment" where it applies, and the top finding, Part 1 first; then each station's findings with their commands and its not-inspected list; then the stumbles (S6); then the change since the last report.
- **Work list**: reds first, then yellows, each with its ID, station, evidence and first move. Filed as cards on the repo's board after the design owner has seen the report.
- **Cadence**: the inspection when a repo's UI work picks up after a gap, or roughly quarterly; a stumble test after substantial changes to the design context; the findings log continuously.

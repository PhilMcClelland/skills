# product-design-context: evidence

What the skill's newer rules rest on, and how strong each piece is. This file is for people; agents don't load it.

## Pilot experiment (2026-12)
A [controlled experiment](https://github.com/PhilMcClelland/product-design-context-evals) is comparing agent builds with and without this skill's design context, across several design systems. Its pre-registration, harness, tests and lab notebook are public there. Its pilot shaped the rules below. It was exploratory: about five builds per arm, one spec, and one builder model. Numbers will come with the full write-up; until then, read these as directions, not conclusions.

**The headline:** in the pilot, the design context didn't make builds more correct (every build passed the hidden tests), and a designer's blind picks didn't favour it. The rules below came from how builds failed, not from a measured win.

**Seen in the pilot**
- **Component roles are missing from design systems.** Builds rarely used tabs for a mode switch, and about a third of builds with the design context put it beside the search box, where it read as a filter. → Component roles in `surfaces.md`, and the reviewer's control check.
- **Layer the statements.** The statement builders took up most was "state isn't colour alone": an accessibility rule the design system should own. → Layer tags in `surfaces.md`.
- **Check canonicals in context.** A canonical table cell was fine alone and misaligned under its column header. → "Pieces it ships with", and a render in a real layout before approval.

**Reasoned from the pilot**
- **A mode needs a way in and out.** "Bulk edit is the same list, in counting mode" created a switch and said nothing about it. → Product-model States.
- **Rules that conflict need a winner.** "One save after review" and "small changes shouldn't nag" pulled against each other, and builders resolved it inconsistently. → Product-model Rules, and Harden.
- **The reviewer enforces whatever BLOCKING is defined as.** The old prompt defined BLOCKING as "breaks a surface rule or canonical presentation". Without a design context the reviewer said nothing could be blocking; with one, every block was a context rule, some protecting a real job and some not. → BLOCKING must name a job from the brief.
- **A model judge rewards completeness on its own.** Given only the brief and screenshots, never the design context, a model judge still preferred the builds that followed the context almost every time; a designer's blind picks barely agreed with it. It rewards feature richness without being told the rules. To compare builds, use blind human picks, and treat an unconstrained model judge's preference as a completeness score, not a quality score. A judge that credits only features serving a job the brief names is being tested.

**Open questions**
- **Do the reasons transmit?** A flat list of the same statements, with the reasons removed, was taken up about as well as the structured version. Whether the reasons improve quality is being tested. If they don't, keep reasons only where they change decisions.
- **Is the value in what the brief leaves out?** In the pilot the brief stated every rule, so the design context could only refine it. The stronger claim, being tested now on a spec whose brief leaves the domain rules out, is that the product model captures domain knowledge a brief omits.

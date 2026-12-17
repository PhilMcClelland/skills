# Yesenia Perez-Cruz on designing with AI: the reasoning behind this skill

Researched 2026-11-17 from her Substack essays, her conference talk and a public comment of hers. Read this when you need the *why* behind a rule, her exact vocabulary, or a source to cite.

## Who she is
Author of *Expressive Design Systems* (A Book Apart, 2019); led design systems at Vox Media and led Shopify's Polaris.

## The thesis, step by step
1. **Sameness is an architecture problem, not a creativity problem.** Component-first systems force varied data and tasks into identical boxes. "Everything works, but nothing is memorable."
2. **Agents amplify sameness.** Given only a component library, an agent produces the median interface: "the plateau of sad gray icons". "Calling this inventing is generous."
3. **Document product objects as well as UI parts.** Most design systems "document components, not the product objects those components serve" (her Into Design Systems talk, Mar 2026). Agents need *product primitives* (discount, order, paycheck, task) with their anatomy, states and relationships, plus *surfaces* that say how each object should appear for a given intent.
4. **Agents don't exercise judgment, so give them the reasoning.** A principle in claude.md ("a colour or container has to carry meaning") made the agent flag nearly everything. A decision tree based on density broke on mixed pages: "Density was an output of the work. I had documented the output, but not the reasoning that led to it."
5. **Examples beat prose, for domain-specific shapes.** "Real product examples had a bigger impact than any design principle or UI rule I wrote." Without them, "the agent reverted to generic forms and basic tables the moment things got complex." Tokens and prompt rules were enough where a general SaaS pattern fit; her refined shapes, like "treating a paycheck as an editable set of ledgers instead of a standard form", needed real references.
6. **Close the loop.** Trusted solutions live in local Figma files, in code and in people's heads. Bring them into the system with a label: "This is the trusted solution. This is the problem it solves. This is when to use it."
7. **Coherence covers structure and space too.** "We always hear about how visual inconsistency degrades a user experience, but structural incoherence can be even worse" (plateau post). Agents invent structure too: inline edit versus modal versus full page. Its navigational cousin, from a LinkedIn post (Sep 2026): when users can't tell "where they are, how far they've moved, or how to get back, that's spatial incoherence. And it can be even more disruptive than visual inconsistency."

## Her working model (Claude Code payroll prototype, Jul 2026)
Three layers: tokens and primitive components → canonical product solutions → claude.md.
The decision sequence she gives the agent:
1. Classify the surface: **Overview** (orienting), **Index** (finding and comparing), **Bulk edit** (entering or editing many), **Resource detail** (reading and editing one).
2. Classify the element's role: recognition marker, status indicator, control, or structural container.
3. Apply that surface's interaction, visual and token rules. Only Bulk edit edits inline; Resource detail edits in a sheet.
4. Match a canonical reference if one exists. Key rule: **a resource has one canonical presentation.** This stopped the agent from building a second, side-sheet summary of a profile.

**How she prompts, in her own words (a public LinkedIn comment, Aug 2026):** she defined roles for UI elements ("Sheets are for editing and previewing, Modals for confirmation dialogs") and, per surface, how editing should happen. Then she prompted with the *user intents and decision steps*, without naming components, and the agent "did a good job at using the right components without me naming them." Copy this: describe intent and decisions, and let the context files map them to components.

## Primitives and surfaces ("When the Output Becomes the Material", Nov 2025, and her Into Design Systems talk, Mar 2026)
- Standard **surface states** per object: Canvas (full editing), Summary (compact, for lists), Confirmation (compare changes before committing). Every object carries metadata for its list, micro and summary views so AI can compose them.
- **Context signals** pick the surface. *Mandatory* signals (can this user edit?) and *preferential* ones (do they edit often?). Design for the extremes.
- **The phase of work is a primitive**: brainstorm, draft, refine, publish. Actions signal the phase, e.g. rapid deletions mean exploring and methodical edits mean refining.
- **Grammar vs vocabulary**: the system team owns the grammar (patterns, templates, interaction logic); domain teams supply the vocabulary (fields, rules, behaviours).
- "Adapt, don't adorn." "Goal first, not component first." "In an intent-driven experience, the output becomes the new differentiating material." "A design system that helps you efficiently ship a confusing interface has no value."
- Talk demo: Claude given primitives and surfaces produced *design decisions*; without them it produced component picks.

## Design language as a product model (Aug 2026)
Product model (objects, states, actions, relationships) → vocabulary (signs with stable meanings: resource nouns, action verbs, semantic roles) → grammar (does structure come from shape, line or space, chosen by the relationship: sequential, linked, nested, comparative, changing) → how the product speaks (colour, type, motion as communication). Teaching an agent the visual system "might help an agent learn how your product looks, but it doesn't necessarily teach it how your product works" (LinkedIn, Jul 2026). "Composability creates room to shape. A design language teaches teams what to shape toward."

## Component triage ("Beyond the Plateau of Sameness", Nov 2025)
- **Accelerators**: unopinionated, low-level, few props, stable.
- **Differentiators**: opinionated, focused, product-specific compositions of Accelerators.
- **Diluters**: opinionated but unfocused. They bloat with props and edge cases and block differentiation.
- Measure diluters by prop count, override count, usage and complaints. Name primitives by role (PopoverTrigger, not TextField).
- Polaris example: Combobox rebuilt as a composable Accelerator, with CustomerPicker and CollectionPicker as Differentiators.
- **Conceptual integrity** in three tiers: data fidelity → aesthetic integrity (form fits the task) → selective excellence ("memorable peaks rather than uniform plateaus").

## Floor plans (Sep 2026)
Products outgrow their structure. Overlays such as modals and sheets misrepresented how big an action was, so Polaris deprecated the Sheet and flipped the layering so work surfaces behave like portable windows. "It's easier to rearrange furniture than it is to tear down walls." Start where the boundaries are unclear.

## Sources
- https://yeseniaperezcruz.substack.com/p/the-plateau-of-sad-gray-icons (2026-07-31)
- https://yeseniaperezcruz.substack.com/p/a-design-language-is-more-than-a (2026-08-06)
- https://yeseniaperezcruz.substack.com/p/has-your-product-outgrown-its-floor (2026-09-24)
- https://yeseniaperezcruz.substack.com/p/when-the-output-becomes-the-material (2025-11-19)
- https://yeseniaperezcruz.substack.com/p/beyond-the-plateau-of-sameness (2025-11-06)
- https://yeseniaperezcruz.substack.com/p/the-next-wave-of-design-systems-will (2023-03-18)
- https://www.intodesignsystems.com/agenda/product-primitives-design-system (talk, 2026-03-19)
- https://www.linkedin.com/posts/yeseniaperezcruz_theres-a-lot-of-conversation-right-now-about-activity-7488971096613085186-nbXJ (LinkedIn, 2026-07-31)
- https://www.linkedin.com/posts/yeseniaperezcruz_often-when-we-think-about-product-drift-activity-7508972348507701250--y2l (LinkedIn, 2026-09-24)

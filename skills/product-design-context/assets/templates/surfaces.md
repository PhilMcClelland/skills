# Surfaces: <project>

A surface is a region classified by the kind of work it supports. Classify the surface first; its rules then decide interaction, density and visuals. Each rule carries its reason, so it isn't misapplied, and a layer tag: `[product]` for meaning, `[component]` for which component expresses a role and where it attaches, `[visual]` for tokens, contrast and accessibility. Component and visual rules patch gaps in the design system's docs; push them upstream where the system is shared.

| Surface type | The work | Screens in this app |
|---|---|---|
| Overview | Orienting: what needs attention | <routes/components> |
| Index | Finding and comparing many | <…> |
| Bulk edit | Entering or changing many at once | <…> |
| Resource detail | Reading and editing one | <…> |
| Chrome / navigation | Wayfinding: where am I, where can I go, how far did I move | <nav, tab bar, global search> |
<!-- Add project-specific types (e.g. Immersive reader, Overlay-on-host) or replace the set. Chrome needs rules too: Back behaviour, what's global vs local, and where the current location shows. -->

## <Surface type>
- **Editing**: how it happens here (inline, sheet, page) and why.
- **Density**: expected density, and the task that drives it.
- **Primary action**: what it is and where it sits.
- **Element roles allowed**: recognition markers, status, controls, structural containers. Note which ones carry colour.
- **Never here**: things that don't belong, with the reason.
- **Canonical examples**: links into `canonical.md`.

## Cross-surface rules
- A resource has one canonical presentation. Summaries are derived from it, not redesigned.
- The same kind of edit opens the same way everywhere.
- Colour, containers and icons must carry a role (recognition marker, status, control, structural container, content); otherwise drop them.

## Component roles
Element roles say what a mark *is*. Component roles say which component expresses an interaction and what a control acts on, which it shows by where it sits. Design systems often leave this out, and agents then guess (Yesenia supplied hers: "Sheets are for editing and previewing, Modals for confirmation dialogs"). Write each one as the right result in place. Start from the product model's Actions: whether an action can be undone, how often it happens and whether it needs a reason decide its component and where it sits. Keep the defaults below unless the system says otherwise:
- `[component]` A view or mode switch is navigation: it sits with the views it switches (tabs or a segmented control above them), not in a toolbar beside an input. *Why*: placed beside the search box, it reads as a search filter.
- `[component]` A button acts on what's beside it. *Why*: proximity is how people read scope.
- `[component]` Never place a control where it can be read as acting on an input it doesn't act on.
- `[component]` Every mode has a stated way in and a way out (see the product model's States).
- `[component]` <Sheet / modal / inline / page>: <what each is for here, e.g. "sheets edit and preview one resource; modals only confirm">.

## Grammar
How this product draws the relationships that recur in it (see the product-design-context skill, `references/grammar-and-phase.md`). Device order: space, then line, then a container only when the group is an object the person acts on as one thing.

| Relationship | Where it appears | How it is drawn here | Why | Canonical |
|---|---|---|---|---|
| Comparative | <e.g. offers across stores> | <aligned columns, one baseline, winner marked once> | <the task is choosing> | <entry> |
| Changing | <e.g. price over time> | <sparkline behind the value> | <trend matters, not the exact history> | <entry> |
| Nested | <…> | <…> | <…> | <…> |
<!-- Also sequential, linked, independent where they occur. Delete rows the product doesn't have. -->

## Phases of work
Which phases this product has and what serves each. Skip any it doesn't have, and say so.
- **Explore**: <surfaces>; optimise for breadth, comparison, cheap undo.
- **Draft**: <surfaces, or "none">.
- **Refine**: <surfaces>; optimise for precision, density, keyboard paths.
- **Commit**: <where it happens>; show what will change before it does.

## Motion
Motion answers something: a press, a change the person caused, a value that changed under them, or a move between places. If nothing happened, nothing moves. Timings and curves come from `<motion tokens>`; never a raw number.

| Job | Where | Token | Why |
|---|---|---|---|
| Press feedback | <buttons, icon buttons> | <token> | A tap should feel like it landed before the result arrives |
| What changed, in place | <hover, selection, expand> | <token> | The eye sees which thing changed and that it came from the thing touched |
| A value changed under you | <live data, if any> | <token> | The only motion the person didn't cause; it marks news |
| Moving between places | <page change, dialogs, sheets, menus> | <token> | Shows whether you went somewhere or something opened over where you are |
| Work in progress | <skeletons, running jobs> | — | The only kind that loops, and only while something is running |

- One motion per action.
- Disabled and loading controls don't move on hover or press.
- Respect `prefers-reduced-motion`: keep the change, drop the travel.

## Known drift
Places where the code contradicts itself or these rules. Each entry has the location and the two behaviours. Fix them or settle them; don't copy either version.
- <`path`>: <behaviour A> vs <behaviour B>

## Open questions
Product-judgment calls for the design owner. Each comes with options and a recommendation. Once they answer, move it to `decisions.md`.
- <question>. Options: … Recommendation: …

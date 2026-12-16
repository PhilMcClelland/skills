# Product model: <project>

The objects people work with, and what the interface has to make understandable about them. Tokens live in <token source path>; this file is about meaning, not looks.

## Glossary
The product's words, used the same way in the UI and the code (after Evans's *ubiquitous language*, 2003): each term, its meaning, and the words not to use.
- **<Term>**: <meaning>. *Not*: <synonym>, <synonym>.
<!-- Keep the form `*Not*: a, b`; `check_design_context.py --ui <dir>` warns when a Not word appears in UI copy. -->

## <Primitive name>
- **What it is**: one sentence, in the user's words.
- **Anatomy**: the key fields, in order of importance. Mark the field that *identifies* it at a glance.
- **States**: the states it moves through, and what causes each transition. If a state is a *mode* of a surface ("the same list, in counting mode"), say how people enter and leave it. Or say why it doesn't need to be a mode.
- **Actions** (only where handling isn't obvious): actions that can't be undone, need a reason, or are frequent enough to stay inline; for each, how it's undone and what a mistake costs. They decide Component roles: a confirmation that names the effect, an inline control, a place for the reason.
- **Saved together** (only if one save spans objects): what must be saved as one, and the rule that requires it (after Evans's *aggregate*), e.g. "lines save with their invoice: the total must match them". Its review or confirmation sits at that save.
- **Relationships**: its parent, children and references (e.g. an offer belongs to a store and a printing), and the kind of each (comparative, sequential, nested, linked, changing), because the kind decides the structure (surfaces.md, Grammar).
- **Rules**: invariants the UI must respect, with the reason (e.g. "a price older than 24h is stale, because store stock changes daily"). Where two rules can conflict ("review before one save" vs "small changes shouldn't nag"), state the threshold and which one wins. Left open, builders resolve it inconsistently. **Named conditions** get one definition here (after Evans and Fowler's *specification*), e.g. "Overdue: sent, past due, something still owed", so every surface shows the same set.
- **Representations**:
  - *List row*: the fields shown, density, the primary action.
  - *Summary* (card or preview): the fields shown, and where it appears.
  - *Detail*: the canonical presentation (one per resource), and how editing happens.
- **Context signals**: who uses it and how often; which permissions change the surface; which phases of work it is used in (explore, draft, refine, commit).
- **Canonical examples**: links into `canonical.md`.

<!-- Repeat per primitive. 5–10 primitives is typical. -->

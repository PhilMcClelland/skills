# Product model: <project>

The objects people work with, and what the interface has to make understandable about them. Tokens live in <token source path>; this file is about meaning, not looks.

## <Primitive name>
- **What it is**: one sentence, in the user's words.
- **Anatomy**: the key fields, in order of importance. Mark the field that *identifies* it at a glance.
- **States**: the states it moves through, and what causes each transition. If a state is a *mode* of a surface ("the same list, in counting mode"), say how people enter and leave it. Or say why it doesn't need to be a mode.
- **Relationships**: its parent, children and references (e.g. an offer belongs to a store and a printing), and the kind of each (comparative, sequential, nested, linked, changing), because the kind decides the structure (surfaces.md, Grammar).
- **Rules**: invariants the UI must respect, with the reason (e.g. "a price older than 24h is stale, because store stock changes daily"). Where two rules can conflict ("review before one save" vs "small changes shouldn't nag"), state the threshold and which one wins. Left open, agents follow the more procedural rule.
- **Representations**:
  - *List row*: the fields shown, density, the primary action.
  - *Summary* (card or preview): the fields shown, and where it appears.
  - *Detail*: the canonical presentation (one per resource), and how editing happens.
- **Context signals**: who uses it and how often; which permissions change the surface; which phases of work it is used in (explore, draft, refine, commit).
- **Canonical examples**: links into `canonical.md`.

<!-- Repeat per primitive. 5–10 primitives is typical. -->

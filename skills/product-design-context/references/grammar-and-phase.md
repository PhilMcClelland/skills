# Grammar and phase of work

Two ideas built on Yesenia Perez-Cruz's model (`philosophy.md`). The relationship types and the grammar/vocabulary split are hers; the cheapest-first device order in Step 2 is this skill's default, not hers. Both sit between "what is this thing and what work is it for" and "which component". Read this for conviction 2 and the Build step, when writing a repo's Grammar or Phases section, or when a reviewer flags boxy, samey structure.

## Grammar: structure follows the relationship

Element roles are the product's vocabulary: what each thing *is*. Grammar is how things go together. Agents without it put every group in a box, because a card is the only structure a component library hands them. The fix is to name the relationship between the things first, then pick the device that expresses it.

### Step 1: name the relationship

| Relationship | The person needs to see | Typical form |
|---|---|---|
| **Comparative** | which is better, cheaper, newer; differences at a glance | aligned columns, a table or ledger, values on one baseline, the winner marked once |
| **Sequential** | an order that matters: steps, a history, a queue | a list in order, numbered only if the number is information; a timeline |
| **Nested** | belongs-to: parts of a whole, children of a parent | indentation or space under the parent; a disclosure that expands in place |
| **Linked** | references across distance: this pin points at that text, this order came from that wishlist | a line, a connector, a shared mark or colour, a jump-to link |
| **Changing** | a value over time, or before versus after | a sparkline, a trend arrow, a before/after pair, a diff |
| **Independent** | nothing; items merely sit together | a plain grid or list with even spacing, no structure implying more |

Most screens mix several. Name each group's relationship separately; the mistake is giving them all the same treatment.

### Step 2: pick the device, cheapest first (this skill's default)
Yesenia's own Polaris grammar used shaped objects and nested surfaces instead of dividers, because Shopify's resources are physical things with real boundaries. A product can choose that order deliberately; record the choice and its reason in `surfaces.md`.

1. **Space**: proximity, alignment, a shared baseline, a gap between groups. It costs nothing visually and handles most grouping.
2. **Line**: a divider, a rule, a connector. Use it when space alone can't separate or link (dense lists, linked items far apart).
3. **Shape**: a container with fill, border or shadow. Use it only when the group is an object in its own right, something the person can select, move, open or act on as one thing. A container around a group that isn't an object is decoration.

Going up the ladder needs a reason. Two containers nested is almost always a sign that space or a line would have done.

### Relationships compose: a group inside another keeps its parent's structure

A group often has two relationships at once. Store prices for one card *belong to* its row (nested) and *are compared* with each other (comparative), inside a table that is itself comparative. The nested device (indent, expand in place) says where the group goes. It doesn't license a new layout once it's there. The child continues the parent: it starts at the parent's content edge, spans the parent's width, sits on the parent's ground, and lines its values up under the parent's columns where they map. Dividers that stop short of the parent's rules, an edge that lines up with nothing, or a block of empty space beside the child all mean it has started its own grid. Continuing the parent isn't enough on its own: the child also has to show which row it belongs to. Sharing the row's exact ground hides where the open row ends; snowlands settled this with one raised ground for the open row and what it reveals, so the pair reads as one object (brightness groups, no border). Snowlands' desktop Orders expansion is the model: one full-width cell, indented to the row's content, on a ground shared only with its own row.

### Writing a repo's Grammar section (in surfaces.md)

List the relationships that recur in this product and how this product draws each, with its reason and a canonical example. Snowlands: offers for one card across stores are *comparative*, so store prices sit in aligned columns on one baseline and green marks only the best ("Store price cell"); a price over time is *changing*, so a sparkline sits behind the price instead of a separate chart ("Sparkline behind the price"); printings of one card are *nested*, so a row expands in place ("Expand in place"), and what it reveals continues the table's grid rather than floating in it. Crittable.js: a comment is *linked* to the text it pins, which is why the card's one sharp corner points at the anchor.

### Checking it

The reviewer asks, for each group in the change: what is the relationship, and does the device match? "Every region in a card", "a table for things that aren't compared" and "a nested list that ignores its parent's grid" are all grammar failures. A component can be on-system and still use the wrong grammar.

## Phase of work: what the person is trying to do right now

The same object needs different surfaces depending on where the person is in the work. Phase is a context signal, alongside who, how often and with what permissions (the Build step).

| Phase | The person is | The surface should optimise for | Typical signals |
|---|---|---|---|
| **Explore** | looking around, trying options, not committed | breadth, comparison, cheap undo, nothing permanent; low density of controls | browsing, rapid add and remove, many items opened briefly |
| **Draft** | making a first version | speed of entry, forgiving input, structure that fills in as they go | creating, filling fields in order |
| **Refine** | improving something that mostly exists | precision, detail, density, keyboard paths, seeing the effect of each change | methodical edits to one thing, small adjustments, repeat visits |
| **Commit** (publish, buy, send) | making it real | review of what will change, a clear confirmation, a way back where possible | checkout, publish, send, bulk apply |

Not every product has every phase, and some screens serve one phase only. Name the phases that exist in this product and which surfaces serve each; don't invent phases a product doesn't have. Snowlands: Search and Bargains are explore (wide, comparative, add without committing); the wishlist price grid is refine (dense, keyboard bulk edit, every field in place); placing an order is commit (what you'll buy where, at what price, before you go to the store). Bookshelf: browsing the library is explore; reading is its own immersive phase; sending to Kindle is commit.

### When phase changes the answer

- An explore surface that demands commitment (a form before you can see results, a modal to add one item) slows the person down.
- A refine surface built like an explore one (big cards, one item per screen) makes the 200th edit painful: design for the extremes.
- A commit with no review of what will change is the classic place for a costly mistake; this is where Yesenia's *Confirmation* surface state belongs (compare changes before committing).
- Phase can shift inside one screen: rapid deletions mean exploring, methodical edits mean refining. Where it matters, let the surface follow (e.g. show detail once the person starts editing one thing).

### Writing a repo's Phases section (in surfaces.md)

One line per phase the product has: which surfaces serve it, what they optimise for, and where the transition into commit happens. Skip phases the product doesn't have, and say so.

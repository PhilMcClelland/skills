## Designing UI here

**Read first, every time you touch UI; don't work from memory:** `<dir>/product-model.md`, `<dir>/surfaces.md`, `<dir>/canonical.md`, and `<dir>/decisions.md` for settled questions. Tokens live only in `<token source>`: use roles, never hues. If these files and your memory disagree, the files win.

1. **The product is the system.** Start from the object and the work: who, how often, with what permissions, and whether they're exploring, drafting, refining or committing. Then the surface and its rules.
2. **Relationship before shape.** For each group, name how its items relate (compared, in sequence, nested, linked, changing, independent) and draw it with space first, then a line, and a box only around something acted on as one thing (Grammar in surfaces.md). Controls sit with what they act on: a view switch with its views, never beside an input it doesn't affect; a mode needs a way in and out (Component roles in surfaces.md).
3. **Every mark earns its place by a role.** Colour, containers and icons without a role get cut. No AI tells (monospace caps labels, coloured edge stripes, gradients, glass, emoji) unless surfaces.md gives them a role.
4. **Reuse the canonical solution.** Diverge only with a stated reason; if nothing matches, flag a candidate. One presentation per resource; the same edit opens the same way everywhere.
5. **Check**: `<project checks>`, `python3 -I ~/.claude/skills/product-design-context/scripts/check_design_context.py <dir> --repo .`, `python3 -I ~/.claude/skills/product-design-context/scripts/ai_tells.py <ui dir> --diff <range>`; then, for anything beyond a tweak inside one surface's rules, a fresh-context review (product-design-context skill). Report pass / fail / not checked.
6. **If it matters, make it code.** A rule that broke, or that would mislead a user if broken, and lives only in these docs: propose a prop, type, lint rule or test in the PR.
7. **<Design owner>'s calls**: interaction feel, screen-reader experience, canonical promotion, changes to how an object behaves. After they approve, harvest the pattern and the reason.

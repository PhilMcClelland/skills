# Canonical solutions: <project>

Trusted, shipped solutions. Follow them closely when the problem matches; if you diverge, say why.
Approved entries are `##` sections. Agent proposals are `###` sections under `## Candidates` until the design owner explicitly approves them (see the approval policy in the skill).

## <Short name>
- **Problem**: the user problem it solves, in one sentence.
- **When**: the situations it fits (surface type, primitive, context signals).
- **Not when**: the near-misses, and what to use there instead.
- **Source**: `path/to/file.tsx` (relative to the repo root; component or route)
- **How it sits**: what it aligns to and shares with its surroundings (the parent's columns, edges, ground, the neighbouring rows), so a copy joins the surface instead of floating on it. Also list the pieces it ships with (a cell's column header, a row's toolbar), since a copy of the cell alone misaligns. Write relationships; leave pixel values to the code. Render it in a real layout with those pieces before approval.
- **Why it works**: the judgment it encodes, i.e. the reasoning, not a description of the pixels.
- **Approved**: YYYY-MM-DD (where: chat / review card / PR #; the owner's words in quotes, e.g. "approve all ten". A general go-ahead isn't approval)

## Candidates

### <Short name>
- **Problem**: …
- **When**: …
- **Not when**: …
- **Source**: `path/to/file`
- **How it sits**: … (and the pieces it ships with)
- **Why it works**: … (mark *(inferred)* if not traced to a PR, commit or doc)
- **Evidence**: PR # / commit / the owner's comment
- **Proposed**: YYYY-MM-DD

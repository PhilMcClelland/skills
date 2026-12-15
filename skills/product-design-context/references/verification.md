# Verification: Kaelig Deloumeau-Prigent's half of the method

Researched 2026-11-17 from his site, his State of AI in Design Systems survey (Jul 2026), his agent-pipeline write-up (Apr 2026) and his SeattleJS 2026 talk. Read this when designing checks, a reviewer or evals, or when you need the reasoning behind the Check step.

## Who he is
- Founder and co-chair of the W3C Design Tokens Community Group (DTCG v1, Oct 2025).
- Polaris at Shopify (lead UX developer, then UX development manager, then staff), Salesforce Lightning Design System, Financial Times, Netlify.
- Principal Designer on the Intuit Design System (Mar 2025–Apr 2026): an agent team turning Figma into "up to 90% production-ready code"; trained 1,000+ people to run agents (résumé).

## The core claims
1. **One source of truth, held as data.** A token is a decision plus a name: primitives feed semantic tokens, which feed component tokens, and components consume only semantic tokens. "More than one source of truth means zero." Tokens are "a contract, not a file format."
2. **Agents invent values unless they can look up the real ones.** "Off-brand code looks fine in review — and ships." Give agents lookups (MCP tools: get_tokens, get_component, list_themes, validate_against_tokens; his proposed tool set, SeattleJS 2026).
3. **Tool-gating beats prohibition**, in his reading (the study counts how often each is used, not how well it works). Make the agent fetch the truth instead of answering from memory. The Polaris skill says "you cannot trust your trained knowledge"; Primer says "CRITICAL: CALL THIS FIRST."
4. **Validation loops turn guidelines into gates.** "None of them trust generation." The most common technique in his survey is validation loops (31), followed by prohibitions (28), curated context (23) and tool-gating (22). Only 4 techniques map design to code (Ant Design, Coinbase CDS, React Spectrum S2, shadcn/ui); Figma Code Connect ships in 3 systems (Carbon, Primer, Coinbase CDS).
5. **Generate agent docs from source.** "Hand-written agent docs rot. These can't." Mantine regenerates llms.txt and llms-full.txt each release; Cloudscape regenerates its llms.txt daily.
6. **Agent-facing artifacts are becoming measured, versioned software**, with evals and benchmarks. Atlassian publishes head-to-head evals (token, time and turn counts in blog posts; no harness or rubric published). Astryx runs a nightly benchmark (its design dimension uses a vision-model judge) and keeps its merge gate deterministic: "no LLM in the enforcement path" (Astryx, quoted in Kaelig's study).
7. **His summary:** "Instruction hopes the model complies. Structure checks." "Give the machine interface the care you already give the component API."

## His agent pipeline: lessons that carry over
- **Agents hand off documents, not conversations.** "Agents don't talk to each other. They read and write documents." Research got lost until it was written to a named file.
- **Separate creation from evaluation.** Reviewers get fresh context: only the output and the spec. "Share less context than you think you need."
- **Set iteration budgets and exit criteria before starting.** Visual review: up to 5 passes, stopping when gains fall under 2%, and reverting any regression. The quality gate and accessibility auditor stop when the same error signature repeats ("Same error twice = bail").
- **A quality score with a hard stop.** The score drops when inputs are degraded, and the pipeline halts below 80% instead of guessing. In v0.2, 27 of 27 tokens were fabricated; three rules got that to zero from v0.3 on.
- **A push-back protocol.** Agents flag findings as BLOCKING, CONCERN or SUGGESTION.
- **Diagnose the failure type before fixing.** Knowledge gaps need rules, information loss between agents needs a coordination redesign, and correct-but-not-excellent output needs human gates. Of his findings, 18 were fixable with rules, 9 needed tooling and 6 needed a human.
- **Human gates are permanent, not temporary**: screen-reader testing, hover and mouse feel, motion specs, detached Figma frames, selection cardinality, visual checks on custom indicators. One human decision then applies to every later agent, and the gates made the pipeline faster overall.
- "'correct' and 'excellent' are different things." "The most honest thing an agent system can do is tell you where it stops."

## How this skill uses it, and where it deliberately differs
- **Taken directly**: one source of truth, tool-gated context, deterministic checks before LLM review, fresh-context reviewer, bounded passes, explicit outcomes including "not checked", failure-type diagnosis, permanent human gates, A/B evidence for important rules.
- **Combined with Yesenia**: the reviewer's rubric is *her* layer 2 (surfaces, canonical examples, product model, sameness list), not just visual fidelity. A grader with no product model rewards polish. That is exactly the gap between the two approaches.
- **Scaled down**: these are solo projects, not a 10,000-builder platform. Skip MCP servers and eight-agent pipelines unless a repo grows into needing them. The CLAUDE.md block and the files are the "machine interface" here.

## Two checks from a themeable portfolio (added 2026-12-04)
Source: manulcosta.com, a design-systems consultant's site that restyles itself from about 13 role tokens, including from AI-generated themes.

**Probe-theme check (finds raw values that reached the screen).** A lint for raw values only sees literals in source. It misses inline SVG fills, images with baked colour, third-party components and values computed in JS. To catch those:
1. Build a probe theme: every colour role token set to its own loud, unique colour (e.g. `--bg` magenta, `--fg` cyan, `--accent` lime), so no two roles share a value.
2. Screenshot the same screens with the normal theme and the probe theme (headless, `--disable-gpu`).
3. Any region that didn't change colour is a hard-coded value: find it and move it onto a role token, or mark it `ai-tell: ok <role>` if it really is content (a product photo, a card image).
4. Two different roles rendering in the same probe colour means a component used the wrong role.
A repo with a dark theme already gets a weak version of this from its light/dark pair; the probe theme makes it decisive because every role is distinct. Report regions as pass, fail or not checked (screens not captured).

**Check generated values against the system before applying them.** When an agent or model proposes tokens, a theme or variant values, check them in code, not by eye. Her page applies an AI theme only if:
- the proposed token keys are exactly the system's keys (none missing, none invented);
- every colour value matches `^#[0-9a-f]{6}$`;
- every other choice (display font, body font, effect, corners, mode) is in a fixed list.
Otherwise it falls back to the saved preset. The model can only choose from inside the system. A minimal sketch:
```js
const ok = Object.keys(base).every(k => /^#[0-9a-f]{6}$/i.test(proposed.tokens?.[k]))
  && Object.keys(options).every(k => options[k].includes(proposed.theme?.[k]));
if (!ok) useSavedPreset();
```
Use the same shape wherever agent output becomes system values: a script that rejects a token file whose keys differ from the source, or a variant prop outside the type's union. This is claim 4 above ("validation loops turn guidelines into gates") at the smallest useful size.

## Sources
- https://www.manulcosta.com (reviewed 2026-12-04; theme validation read from the page's inline bootstrap script, AI theme tested with one prompt)
- https://www.kaelig.fr/design-system-components-with-ai-agent-teams/ (2026-04-22)
- https://state-of-ai-in-design-systems.netlify.app/ (insights.md, techniques.md; data from 2026-07-26 to 28)
- https://www.kaelig.fr/2026-seattlejs/ (SeattleJS 2026)
- https://derekniedringhaus.substack.com/p/context-isnt-compliance (response, 2026-09-29; quoting his tool Stage1's rule "absence is not zero"; checks should report what they didn't cover)

## Evidence
The pilot experiment behind the component roles, layer tags, canonical rendering and job-based BLOCKING rules is written up for people, outside the skill, in the repo's `docs/evidence.md`.

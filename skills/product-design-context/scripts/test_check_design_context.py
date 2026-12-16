#!/usr/bin/env python3
"""Regression test for check_design_context.py --ui (run: python3 -I test_check_design_context.py). Exits 1 on failure."""
import subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PM = """# PM

## Glossary
- **Issue**: a problem or request. *Not*: ticket, bug report.
- **Area**: a part of the app. *Not*: category.
- **Studio**: a customer business. Not: client

## Issue
Representations: row
Rules: x
"""
APP = """import TicketRow from './ticket-row';
import { t } from './i18n';
export function A({ items }) {
  const few = items.filter(t => t.ticket < 3);   // a ticket in a comment
  return (
    <section className="ticket-row">
      <h1>{t('ticket.title')}</h1>
      <p>
        Delete this ticket
      </p>
      <a href="https://example.com/help">See ticket help</a>
      <Button label="New ticket" />
      <span>All categories</span>
    </section>
  );
}
"""
LOCALE = '{"list": {"empty": "No open tickets"}}'


def main():
    with tempfile.TemporaryDirectory() as d:
        r = Path(d)
        (r / "dc").mkdir(); (r / "src" / "locales").mkdir(parents=True)
        (r / "dc" / "product-model.md").write_text(PM)
        (r / "dc" / "surfaces.md").write_text("# S\n## Grammar\n## Phases of work\n")
        (r / "dc" / "canonical.md").write_text("# C\n")
        (r / "src" / "App.tsx").write_text(APP)
        (r / "src" / "locales" / "en.json").write_text(LOCALE)
        out = subprocess.run([sys.executable, "-I", str(HERE / "check_design_context.py"), "dc", "--repo", ".", "--ui", "src"],
                             cwd=r, capture_output=True, text=True).stdout
    hits = [l for l in out.splitlines() if "Not list" in l]
    want = {"App.tsx:9: 'ticket'", "App.tsx:11: 'ticket'", "App.tsx:12: 'ticket'", "App.tsx:13: 'categories'", "locales/en.json:1: 'tickets'"}
    got = {l.split("WARN:  src/")[-1].split(" is on")[0] for l in hits}
    problems = []
    if want - got:
        problems.append(f"missed: {sorted(want - got)}")
    if got - want:
        problems.append(f"false positives: {sorted(got - want)}")
    if "Glossary line has no" not in out or "Studio" not in out:
        problems.append("an unreadable Glossary line ('Not: client') wasn't reported")
    if "'Glossary' has no Representations" in out:
        problems.append("the Glossary was checked as a primitive")
    print("\n".join(problems) or f"OK: {len(got)} hits, no false positives")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

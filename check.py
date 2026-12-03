"""Checks the pages still say what Google, Plaid and the app require - run
before pushing a change to a page:  python3 check.py

Moved here from the backend's tests (td_contractor_live, tests/test_pages.py)
with the pages, 3 December 2026.
"""
from pathlib import Path

PAGES = {p: Path(p).read_text(encoding="utf-8")
         for p in ("index.html", "privacy.html", "terms.html", "security.html")}
CHECKS = {
    "privacy.html": [
        "Limited Use requirements", "read-only",
        "Render", "Cloudflare R2", "Anthropic", "AssemblyAI", "Plaid",
        "A pilot, in active development", "never used to train AI models",
        "deleted when the pilot ends",
        "EEPIS Inc's use and transfer", "nothing is added to or changed in the ledgers",
        "<strong>not</strong> read by AI", "other accounts at the same",
        "<h2>Google Drive</h2>", "File contents are not read",
        "Google APIs (Gmail and Google Drive)", "cannot change, move or delete",
        "mailto:hello@eepis.ai",
        "for that business only. Nothing is shared\nbetween businesses",
    ],
    "terms.html": ["EEPIS Inc is not\nliable", "mailto:hello@eepis.ai"],
    "index.html": ["learns how your business works", "read-only", "mailto:hello@eepis.ai",
                   "<strong>TD Contractor</strong>"],
    "security.html": ["mailto:security-team@eepis.ai", "read-only",
                      "never shared between\n    businesses"],
}
NEVER = ["thethomasdaniele", "{{CONTACT}}", "deleted within 14 days", "personal spending",
         "TD Contractor is not liable", "small business"]

bad = [f"{p}: missing {s!r}" for p, need in CHECKS.items() for s in need if s not in PAGES[p]]
bad += [f"{p}: must not say {s!r}" for p, text in PAGES.items() for s in NEVER if s in text]
print("\n".join(bad) or f"ok - {len(PAGES)} pages")
raise SystemExit(1 if bad else 0)

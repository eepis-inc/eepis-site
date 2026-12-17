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
        "Limited Use requirements", "EEPIS Inc's use and transfer",
        "Google APIs (Gmail and Google Drive)", "<strong>Read-only</strong>",
        "change, move or delete them", "file contents are not read",
        "can change only documents it created",
        "read by Anthropic's AI", "Plaid End User",
        "A pilot, in active development", "deleted when the pilot ends",
        "never used to train\n    AI models", "not read by AI",
        "Nothing is shared between businesses", "mailto:hello@eepis.ai",
    ],
    "terms.html": ["EEPIS Inc is not\nliable", "mailto:hello@eepis.ai"],
    "index.html": ["learns how your business works", "read-only", "mailto:hello@eepis.ai",
                   "<strong>TD Contractor</strong>"],
    "security.html": ["mailto:security-team@eepis.ai", "read-only",
                      "never shared between\n    businesses", "Face ID",
                      "The service itself\n    refuses them", "within 3 days"],
}
NEVER = ["thethomasdaniele", "{{CONTACT}}", "deleted within 14 days", "personal spending",
         "TD Contractor is not liable", "small business"]

bad = [f"{p}: missing {s!r}" for p, need in CHECKS.items() for s in need if s not in PAGES[p]]
bad += [f"{p}: must not say {s!r}" for p, text in PAGES.items() for s in NEVER if s in text]
print("\n".join(bad) or f"ok - {len(PAGES)} pages")
raise SystemExit(1 if bad else 0)

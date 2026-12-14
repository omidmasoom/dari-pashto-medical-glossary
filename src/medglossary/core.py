"""Core glossary loading and search (stdlib only)."""
from __future__ import annotations

import csv
import difflib
from dataclasses import dataclass
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parents[2] / "data" / "glossary.csv"
FIELDS = ("english", "dari", "dari_translit", "pashto", "pashto_translit",
          "category", "notes")


@dataclass(frozen=True)
class Entry:
    english: str
    dari: str
    dari_translit: str
    pashto: str
    pashto_translit: str
    category: str
    notes: str = ""

    def as_dict(self) -> dict:
        return {f: getattr(self, f) for f in FIELDS}


def load_glossary(path: str | Path | None = None) -> list[Entry]:
    """Load glossary entries from a CSV file (defaults to bundled data)."""
    p = Path(path) if path else DEFAULT_DATA
    if not path and not p.exists() and Path("data/glossary.csv").exists():
        p = Path("data/glossary.csv")
    if not p.exists():
        raise FileNotFoundError(f"Glossary file not found: {p}")
    entries = []
    with p.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        missing = [f for f in FIELDS if f not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"Glossary CSV missing columns: {', '.join(missing)}")
        for i, row in enumerate(reader, start=2):
            values = {f: (row.get(f) or "").strip() for f in FIELDS}
            if not values["english"]:
                raise ValueError(f"Row {i}: 'english' must not be empty")
            entries.append(Entry(**values))
    return entries


def categories(entries: list[Entry]) -> dict[str, int]:
    """Return {category: count}, sorted by category name."""
    counts: dict[str, int] = {}
    for e in entries:
        counts[e.category] = counts.get(e.category, 0) + 1
    return dict(sorted(counts.items()))


def _haystacks(entry: Entry, lang: str | None) -> list[str]:
    fields = {
        "english": [entry.english],
        "dari": [entry.dari, entry.dari_translit],
        "pashto": [entry.pashto, entry.pashto_translit],
    }
    if lang:
        # Always match English too: `search hospital --lang pashto`
        # means "find 'hospital', show me the Pashto".
        return fields["english"] + fields[lang] if lang != "english" else fields["english"]
    return [v for vals in fields.values() for v in vals]


def search(entries: list[Entry], query: str, lang: str | None = None,
           category: str | None = None, fuzzy: bool = True,
           limit: int = 20) -> list[Entry]:
    """Search by English, Dari/Pashto script, or transliteration.

    Exact/substring matches rank first; fuzzy (difflib) matches follow.
    ``lang`` restricts matching to 'english', 'dari', or 'pashto'.
    """
    if lang not in (None, "english", "dari", "pashto"):
        raise ValueError("lang must be 'english', 'dari', or 'pashto'")
    q = query.strip().lower()
    if not q:
        return []
    pool = [e for e in entries
            if category is None or e.category.lower() == category.lower()]
    exact, partial = [], []
    for e in pool:
        vals = [v.lower() for v in _haystacks(e, lang) if v]
        if q in vals:
            exact.append(e)
        elif any(q in v for v in vals):
            partial.append(e)
    results = exact + partial
    if fuzzy and len(results) < limit:
        seen = {id(e) for e in results}
        scored = []
        for e in pool:
            if id(e) in seen:
                continue
            best = max((difflib.SequenceMatcher(None, q, v.lower()).ratio()
                        for v in _haystacks(e, lang) if v), default=0.0)
            if best >= 0.72:
                scored.append((best, e))
        scored.sort(key=lambda t: t[0], reverse=True)
        results += [e for _, e in scored]
    return results[:limit]

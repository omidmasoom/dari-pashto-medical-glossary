"""Command-line interface: medglossary search|list|export|html."""
from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

from .core import FIELDS, Entry, categories, load_glossary, search


def _print_entries(entries: list[Entry], lang: str | None) -> None:
    if not entries:
        print("No matches found.")
        return
    for e in entries:
        print(f"{e.english}  [{e.category}]")
        if lang in (None, "dari"):
            print(f"  Dari:   {e.dari}  ({e.dari_translit})")
        if lang in (None, "pashto"):
            print(f"  Pashto: {e.pashto}  ({e.pashto_translit})")
        if e.notes:
            print(f"  Notes:  {e.notes}")


def build_html(entries: list[Entry]) -> str:
    """Self-contained offline search page (data embedded, RTL-aware)."""
    data = json.dumps([e.as_dict() for e in entries], ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dari/Pashto Medical Glossary</title>
<style>
body{{font-family:system-ui,sans-serif;max-width:760px;margin:2rem auto;padding:0 1rem}}
input{{width:100%;padding:.7rem;font-size:1.1rem;box-sizing:border-box}}
.card{{border:1px solid #ccc;border-radius:8px;padding:1rem;margin:.7rem 0}}
.rtl{{direction:rtl;text-align:right;font-size:1.3rem}}
small{{color:#555}}
</style></head><body>
<h1>Dari / Pashto Medical Glossary</h1>
<p><small>Reference aid only — not a substitute for a certified medical
interpreter or medical advice.</small></p>
<input id="q" type="search" placeholder="Search English, Dari, Pashto, or transliteration…" autofocus>
<div id="results"></div>
<script>
const DATA = {data};
const q = document.getElementById('q'), box = document.getElementById('results');
function render(list) {{
  box.innerHTML = list.map(e => `<div class="card">
    <strong>${{e.english}}</strong> <small>[${{e.category}}]</small>
    <div class="rtl" lang="fa">${{e.dari}}</div><small>Dari: ${{e.dari_translit}}</small>
    <div class="rtl" lang="ps">${{e.pashto}}</div><small>Pashto: ${{e.pashto_translit}}</small>
    ${{e.notes ? `<div><small>${{e.notes}}</small></div>` : ''}}
  </div>`).join('') || '<p>No matches.</p>';
}}
q.addEventListener('input', () => {{
  const s = q.value.trim().toLowerCase();
  if (!s) return render(DATA.slice(0, 20));
  render(DATA.filter(e => Object.values(e).join(' ').toLowerCase().includes(s)).slice(0, 50));
}});
render(DATA.slice(0, 20));
</script></body></html>
"""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="medglossary",
        description="Dari/Pashto medical glossary for interpreters and clinicians.")
    parser.add_argument("--data", help="Path to glossary CSV (default: bundled data)")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search terms")
    p_search.add_argument("query")
    p_search.add_argument("--lang", choices=["english", "dari", "pashto"])
    p_search.add_argument("--category")
    p_search.add_argument("--no-fuzzy", action="store_true")
    p_search.add_argument("--limit", type=int, default=20)

    p_list = sub.add_parser("list", help="List categories or a category's terms")
    p_list.add_argument("category", nargs="?")

    p_export = sub.add_parser("export", help="Export glossary as csv or json")
    p_export.add_argument("--format", choices=["csv", "json"], default="csv")
    p_export.add_argument("--output", help="Output file (default: stdout)")

    p_html = sub.add_parser("html", help="Generate offline search page")
    p_html.add_argument("--output", default="index.html")

    args = parser.parse_args(argv)
    try:
        entries = load_glossary(args.data)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.command == "search":
        _print_entries(search(entries, args.query, lang=args.lang,
                              category=args.category,
                              fuzzy=not args.no_fuzzy, limit=args.limit),
                       args.lang)
    elif args.command == "list":
        if args.category:
            _print_entries([e for e in entries
                            if e.category.lower() == args.category.lower()], None)
        else:
            for name, count in categories(entries).items():
                print(f"{name}: {count}")
    elif args.command == "export":
        if args.format == "json":
            text = json.dumps([e.as_dict() for e in entries],
                              ensure_ascii=False, indent=2)
        else:
            buf = io.StringIO()
            writer = csv.DictWriter(buf, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(e.as_dict() for e in entries)
            text = buf.getvalue()
        if args.output:
            Path(args.output).write_text(text, encoding="utf-8")
            print(f"Wrote {len(entries)} entries to {args.output}")
        else:
            print(text)
    elif args.command == "html":
        Path(args.output).write_text(build_html(entries), encoding="utf-8")
        print(f"Wrote offline search page ({len(entries)} terms) to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

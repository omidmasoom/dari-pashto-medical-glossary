# Dari / Pashto Medical Glossary

<!-- Badges (uncomment after publishing):
![CI](https://github.com/omidmasoom/dari-pashto-medical-glossary/actions/workflows/ci.yml/badge.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
-->

An open, community-built glossary of medical terms in **English, Dari (دری),
and Pashto (پښتو)** — for medical interpreters, clinicians, resettlement
workers, and Afghan refugee patients and families.

## Why this exists

Language is a patient-safety issue. Afghan newcomers often arrive in health
systems where no Dari/Pashto interpreter is immediately available, and even
experienced interpreters hit unfamiliar clinical terms mid-encounter. This
project collects everyday clinical vocabulary — symptoms, body parts,
medications, procedures, appointments, emergencies — in one free, open
dataset anyone can search, print, embed, or improve.

It was started by Omid Masoom, a certified medical interpreter and former
Refugee Program Coordinator in Chicago.

> **Disclaimer:** This glossary is a reference aid only. It is **not** a
> substitute for a certified medical interpreter, and it is not medical
> advice. Translations can vary by region and dialect; entries flagged
> `needs review` in the notes have not yet been verified by a second
> qualified speaker. In an emergency, call your local emergency number.

## Use it

### Offline web page (no install)

Generate a single self-contained search page (works offline, RTL script):

```bash
medglossary html --output index.html   # then open index.html in any browser
```

### Command line

```bash
pip install .            # or: PYTHONPATH=src python3 -m medglossary ...

medglossary search fever
medglossary search hospital --lang pashto
medglossary search درد --lang dari
medglossary search fevr            # fuzzy matching catches typos
medglossary list                   # categories with counts
medglossary list emergencies
medglossary export --format json --output glossary.json
```

Example:

```
$ medglossary search fever
fever  [symptoms]
  Dari:   تب  (taba)
  Pashto: تبه  (taba)
```

### The dataset

Everything lives in [`data/glossary.csv`](data/glossary.csv):

| column | meaning |
|---|---|
| `english` | English term |
| `dari` / `pashto` | term in Dari / Pashto script |
| `dari_translit` / `pashto_translit` | Latin transliteration (pronunciation aid) |
| `category` | symptoms, body parts, medications, procedures, appointments, emergencies |
| `notes` | variants, context, or `needs review` flags |

Use the CSV directly in spreadsheets, apps, flashcard tools (Anki), or
clinic handouts. MIT-licensed — attribution appreciated.

## Contribute — no coding needed

Interpreters, clinicians, and native speakers: **you are the experts this
project needs.** Adding a term is editing one row of a CSV.

1. Open `data/glossary.csv` on GitHub and click the pencil (edit) icon, or
   open an issue with the term if you'd rather not edit files.
2. Add a row: `english,dari,dari_translit,pashto,pashto_translit,category,notes`
3. If you're unsure of a translation, write `needs review` in the notes
   instead of guessing — a flagged term is more useful than a wrong one.
4. Open a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
   review process.

Corrections to existing terms are just as valuable as new terms, especially
regional/dialect variants (note the region in `notes`).

## Development

```bash
pip install -e ".[dev]"
pytest
```

Python ≥ 3.10, standard library only at runtime.

## License

MIT © 2026 Omid Masoom. See [LICENSE](LICENSE).

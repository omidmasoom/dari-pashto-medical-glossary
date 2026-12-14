# Contributing

Thank you for helping Afghan patients and the people who care for them.
Most contributions here are **words, not code** — interpreters, clinicians,
and native Dari/Pashto speakers are the core contributors.

## Adding or correcting a term (no coding needed)

1. **Find the term first.** Search `data/glossary.csv` (or run
   `medglossary search <term>`) to avoid duplicates.
2. **Edit the CSV.** On GitHub: open `data/glossary.csv`, click the pencil
   icon, add/edit a row, and open a pull request. Or open an issue titled
   `Term: <english>` with the translations and a maintainer will add it.
3. **Fill every column you can:**
   `english,dari,dari_translit,pashto,pashto_translit,category,notes`
   - Categories: `symptoms`, `body parts`, `medications`, `procedures`,
     `appointments`, `emergencies` (propose new ones in an issue).
   - Transliteration: simple Latin spelling as you would say it
     (e.g. `roghtun` for روغتون). Consistency helps search.
4. **Flag uncertainty.** If a translation is regional, dialect-specific, or
   you're not fully sure, put `needs review` (plus the region/dialect if
   known) in `notes`. Never guess silently — in a clinical setting a wrong
   term is worse than a missing one.
5. **Cite your basis** in the pull request when you can: e.g. "certified
   medical interpreter, Kabul Dari", "clinic usage in Peshawar Pashto",
   "standard term in Afghan hospital discharge papers".

## Review process

- A maintainer checks formatting, duplicates, and category fit.
- Translation changes ideally get a **second qualified speaker** to confirm
  before merge; until then the entry keeps its `needs review` flag.
- Disagreements between dialects are resolved by keeping both variants,
  labeled by region in `notes`, rather than picking a winner.
- Emergency-category terms get extra scrutiny before merge.

## Code contributions

```bash
pip install -e ".[dev]"
pytest        # all tests must pass
```

Keep runtime dependencies at zero (Python standard library only) so the
tool stays usable offline and on low-end devices. Add tests for new
behavior.

## Code of conduct

Be kind and precise. Assume contributors are acting in good faith across
dialects and regions. No patient-identifiable information in issues, terms,
or examples — ever.

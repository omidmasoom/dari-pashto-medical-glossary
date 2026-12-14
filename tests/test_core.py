import pytest

from medglossary import categories, load_glossary, search


@pytest.fixture(scope="module")
def entries():
    return load_glossary()


def test_dataset_loads(entries):
    assert len(entries) >= 80
    assert all(e.english and e.dari and e.pashto for e in entries)


def test_categories(entries):
    cats = categories(entries)
    for expected in ("symptoms", "body parts", "medications",
                     "procedures", "appointments", "emergencies"):
        assert cats[expected] >= 10
    assert sum(cats.values()) == len(entries)


def test_search_english(entries):
    hits = search(entries, "fever")
    assert hits and hits[0].english == "fever"
    assert hits[0].dari == "تب" and hits[0].pashto == "تبه"


def test_search_dari_script(entries):
    hits = search(entries, "درد", lang="dari")
    assert any(e.english == "pain" for e in hits)


def test_search_pashto_translit(entries):
    hits = search(entries, "roghtun", lang="pashto")
    assert hits and hits[0].english == "hospital"


def test_search_fuzzy(entries):
    hits = search(entries, "fevr")
    assert any(e.english == "fever" for e in hits)
    assert search(entries, "fevr", fuzzy=False) == [] or \
        all(e.english != "fever" for e in search(entries, "fevr", fuzzy=False))


def test_search_category_filter(entries):
    hits = search(entries, "pain", category="symptoms")
    assert hits and all(e.category == "symptoms" for e in hits)


def test_search_empty_and_bad_lang(entries):
    assert search(entries, "  ") == []
    with pytest.raises(ValueError):
        search(entries, "fever", lang="urdu")


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_glossary("nope.csv")

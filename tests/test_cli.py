import json

from medglossary.cli import build_html, main
from medglossary import load_glossary


def test_cli_search(capsys):
    assert main(["search", "fever"]) == 0
    out = capsys.readouterr().out
    assert "fever" in out and "تب" in out and "تبه" in out


def test_cli_search_lang(capsys):
    assert main(["search", "hospital", "--lang", "pashto"]) == 0
    out = capsys.readouterr().out
    assert "روغتون" in out and "Dari:" not in out


def test_cli_list_categories(capsys):
    assert main(["list"]) == 0
    out = capsys.readouterr().out
    assert "symptoms:" in out and "emergencies:" in out


def test_cli_export_json(capsys):
    assert main(["export", "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert len(data) >= 80 and data[0]["english"]


def test_cli_html(tmp_path):
    out = tmp_path / "index.html"
    assert main(["html", "--output", str(out)]) == 0
    html = out.read_text(encoding="utf-8")
    assert "rtl" in html and "تبه" in html


def test_build_html_embeds_data():
    html = build_html(load_glossary())
    assert "Dari / Pashto Medical Glossary" in html

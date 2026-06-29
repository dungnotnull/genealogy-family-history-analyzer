"""Offline unit tests for tools/knowledge_updater.py (no network required).

Run:  python -m pytest tests/test_knowledge_updater.py -q
or:   python tests/test_knowledge_updater.py
"""
import os
import sys
import importlib.util
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.normpath(os.path.join(HERE, "..", "tools", "knowledge_updater.py"))

_spec = importlib.util.spec_from_file_location("ku", TOOL)
ku = importlib.util.module_from_spec(_spec)
sys.modules["ku"] = ku
_spec.loader.exec_module(ku)


def _entry(title="Shared cM Project", url="https://isogg.org/w/Shared_cM_Project", year="2024"):
    return ku.Entry(title=title, authors="", year=year, venue="ISOGG DNA wiki",
                    url=url, abstract="shared cm relationship range triangulation",
                    key_finding="shared cm range", relevance="test",
                    source_key="isogg", authority=0.9, fetched="2026-06-29")


def test_entry_score_in_range():
    s = _entry().score()
    assert 0.0 <= s <= 1.0
    assert s > 0.0


def test_hash_stable_and_lowercase():
    a = ku._hash("HTTPS://Example.COM/X")
    b = ku._hash("https://example.com/x")
    assert a == b and len(a) == 16


def test_title_hash_normalizes():
    a = ku._title_hash("Shared cM Project!")
    b = ku._title_hash("sharedcmproject")
    assert a == b


def test_load_existing_hashes_empty():
    with tempfile.TemporaryDirectory() as d:
        assert ku.load_existing_hashes(os.path.join(d, "none.md")) == set()


def test_append_then_dedup():
    with tempfile.TemporaryDirectory() as d:
        brain = os.path.join(d, "brain.md")
        first = ku.append_entries([_entry(), _entry()], brain)
        assert first == 1
        second = ku.append_entries([_entry()], brain)
        assert second == 0
        text = open(brain, encoding="utf-8").read()
        assert "Shared cM Project" in text
        assert text.count("<!--hash:") == 1


def test_filter_since():
    entries = [_entry(year="2010"), _entry(year="2025")]
    kept = ku._filter_since(entries, "2024-01-01")
    assert [e.year for e in kept] == ["2025"]


def test_filter_since_invalid_is_noop():
    entries = [_entry(year="2010")]
    assert ku._filter_since(entries, "not-a-date") == entries


def test_title_from_url():
    assert ku._title_from_url("https://x.com/blog/the-gps-standard.html") == "The Gps Standard"


def test_year_from_text():
    assert ku._year_from_text("see Mills 2017 and GPS 2024") == "2017"
    assert ku._year_from_text("no year here").isdigit()


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    failed = 0
    for fn in fns:
        try:
            fn()
            print("PASS", fn.__name__)
        except Exception as e:
            failed += 1
            print("FAIL", fn.__name__, repr(e))
    print("ran", len(fns), "tests;", failed, "failed")
    sys.exit(1 if failed else 0)
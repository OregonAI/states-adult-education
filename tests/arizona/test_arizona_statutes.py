"""Seam: src.states (to_text, check_identity, effective_date, source_version) for Arizona's statutes: the Legislature's per-section pages
of the Arizona Revised Statutes (www.azleg.gov/ars/15/<number>.htm). The fixtures in tests/fixtures/arizona/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "arizona"
ADULT = (FIX / "ars-15-232.html").read_bytes()
HSE = (FIX / "ars-15-702.html").read_bytes()
CC = (FIX / "ars-15-217-01.html").read_bytes()


def text(raw):
    return states.to_text(raw, "html", "statute", jurisdiction="arizona", host="www.azleg.gov")


def src(cite, title="Division of adult education; duties"):
    return {"id": "az-ars", "jurisdiction": "arizona", "doc_type": "statute", "citation": cite, "title": title, "url": "https://www.azleg.gov/ars/15/00232.htm"}


def test_a_section_is_its_heading_then_one_line_a_paragraph():
    lines = text(ADULT).splitlines()
    assert lines[0] == "15-232. Division of adult education; duties"
    assert "(Caution: 1998 Prop. 105 applies)" in lines
    assert len(lines) > 5


def test_the_page_head_title_and_creation_date_are_not_the_statute():
    assert "Arizona Revised Statutes" not in text(HSE).splitlines()[0]
    assert text(HSE).splitlines()[0].startswith("15-702. High school equivalency diploma; fees; rules")


def test_a_section_is_the_cited_one_by_its_printed_number():
    states.check_identity(src("A.R.S. 15-232"), text(ADULT), "html")
    with pytest.raises(ValueError, match="is not A.R.S. 15-23"):
        states.check_identity(src("A.R.S. 15-23"), text(ADULT), "html")
    with pytest.raises(ValueError, match="prints section 15-702"):
        states.check_identity(src("A.R.S. 15-232"), text(HSE), "html")


def test_a_subsection_number_in_a_citation_is_still_the_same_section():
    states.check_identity(src("A.R.S. 15-702(A)", "High school equivalency diploma; fees; rules"), text(HSE), "html")


def test_a_citation_that_names_no_section_is_refused():
    with pytest.raises(ValueError, match="not a citation"):
        states.check_identity(src("Arizona statute on adult education"), text(HSE), "html")


def test_a_long_section_keeps_its_lettered_subsections_in_order():
    lines = text(CC).splitlines()
    assert lines[0].startswith("15-217.01. Community college adult education workforce development program")
    assert any(l.startswith("A. ") for l in lines) and any(l.startswith("B. ") for l in lines)


def test_a_page_with_no_section_heading_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="no section heading"):
        text(b"<html><body><p>Not a section.</p></body></html>")


def test_a_statute_has_no_effective_date_and_prints_no_version():
    assert states.effective_date(text(HSE), "statute", "arizona") is None
    assert states.source_version(text(HSE), "statute", "arizona", "html") == ""

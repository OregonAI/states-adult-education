"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for K.S.A. sections on the Revisor of Statutes'
site (www.ksrevisor.gov, one page a section). Fixtures in tests/fixtures/kansas/ are real bytes fetched on 2026-12-15 through the
corpus Fetcher: K.S.A. 74-32,143 (the transfer of adult education to the Board of Regents), 74-32,259 (the adult education fund,
with links inside its text) and 74-32,263 (general educational development credentials)."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "kansas"
S143 = (FIX / "ksa-74-32-143.html").read_bytes()
S259 = (FIX / "ksa-74-32-259.html").read_bytes()
S263 = (FIX / "ksa-74-32-263.html").read_bytes()


def section(raw):
    return states.to_text(raw, "html", "statute", jurisdiction="kansas", host="www.ksrevisor.gov")


def src(cite, title):
    return {"id": "ks-x", "jurisdiction": "kansas", "doc_type": "statute", "citation": cite, "title": title}


def test_a_section_is_its_number_and_caption_on_one_line_then_one_line_a_paragraph():
    lines = section(S143).splitlines()
    assert lines[0].startswith("74-32,143. Adult education programs; supervision and administration; state plan preserved; "
                               "powers, duties and functions of governing boards preserved.")
    assert lines[1].startswith("(a) On July 1, 1999, the responsibility for administration of adult basic education programs")
    assert lines[2].startswith("(b) On July 1, 1999, all of the powers, duties, functions, records and property")


def test_a_link_inside_the_text_is_read_as_its_words_and_the_target_is_not_kept():
    text = section(S259)
    assert "bonds issued by cities under authority of K.S.A. 12-1774, and amendments thereto" in text
    assert "/statutes/chapters/ch12" not in text


def test_the_page_menus_and_the_previous_next_links_are_not_the_section():
    text = section(S263)
    assert "Home" not in text.splitlines()[0] and "About Us" not in text and "Office Staff" not in text


def test_a_page_that_is_not_a_section_is_refused():
    with pytest.raises(ValueError, match="no section"):
        section(b"<html><body><p>Not a statute page</p></body></html>")


def test_a_section_is_the_cited_one_when_it_prints_that_number_and_caption():
    states.check_identity(src("K.S.A. 74-32,143", "K.S.A. 74-32,143. Adult education programs; supervision and administration; "
                              "state plan preserved; powers, duties and functions of governing boards preserved"),
                          section(S143), "html")


def test_a_page_that_is_another_section_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not K.S.A. 74-32,143"):
        states.check_identity(src("K.S.A. 74-32,143", "K.S.A. 74-32,143. Adult education programs"), section(S263), "html")
    with pytest.raises(ValueError, match="caption"):
        states.check_identity(src("K.S.A. 74-32,263", "K.S.A. 74-32,263. Adult education programs"), section(S263), "html")


def test_a_statute_has_no_effective_date_or_version_invented():
    text = section(S143)
    assert states.effective_date(text, "statute", "kansas") is None
    assert states.source_version(text, "statute", "kansas", "html") == ""

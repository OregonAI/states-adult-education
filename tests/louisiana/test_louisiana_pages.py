"""Seam: src.states (to_text, check_identity, notes, effective_date) for Louisiana's one statute page (legis.la.gov, an ASP.NET page whose law text sits in one
`WPMainDoc` block among menus and form controls). The fixture in tests/fixtures/louisiana/ is the real bytes fetched on 2026-12-16 UTC through the corpus Fetcher: R.S. 17:3217.1."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "louisiana"
RAW = (FIX / "legis-rs-17-3217-1.html").read_bytes()
HOST = "legis.la.gov"


def statute(raw=RAW):
    return states.to_text(raw, "html", "statute", jurisdiction="louisiana", host=HOST)


def test_a_section_is_the_law_block_one_line_per_paragraph_and_nothing_of_the_menus_or_the_form():
    lines = statute().splitlines()
    assert lines[0] == "§3217.1. Louisiana Community and Technical College System"
    assert "(2) Bossier Parish Community College in Bossier Parish." in lines
    assert lines[-1].startswith("Acts 1997, No. 917, §1, eff. July 10, 1997;") and lines[-1].endswith("Acts 2019, No. 287, §1.")
    for chrome in ("Login", "Sign-Up", "Senate Committees", "webmaster", "Printable Version"):
        assert not any(chrome in l for l in lines)


def test_the_adult_education_duty_of_the_board_is_in_the_text():
    assert any("statewide program of adult education to eliminate adult illiteracy" in l for l in statute().splitlines())


def test_a_page_with_no_law_block_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="WPMainDoc"):
        statute(b"<html><body><div id='other'><p>Nothing</p></div></body></html>")


SRC = {"id": "la-rs-17-3217-1", "jurisdiction": "louisiana", "doc_type": "statute", "title": "R.S. 17:3217.1", "identity_text": "§3217.1. Louisiana Community and Technical College System",
       "citation": "La. R.S. 17:3217.1"}


def test_the_page_is_the_cited_one_only_when_it_prints_the_section_number():
    states.check_identity(SRC, statute(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(SRC, "§3217.2. Something else\n", "html")


def test_a_section_with_a_history_of_acts_has_no_one_effective_date():
    """The history line lists the Acts' dates (one of them '1999', one '2010'); the text of the section as amended has no single date of its own."""
    assert states.effective_date(statute(), "statute", "louisiana") is None


def test_the_notes_say_what_was_read_and_what_was_not_for_the_legislature_page():
    note = states.hook("louisiana", "notes")({"doc_type": "statute"}, "html", statute())
    assert "WPMainDoc" in note and "menus" in note

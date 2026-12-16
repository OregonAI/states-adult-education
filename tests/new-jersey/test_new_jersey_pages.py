"""Seam: src.states (to_text, check_identity, effective_date, notes) for a page of the Department of Education's Adult Education section on www.nj.gov. The
fixtures tests/fixtures/new-jersey/njdoe-*.html are the real pages fetched on 2026-12-16 UTC through the corpus Fetcher. A page prints the State's menus, the
section's side menu, a breadcrumb and a footer around its text; some pages hold an aside (the GED Testing Service box) beside the text column."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "new-jersey"
GED = (FIX / "njdoe-ged.html").read_bytes()
PATHWAYS = (FIX / "njdoe-pathways.html").read_bytes()
ACC = (FIX / "njdoe-accommodations.html").read_bytes()
HOST = "www.nj.gov"
SRC = {"id": "nj-njdoe-ged", "jurisdiction": "new-jersey", "doc_type": "procedure", "format": "html",
       "url": "https://www.nj.gov/education/adulted/pathways/ged", "title": "GED",
       "citation": "New Jersey Department of Education, Adult Education, GED"}


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="new-jersey", host=HOST)


def test_a_page_is_its_heading_then_its_text_column_in_the_order_printed():
    lines = page(GED).splitlines()
    assert lines[0] == "GED"
    assert lines[1].startswith("The pre-2014 GED test was a paper-based assessment")
    assert "Consent to Participate" in lines and "Test Scores" in lines


def test_the_states_menus_the_side_menu_the_breadcrumb_and_the_aside_are_not_read():
    text = page(GED)
    for chrome in ("Governor", "Pathways to a High School Diploma", "Diploma Verification Process", "Translation Disclaimer", "GED Testing Service, LLC, Washington, DC"):
        assert chrome not in text.split("\n")


def test_a_page_whose_text_column_is_wider_is_read_the_same_way():
    lines = page(ACC).splitlines()
    assert lines[0] == "How to Request Special Accommodations"
    assert lines[-1].startswith("It is the policy of the New Jersey State Board of Education")


def test_a_page_has_no_effective_date_because_it_prints_none():
    assert states.effective_date(page(GED), "procedure", "new-jersey") is None


def test_the_page_is_the_cited_one_when_its_heading_is_the_seed_title_and_not_when_it_only_mentions_it():
    states.check_identity(SRC, page(GED), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "Test Scores"}, page(GED), "html")


def test_a_page_with_no_text_column_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="text column"):
        page(b"<html><body><main><p>Just a paragraph.</p></main></body></html>")


def test_the_notes_say_what_was_read_and_what_was_not():
    notes = states.hook("new-jersey", "notes")(SRC, "html", "")
    assert "text column" in notes and "aside" in notes


def test_an_advisory_card_beside_the_column_is_read_after_the_text_and_other_asides_are_not():
    lines = page(PATHWAYS).splitlines()
    i = lines.index("Advisory")
    assert i > 1 and lines[i + 1] == ("None of the state-authorized test vendors recognizes online correspondence testing programs "
                                      "and neither does the New Jersey Department of Education.")
    assert lines[i + 2] == "Beware of Misleading Diploma Claims"
    assert not any("Washington, DC" in l for l in lines)
    assert "Advisory" not in page(GED).splitlines()

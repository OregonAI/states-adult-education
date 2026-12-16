"""Seam: src.states (to_text, check_identity, notes) for a page of the Texas Education Agency's high school equivalency (HSE) section on tea.texas.gov.
The fixtures tests/fixtures/texas/tea-*.html are the real pages fetched on 2026-12-16 UTC through the corpus Fetcher. A page prints the agency's
navigation, its "Related Content" list and its footer around the page's own text; only the heading and the content block are the page."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "texas"
ELIGIBILITY = (FIX / "tea-eligibility.html").read_bytes()
FAQ = (FIX / "tea-faq.html").read_bytes()
HOST = "tea.texas.gov"
SRC = {"id": "tx-tea-hse-eligibility", "jurisdiction": "texas", "url": "https://tea.texas.gov/student-readiness-and-high-school/certificate-high-school-equivalency/eligibility-requirements-high-school-equivalency-testing", "doc_type": "procedure", "format": "html",
       "title": "Eligibility Requirements for High School Equivalency Testing",
       "citation": "Texas Education Agency, Eligibility Requirements for High School Equivalency Testing"}


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="texas", host=HOST)


def test_a_page_is_its_heading_then_the_content_block_in_the_order_printed():
    lines = page(ELIGIBILITY).splitlines()
    assert lines[0] == "Eligibility Requirements for High School Equivalency Testing"
    assert lines[1].startswith("A resident of the state who has not graduated from an accredited high school is eligible")
    assert "- be 18 years of age*," in lines
    assert "16-Year-Old Test-Takers**" in lines


def test_the_agencys_navigation_related_content_list_and_footer_are_not_read():
    text = page(ELIGIBILITY)
    for chrome in ("Related Content", "Certificate / Transcript Search Information", "TEA resources", "Back to top", "Fraud Hotline"):
        assert chrome not in text


def test_a_question_and_answer_page_keeps_every_question_with_its_answer():
    lines = page(FAQ).splitlines()
    assert "- Can my testing center provide me with a copy of my certificate?" in lines
    assert lines[lines.index("- Can my testing center provide me with a copy of my certificate?") + 1].startswith(
        "No, the Texas Education Agency is the only entity authorized to issue certificates")


def test_the_page_is_the_cited_instrument_when_it_prints_the_seed_title_and_not_when_it_does_not():
    states.check_identity(SRC, page(ELIGIBILITY), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(SRC, page(FAQ), "html")


def test_a_page_with_no_content_block_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="content"):
        page(b"<html><body><h1>Title</h1><p>Just a paragraph.</p></body></html>")


def test_the_notes_say_what_was_read_and_what_was_not():
    notes = states.hook("texas", "notes")(SRC, "html", page(ELIGIBILITY))
    assert "heading" in notes and "Related Content" in notes

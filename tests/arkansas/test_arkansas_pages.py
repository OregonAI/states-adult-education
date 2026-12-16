"""Seam: src.states (to_text, check_identity, notes, extra_notes) for the Arkansas Division of Workforce Services' web pages (dws.arkansas.gov, a WordPress
site built with Elementor) and the note on a state's repost of a federal file. Fixtures in tests/fixtures/arkansas/ are real bytes fetched on 2026-12-16 UTC through
the corpus Fetcher: the GED page 'What You Need to Know' and the GED page 'Accommodations' (a list and a link)."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "arkansas"
KNOW = (FIX / "dws-what-you-need-to-know.html").read_bytes()
ACCOM = (FIX / "dws-accommodations.html").read_bytes()
HOST = "dws.arkansas.gov"


def page(raw):
    return states.to_text(raw, "html", "policy", jurisdiction="arkansas", host=HOST)


def test_a_page_is_the_content_widget_one_line_per_paragraph_and_nothing_of_the_menus():
    lines = page(KNOW).splitlines()
    assert lines[0] == "The test changed in 2014. The pencil and paper version of the GED® test expired at the end of 2013 in the United States. If you started testing but didn’t complete or didn’t pass before the old test expired at the end of 2013, your scores expired too."
    assert any(l.startswith("The Arkansas GED® Testing Program serves all Arkansans who are 16 years or older") for l in lines)
    for chrome in ("Rehabilitation Services", "Unemployment Claims", "Equal Opportunity", "All Rights Reserved"):
        assert not any(chrome in l for l in lines)


def test_a_list_keeps_its_bullets_and_a_link_keeps_only_its_words():
    lines = page(ACCOM).splitlines()
    assert "- A separate testing room" in lines
    assert "Download forms to apply for an accommodated test and more detailed information about accommodations." in lines
    assert not any("ged.com" in l for l in lines)


def test_a_page_with_no_content_widget_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="theme-post-content"):
        page(b"<html><body><main><p>Nothing here</p></main></body></html>")


SRC = {"id": "ar-dws-ged-what-you-need-to-know", "jurisdiction": "arkansas", "doc_type": "policy", "title": "GED: What You Need to Know",
       "identity_text": "The Arkansas GED® Testing Program serves all Arkansans", "citation": "Arkansas Division of Workforce Services, Adult Education web page: What You Need to Know"}


def test_a_page_is_the_cited_one_when_it_prints_the_identity_text_and_not_another_page():
    states.check_identity(SRC, page(KNOW), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(SRC, page(ACCOM), "html")


def test_the_notes_say_what_was_read_and_what_was_not_for_a_dws_page():
    note = states.hook("arkansas", "notes")({"doc_type": "policy"}, "html", page(KNOW))
    assert "theme-post-content" in note and "[email protected]" in note


def test_a_state_repost_of_a_federal_file_is_labelled_a_repost_in_the_conversion_notes():
    extra = states.hook("arkansas", "extra_notes")
    src = {"doc_type": "procedure", "tags": ["standards-instruction", "repost"], "url": "https://dws.arkansas.gov/wp-content/uploads/ccrstandardsadulted.pdf"}
    note = extra(src, "pdf", "", None, "")
    assert "repost" in note and "federal" in note and src["url"] in note
    assert extra({"doc_type": "procedure", "tags": ["accountability"], "url": "x"}, "pdf", "", None, "") == ""

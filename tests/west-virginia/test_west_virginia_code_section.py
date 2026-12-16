"""Seam: src.states (to_text, check_identity, effective_date, notes) for a section of the West Virginia Code on code.wvlegislature.gov. The
fixture tests/fixtures/west-virginia/wv-code-18b-2b-2.html is the real page of section 18B-2B-2 fetched on 2026-12-16 UTC through the corpus
Fetcher. The page prints the Legislature's menus, the article's section list loader and the Previous and Next links around the section."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "west-virginia"
SECTION = (FIX / "wv-code-18b-2b-2.html").read_bytes()
HOST = "code.wvlegislature.gov"
SRC = {"id": "wv-code-18b-2b-2", "jurisdiction": "west-virginia", "doc_type": "statute", "format": "html",
       "url": "https://code.wvlegislature.gov/18B-2B-2/", "title": "Definitions", "citation": "W. Va. Code §18B-2B-2"}


def page(raw=SECTION):
    return states.to_text(raw, "html", "statute", jurisdiction="west-virginia", host=HOST)


def test_a_section_is_its_article_heading_its_own_heading_and_its_subsections_in_the_order_printed():
    lines = page().splitlines()
    assert lines[0] == "ARTICLE 2B. WEST VIRGINIA COUNCIL FOR COMMUNITY AND TECHNICAL COLLEGE EDUCATION."
    assert lines[1] == "§18B-2B-2. Definitions."
    assert lines[3].startswith('(a) "Adult basic education" means adult basic skills education designed to improve the basic literacy needs of adults')
    assert lines[-1].endswith("means the West Virginia council for community and technical college education.")
    assert len(lines) == 8


def test_the_legislatures_menus_the_neighbouring_sections_and_the_page_loader_are_not_read():
    text = page()
    for chrome in ("Enrolled Bills", "All Articles", "Previous", "Next", "Loading Articles", "[Image]", "CHAPTER 18B", "Article 2C"):
        assert chrome not in text


def test_the_section_is_the_cited_one_when_its_number_is_the_start_of_its_heading_and_not_when_it_only_mentions_it():
    states.check_identity(SRC, page(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "citation": "W. Va. Code §18B-2B-3"}, page(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "citation": "W. Va. Code §18B-2B"}, page(), "html")


def test_a_page_with_no_section_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="section"):
        page(b"<html><body><div class='entry-content'><p>Nothing here.</p></div></body></html>")


def test_a_statute_gets_no_effective_date_and_the_notes_say_what_was_read():
    assert states.effective_date(page(), "statute", "west-virginia") is None
    notes = states.hook("west-virginia", "notes")(SRC, "html", page())
    assert "entry-content" not in notes and "Previous" in notes

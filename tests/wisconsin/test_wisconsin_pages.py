"""Seam: src.states (to_text, check_identity, effective_date, notes) for one section of the Administrative Code on docs.legis.wisconsin.gov. The fixtures
tests/fixtures/wisconsin/legis-*.html are the real pages fetched on 2026-12-16 UTC through the corpus Fetcher: PI 5.03 at its single-section address, and
Chapter TCS 3 at its chapter address, which serves only a window of the chapter (its last printed line is TCS 3.05 (2)) and hides a link that loads the rest."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "wisconsin"
PI503 = (FIX / "legis-pi-5-03.html").read_bytes()
TCS3 = (FIX / "legis-tcs-3-window.html").read_bytes()
HOST = "docs.legis.wisconsin.gov"
SRC = {"id": "wi-pi-5-03", "jurisdiction": "wisconsin", "doc_type": "rule", "format": "html",
       "url": "https://docs.legis.wisconsin.gov/code/admin_code/pi/5/03?view=section", "identity_text": "PI 5.03 Eligibility.",
       "title": "PI 5.03 Eligibility", "citation": "Wis. Admin. Code PI 5.03"}


def page(raw=PI503):
    return states.to_text(raw, "html", "rule", jurisdiction="wisconsin", host=HOST)


def test_a_section_is_its_number_and_heading_its_subsections_and_its_history_in_the_order_printed():
    lines = page().splitlines()
    assert lines[0].startswith("PI 5.03 Eligibility. No person may be granted a high school equivalency diploma")
    assert lines[1].startswith("(1) Is a resident of Wisconsin for voting purposes")
    assert lines[-2].startswith("(c) Development of a plan for completion")
    assert lines[-1].startswith("History: Cr. Register, February, 1988, No. 386, eff. 7-1-88;") and lines[-1].endswith("eff. 8-1-26.")


def test_the_legislatures_menus_navigation_links_and_cross_reference_labels_are_not_read():
    text = page()
    for chrome in ("Skip navigation", "Senate", "Up", "Down", "Admin. Rules"):
        assert chrome not in text.split("\n")
    assert "PI 5.03(1)\n" not in text and "PI 5.03(4)(a)" not in text


def test_a_section_gets_no_effective_date_from_the_page_because_the_history_dates_each_amendment_not_the_text():
    assert states.effective_date(page(), "rule", "wisconsin") is None


def test_the_section_is_the_cited_one_when_it_opens_with_the_identity_text_and_not_otherwise():
    states.check_identity(SRC, page(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "identity_text": "PI 5.04 Something."}, page(), "html")


def test_a_chapter_window_that_stops_before_the_end_of_the_chapter_is_refused_not_mirrored_as_the_chapter():
    with pytest.raises(ValueError, match="window"):
        page(TCS3)


def test_a_page_with_no_document_block_is_refused():
    with pytest.raises(ValueError, match="document"):
        page(b"<html><body><h1>Title</h1><p>Just a paragraph.</p></body></html>")

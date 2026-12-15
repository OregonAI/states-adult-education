"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Virginia's sources outside the plan: a section of the
Code of Virginia and a chapter of the Virginia Administrative Code, as the Virginia Law portal (law.lis.virginia.gov) prints them. The
fixtures in tests/fixtures/virginia/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "virginia"
HSE = (FIX / "code-section-22-1-254-2.html").read_bytes()
NONPROFIT = (FIX / "code-section-22-1-225-1.html").read_bytes()
CHAPTER = (FIX / "admincode-chapter-8vac20-30.html").read_bytes()


def code(raw):
    return states.to_text(raw, "html", "statute", jurisdiction="virginia", host="law.lis.virginia.gov")


def admin(raw):
    return states.to_text(raw, "html", "rule", jurisdiction="virginia", host="law.lis.virginia.gov")


def test_a_section_is_its_heading_its_text_and_its_history_one_line_a_paragraph():
    lines = code(HSE).splitlines()
    assert lines[0] == "§ 22.1-254.2. Testing for high school equivalency; eligibility; guidelines."
    assert lines[-1].startswith("1989, c. 225;")
    assert len(lines) > 3


def test_the_portals_print_header_navigation_and_print_date_are_not_read():
    text = code(HSE)
    for furniture in ("Table of Contents", "Popular Names", "Search Title", "Creating a Report"):
        assert furniture not in text


def test_a_section_page_is_the_cited_section_by_its_first_line():
    src = {"id": "va-code-22-1-254-2", "jurisdiction": "virginia", "doc_type": "statute", "url": "https://law.lis.virginia.gov/vacode/title22.1/chapter14/section22.1-254.2/",
           "citation": "Code of Virginia § 22.1-254.2", "title": "Testing for high school equivalency; eligibility; guidelines", "identity_text": "§ 22.1-254.2"}
    states.check_identity(src, code(HSE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**src, "identity_text": "§ 22.1-254"}, code(HSE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**src, "identity_text": "§ 22.1-225.1"}, code(HSE), "html")


def test_a_statute_has_no_effective_date_and_a_section_prints_no_version():
    assert states.effective_date(code(HSE), "statute", "virginia") is None
    assert states.source_version(code(HSE), "statute", "virginia", "html") == ""


def test_a_whole_chapter_page_of_the_administrative_code_is_every_rule_in_the_order_printed():
    lines = admin(CHAPTER).splitlines()
    assert lines[0] == "Chapter 30. Regulations Governing Adult High School Programs"
    assert lines[1] == "8VAC20-30-10. Responsibility."
    assert "Local school officials are responsible for evaluating and awarding credit for educational achievement, other than that earned in the high school program." in lines
    assert sum(1 for l in lines if l.startswith("8VAC20-30-")) == 7


def test_a_chapter_page_has_no_single_effective_date():
    assert states.effective_date(admin(CHAPTER), "rule", "virginia") is None


def test_a_page_that_is_not_a_section_or_chapter_page_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="no Code of Virginia section"):
        code(CHAPTER)
    with pytest.raises(ValueError, match="no Virginia Administrative Code text"):
        admin(HSE)


def test_the_notes_say_how_each_kind_of_page_was_read():
    sec = ingest.conversion_notes({"id": "x", "jurisdiction": "virginia", "doc_type": "statute", "format": "html", "url": "https://law.lis.virginia.gov/vacode/title22.1/chapter14/section22.1-254.2/"}, "html", code(HSE))
    assert "Virginia Law portal" in sec and "history note" in sec
    rule = ingest.conversion_notes({"id": "y", "jurisdiction": "virginia", "doc_type": "rule", "format": "html", "url": "https://law.lis.virginia.gov/admincodefull/title8/agency20/chapter30"}, "html", admin(CHAPTER))
    assert "Administrative Code" in rule

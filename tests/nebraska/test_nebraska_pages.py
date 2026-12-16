"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for a page of the Department of Education's Adult Education and
GED section on www.education.ne.gov and for a section of the Revised Statutes on www.nebraskalegislature.gov. The fixtures tests/fixtures/nebraska/*.html are
the real pages fetched on 2026-12-16 UTC through the corpus Fetcher. A department page prints the department's menus, the section's menu and a feedback
form around its text; a statute page prints the Legislature's menus around the `statute` block."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "nebraska"
PASSED = (FIX / "nde-youve-passed.html").read_bytes()
RETAKE = (FIX / "nde-retake-policy.html").read_bytes()
S730 = (FIX / "legislature-79-730.html").read_bytes()
S11133 = (FIX / "legislature-79-11-133.html").read_bytes()
NDE, LEG = "www.education.ne.gov", "www.nebraskalegislature.gov"
SRC = {"id": "ne-nde-ged-retake-policy", "jurisdiction": "nebraska", "doc_type": "policy", "format": "html",
       "url": "https://www.education.ne.gov/aded/nebraska-ged-test-retake-policy/", "title": "Nebraska GED Test Retake Policy",
       "citation": "Nebraska Department of Education, Nebraska GED Test Retake Policy"}
STATUTE = {"id": "ne-rs-79-730", "jurisdiction": "nebraska", "doc_type": "statute", "format": "html",
           "url": "https://www.nebraskalegislature.gov/laws/statutes.php?statute=79-730", "identity_text": "79-730.",
           "title": "Diploma of high school equivalency; issuance by Commissioner of Education; conditions.",
           "citation": "Neb. Rev. Stat. 79-730"}


def page(raw, host=NDE, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="nebraska", host=host)


def test_a_department_page_is_its_heading_its_text_and_the_updated_line_in_the_order_printed():
    lines = page(RETAKE).splitlines()
    assert lines[0] == "Nebraska GED Test Retake Policy"
    assert lines[1].startswith("According to current rule, there is a mandatory waiting period of thirty days")
    assert lines[-1] == "Updated September 23, 2024 11:35am"


def test_the_departments_menus_the_sections_menu_and_the_feedback_form_are_not_read():
    text = page(PASSED, doc_type="procedure")
    for chrome in ("Jump To Content", "Student Application Portal", "Questions, Comments, or Corrections", "Leave this blank", "External Link Disclaimer"):
        assert chrome not in text
    assert text.splitlines()[0] == "You’ve Passed All the Tests!"
    assert text.splitlines()[-1] == "Updated July 20, 2026 10:47am"


def test_the_updated_line_is_the_pages_source_version_and_not_an_effective_date():
    text = page(RETAKE)
    assert states.source_version(text, "policy", "nebraska", "html") == "Updated September 23, 2024 11:35am"
    assert states.effective_date(text, "policy", "nebraska") is None


def test_a_statute_is_its_number_heading_text_and_source_notes_without_the_legislatures_menus():
    lines = page(S730, LEG, "statute").splitlines()
    assert lines[0] == "79-730."
    assert lines[1] == "Diploma of high school equivalency; issuance by Commissioner of Education; conditions."
    assert lines[2].startswith("The Commissioner of Education may issue a diploma of high school equivalency")
    assert "Laws 1959, c. 399, § 1, p. 1358;" in "\n".join(lines)
    assert "Privacy Policy" not in "\n".join(lines) and "View Statute" not in "\n".join(lines)


def test_a_statute_gets_no_effective_date_because_its_source_notes_date_the_amending_act():
    assert states.effective_date(page(S730, LEG, "statute"), "statute", "nebraska") is None
    assert "Effective Date: July 18, 2026" in page(S730, LEG, "statute")


def test_a_department_page_is_the_cited_one_when_its_heading_is_the_seed_title_and_not_when_it_only_mentions_it():
    states.check_identity(SRC, page(RETAKE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "Nebraska GED Test Retake"}, page(PASSED, doc_type="procedure"), "html")


def test_a_statute_page_is_the_cited_section_when_it_prints_the_number_as_its_first_line():
    states.check_identity(STATUTE, page(S730, LEG, "statute"), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**STATUTE, "identity_text": "79-731."}, page(S730, LEG, "statute"), "html")


def test_a_page_with_no_content_block_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="primary-content"):
        page(b"<html><body><h1>Title</h1><p>Just a paragraph.</p></body></html>")
    with pytest.raises(ValueError, match="statute"):
        page(b"<html><body><h1>Title</h1><p>Just a paragraph.</p></body></html>", LEG, "statute")


def test_the_notes_say_what_was_read_and_what_was_not():
    notes = states.hook("nebraska", "notes")
    assert "primary-content" not in notes(SRC, "html", "") and "feedback form" in notes(SRC, "html", "")
    assert "menus" in notes(STATUTE, "html", "") and "Source" in notes(STATUTE, "html", "")

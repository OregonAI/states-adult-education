"""Seam: src.states (to_text, check_identity, effective_date, notes) for a page of the Department of Labor and Workforce Development's Adult Education
section on www.tn.gov. The fixtures tests/fixtures/tennessee/tn-*.html are the real pages fetched on 2026-12-16 UTC through the corpus Fetcher. A page
prints the department's menus, its sidebar of boxes ("Explore Adult Education") and its footer around the page's own text, which is the `article`."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "tennessee"
POLICY = (FIX / "tn-student-eligibility.html").read_bytes()
PATHWAYS = (FIX / "tn-new-pathways.html").read_bytes()
HOST = "www.tn.gov"
SRC = {"id": "tn-student-eligibility-policy", "jurisdiction": "tennessee", "doc_type": "policy", "format": "html",
       "url": "https://www.tn.gov/content/tn/workforce/jobs-and-education/ae/aer/provider-resources/policies/student-eligibility.html",
       "title": "Student Eligibility Policy", "citation": "Tennessee Department of Labor and Workforce Development, Adult Education, Student Eligibility Policy"}


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="tennessee", host=HOST)


def test_a_policy_page_is_its_heading_its_dates_and_its_text_in_the_order_printed():
    lines = page(POLICY).splitlines()
    assert lines[0] == "Student Eligibility Policy"
    assert lines[1] == "Effective Date: February 20, 2026 | Date Issued: February 20, 2026 | Last Version: August 26, 2025"
    assert "- who has attained 16 years of age;" in lines
    assert lines[-1] == "3 See WIOA Title II Sec. 203(7)"


def test_the_departments_menus_and_footer_are_not_read():
    text = page(POLICY)
    for chrome in ("Skip to Main Content", "Go to TN.gov", "Print This Page", "Commissioner", "Web Policies"):
        assert chrome not in text


def test_the_sidebar_of_boxes_that_the_article_holds_is_not_the_page():
    text = page(PATHWAYS)
    assert text.splitlines()[-1] == "Students can retake CASAS GOALS after 40 hours of instruction in that content area."
    assert "Explore Adult Education" not in text and "Find Your Program" not in text


def test_the_effective_date_is_the_one_the_page_labels_and_a_page_with_no_label_has_none():
    assert states.effective_date(page(POLICY), "policy", "tennessee") == "2026-02-20"
    assert states.effective_date(page(PATHWAYS, "procedure"), "procedure", "tennessee") is None


def test_the_page_is_the_cited_instrument_when_its_heading_is_the_seed_title_and_not_when_it_only_mentions_it():
    states.check_identity(SRC, page(POLICY), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "Student Data Policy"}, page(POLICY), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "Eligible Individuals"}, page(POLICY), "html")


def test_a_page_with_no_article_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="article"):
        page(b"<html><body><h1>Title</h1><p>Just a paragraph.</p></body></html>")


def test_the_notes_say_what_was_read_and_what_was_not():
    notes = states.hook("tennessee", "notes")(SRC, "html", page(POLICY))
    assert "article" in notes and "Explore Adult Education" in notes

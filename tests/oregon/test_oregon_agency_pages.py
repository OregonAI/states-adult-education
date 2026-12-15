"""Seam: src.states (to_text, notes, check_identity) for the Oregon Department of Education's GED Option program page
(www.oregon.gov/ode). Fixture in tests/fixtures/oregon/: the real bytes of the page "Resources for Testers", fetched on
2026-12-14 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "oregon"
TESTERS = (FIX / "ode-ged-resources-for-testers.html").read_bytes()
SRC = {"id": "or-ode-ged-resources-for-testers", "jurisdiction": "oregon", "doc_type": "procedure", "format": "html",
       "citation": "ODE, Oregon GED Option Program: Resources for Testers",
       "title": "Resources for Testers (age 16-18), Oregon GED Option Program",
       "identity_text": "GED Option / High School Equivalency Programs (for youth ages 16-18)"}


def page(raw=TESTERS):
    return states.to_text(raw, "html", "procedure", jurisdiction="oregon", host="www.oregon.gov")


def test_the_page_is_its_heading_and_its_content_region_one_line_per_paragraph_and_list_item():
    lines = page().splitlines()
    assert lines[0] == "Resources for Testers"
    assert lines[1] == "GED Option / High School Equivalency Programs (for youth ages 16-18)"
    assert ("There are a variety of reasons for pursuing a high school equivalency certificate rather than a high school "
            "diploma to prepare for college and career. Youth between the ages of 16 and 18 may take the test under the "
            "following circumstances:") == lines[2]
    assert lines[3:7] == ["- They are enrolled in a GED Option Program, or a school that has a GED program",
                          "- They have parent/guardian permission", "- They are an emancipated minor", "- They are married"]
    assert lines[-1] == ("For additional information, please contact Annie Marges, Alternative Education Options Specialist: "
                         "annie.marges@ode.oregon.gov")


def test_the_site_navigation_the_footer_and_the_cookie_furniture_are_not_read():
    text = page()
    for furniture in ("Site Navigation", "Relevant Statutes and Rules", "Notice of Nondiscrimination", "Email our Front Desk",
                      "How to recognize an official Oregon website", "Back to Top"):
        assert furniture not in text


def test_a_related_rule_is_read_as_the_label_the_page_prints_not_as_the_rule_its_link_leads_to():
    assert "- OAR 589-077-0400: Requirements" in page().splitlines()
    assert "589-007-0400" not in page()


def test_a_page_with_no_content_region_is_refused():
    with pytest.raises(ValueError, match="no content region"):
        page(b"<html><body><h1 class='or-page-title'>x</h1>Access denied</body></html>")


def test_the_page_is_the_cited_one_when_it_prints_the_identity_phrase():
    states.check_identity(SRC, page(), "html")
    with pytest.raises(ValueError, match="not the cited instrument"):
        states.check_identity({**SRC, "identity_text": "Oregon Diploma requirements"}, page(), "html")


def test_the_notes_say_what_was_read_and_that_link_targets_are_not_text():
    notes = ingest.conversion_notes(SRC, "html", page())
    assert "navigation" in notes and "footer" in notes and "links" in notes.lower()

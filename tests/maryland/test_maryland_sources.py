"""Seam: src.states (to_text, check_identity, effective_date, notes) for Maryland's own sources: a page of the Department of Labor's adult education site (labor.maryland.gov/adultliteracy). Fixtures in tests/fixtures/maryland/
are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "maryland"
WITHDRAWAL = (FIX / "labor-gedformswithdrawal.html").read_bytes()
SOLICITATION = (FIX / "labor-aeadulthsproposals.html").read_bytes()
LABOR = "labor.maryland.gov"


def text(raw, doc_type, host):
    return states.to_text(raw, "html", doc_type, jurisdiction="maryland", host=host)


# ---- a page of the Department of Labor's site -------------------------------------------------------------------------------

def test_a_department_page_is_its_heading_and_blocks_without_the_menus_banner_and_footer():
    lines = text(WITHDRAWAL, "policy", LABOR).splitlines()
    assert lines[0] == "Information & Forms for Underage and/or Homeschool Test Takers - Adult Education and Literacy Services"
    assert lines[1].startswith("Test takers must be at least 16 years of age to take the GED Test. Testers under 18 years of age")
    assert "School Withdrawal/Exemption Form PDF" in lines
    whole = "\n".join(lines)
    assert "Skip to" not in whole and "zaraz" not in whole


def test_the_sites_email_protection_text_is_kept_as_the_page_serves_it():
    assert "e-mailing the completed form to [email protected]." in text(WITHDRAWAL, "policy", LABOR)


def test_a_grant_page_with_a_sections_list_keeps_each_heading_and_line_in_order():
    lines = text(SOLICITATION, "grant_competition", "labor.maryland.gov").splitlines()
    assert lines[0] == "Adult High School Program - Solicitation for Proposals - Adult Education and Literacy Services"
    assert lines[1:3] == ["Eligible Applicants", lines[2]] and lines[2].startswith("Private non-profit organizations")
    assert "Proposal submission deadline: March 6, 2026" in lines
    assert lines[-2:] == ["Laura Ostrowski, Maryland Department of Labor", "Kellise Williamson, Maryland State Department of Education"]


def test_the_www_host_of_the_same_site_is_read_the_same_way():
    assert text(WITHDRAWAL, "policy", "www.labor.maryland.gov") == text(WITHDRAWAL, "policy", LABOR)


def test_a_page_with_no_main_region_and_heading_is_refused():
    with pytest.raises(ValueError, match="no main region with a heading"):
        text(b"<html><body><div><h1>Page</h1></div></body></html>", "policy", LABOR)


def test_a_department_page_notes_name_what_is_not_read():
    src = {"id": "x", "doc_type": "policy", "format": "html"}
    note = states.hook("maryland", "notes")(src, "html", "")
    assert "menus, alert banner and footer are not read" in note and "[email protected]" in note
    assert states.hook("maryland", "notes")({**src, "doc_type": "rule"}, "html", "") is None      # a rule is read from XML now, never from a page

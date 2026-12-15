"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Massachusetts' sources outside the plan:
the Legislature's page for a section of the General Laws (malegislature.gov), DESE's page for a whole regulation (`?section=all`),
and DESE's own pages (www.doe.mass.edu) in the three templates the held pages use: the standard page (a `col-md-9` column), the
older High School Equivalency home page (a `col-md-6` column) and the `news.aspx` page (a policy memo set in a `container`
section under the site banner). Fixtures in tests/fixtures/massachusetts/ are real bytes fetched on 2026-12-15 through the Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "massachusetts"
SECTION = (FIX / "malegislature-c69-s1h.html").read_bytes()
CMR47 = (FIX / "dese-603cmr47.html").read_bytes()
MEMO = (FIX / "dese-policy-memo-2025-05.html").read_bytes()
NEWS_MEMO = (FIX / "dese-news-policy-memo-02-2020.html").read_bytes()
HSE_HOME = (FIX / "dese-hse-home.html").read_bytes()
HSE_ELIG = (FIX / "dese-hse-eligibility.html").read_bytes()
GRANT = (FIX / "dese-grant-0285-0563.html").read_bytes()
ACCOUNTABILITY = (FIX / "dese-acls-accountability.html").read_bytes()


def text(raw, doc_type, host="www.doe.mass.edu"):
    return states.to_text(raw, "html", doc_type, jurisdiction="massachusetts", slice_=None, host=host)


# ---- a section of the General Laws --------------------------------------------------------------------------------------

STATUTE = {"id": "ma-mgl-c69-s1h", "jurisdiction": "massachusetts", "doc_type": "statute", "citation": "M.G.L. c. 69, § 1H",
           "title": "Section 1H: Adult basic education and literacy services system; grants; objectives"}


def test_a_section_is_its_heading_then_one_line_a_paragraph():
    lines = text(SECTION, "statute", "malegislature.gov").splitlines()
    assert lines[0] == "Section 1H: Adult basic education and literacy services system; grants; objectives"
    assert lines[1].startswith("Section 1H. Notwithstanding any general or special law to the contrary, the department")


def test_a_section_is_the_cited_one_when_it_opens_on_its_own_heading():
    states.check_identity(STATUTE, text(SECTION, "statute", "malegislature.gov"), "html")
    with pytest.raises(ValueError, match="not M.G.L. c. 69, § 1G"):
        states.check_identity({**STATUTE, "citation": "M.G.L. c. 69, § 1G"}, text(SECTION, "statute", "malegislature.gov"), "html")


# ---- 603 CMR 47.00 -------------------------------------------------------------------------------------------------------

RULE = {"id": "ma-603-cmr-47", "jurisdiction": "massachusetts", "doc_type": "rule", "citation": "603 CMR 47.00",
        "title": "603 CMR 47.00: Licensure of Adult Basic Education Teachers and Preparation Program Approval"}


def test_a_regulation_is_its_number_title_contents_adoption_line_and_sections():
    lines = text(CMR47, "rule").splitlines()
    assert lines[:2] == ["603 CMR 47.00", "Licensure of Adult Basic Education Teachers and Preparation Program Approval"]
    assert "47.01: Purpose and Authority" in lines
    assert "Most Recently Amended by the Board of Education June 22, 2004" in lines
    assert not any(l.startswith("Disclaimer") for l in lines)


def test_a_regulation_prints_its_last_amendment_as_its_version_and_no_effective_date():
    t = text(CMR47, "rule")
    assert states.source_version(t, "rule", "massachusetts", "html") == "Most Recently Amended by the Board of Education June 22, 2004"
    assert states.effective_date(t, "rule", "massachusetts") is None


# ---- DESE's pages ---------------------------------------------------------------------------------------------------------

PAGE = {"id": "ma-acls-accountability", "jurisdiction": "massachusetts", "doc_type": "procedure", "format": "html",
        "citation": "ACLS, Accountability System (web page)", "title": "Accountability System"}


def test_a_standard_page_is_its_main_column_and_the_last_updated_line_the_page_prints():
    lines = text(ACCOUNTABILITY, "procedure").splitlines()
    assert lines[0] == "Accountability System"
    assert lines[-1] == "Last Updated: December 3, 2021"
    assert "Components of Accountability" in lines
    assert not any("Security Portal" in l or "Skip to main content" in l for l in lines)
    assert states.source_version("\n".join(lines), "procedure", "massachusetts", "html") == "Last Updated: December 3, 2021"


def test_the_older_hse_home_page_is_read_from_its_own_column_with_the_hidden_expansions_left_out():
    lines = text(HSE_HOME, "procedure").splitlines()
    assert lines[0] == "HSE Testing Program"
    assert "Combining GED® and HiSET® Scores" in lines
    assert not any("Contact Us" in l for l in lines)            # the third column
    assert "General Educational Development" not in " ".join(lines)


def test_a_policy_memo_set_in_a_news_page_is_its_memo_title_and_body_without_the_site_banner():
    lines = text(NEWS_MEMO, "policy").splitlines()
    assert lines[0] == "ACLS Policy Memo #02-2020 Curriculum Alignment and PQR Ratings"
    assert "Adult and Community Learning Services (ACLS)" not in lines
    assert "Date:" in " ".join(lines) or any(l.startswith("Date") for l in lines)


def test_a_page_is_the_cited_one_only_when_it_opens_on_its_own_title():
    t = text(ACCOUNTABILITY, "procedure")
    states.check_identity(PAGE, t, "html")
    with pytest.raises(ValueError, match="not the cited page"):
        states.check_identity({**PAGE, "title": "Assessment"}, t, "html")


def test_a_grant_competition_page_is_read_as_a_dese_page_and_prints_its_period_and_amount():
    lines = text(GRANT, "grant_competition").splitlines()
    assert lines[0] == "FY2027: Adult Education in Correctional Institutions Continuation"
    assert "Fund Codes: 0285/0563" in lines
    assert any(l.startswith("Approximately $1,567,475 is available.") for l in lines)
    assert states.effective_date("\n".join(lines), "grant_competition", "massachusetts") is None


def test_a_page_whose_layout_has_no_main_column_is_refused():
    with pytest.raises(ValueError, match="no main content"):
        text(b"<html><body><main><p>nothing</p></main></body></html>", "procedure")


def test_the_conversion_notes_say_what_the_reader_left_out():
    notes = ingest.conversion_notes(PAGE, "html", text(ACCOUNTABILITY, "procedure"))
    assert "navigation" in notes and "Last Updated" in notes
    news = ingest.conversion_notes({**PAGE, "doc_type": "policy"}, "html", text(NEWS_MEMO, "policy"))
    assert "banner" in news

"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Indiana's sources outside the plan: the
Indiana Code title file (iga.in.gov/ic/2026/Title_22.html, cut into sections), a page of the Department of Workforce Development's
site (www.in.gov/dwd) and the DWD policy PDFs. Fixtures in tests/fixtures/indiana/ are real bytes fetched on 2026-12-15 through the
Fetcher; the Code excerpt is cut with unchanged bytes from the Title 22 file (the page head, then the chapters 18 to 20 of IC
22-4.1, the text between the heading of chapter 18 and the heading of chapter 21)."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "indiana"
TITLE22 = (FIX / "ic-title-22-chapters-18-to-20-excerpt.html").read_bytes()
HSE_PAGE = (FIX / "dwd-indiana-hse-page.html").read_bytes()
POLICY_2019 = (FIX / "dwd-policy-2019-01-change-8.pdf").read_bytes()
POLICY_2013 = (FIX / "dwd-policy-2013-07-change-1.pdf").read_bytes()

CH18 = {"section_start": "22-4.1-18-1", "section_end_before": "22-4.1-20-0.5"}
CH20 = {"section_start": "22-4.1-20-0.5", "section_end_before": "22-4.1-21-1"}


def ic(slice_, page=TITLE22):
    return states.to_text(page, "html", "statute", jurisdiction="indiana", slice_=slice_, host="iga.in.gov")


def entry(**kw):
    src = {"id": "in-ic-22-4-1-18", "jurisdiction": "indiana", "doc_type": "statute", "citation": "IC 22-4.1-18",
           "title": "IC 22-4.1-18: Chapter 18. Indiana High School Equivalency Diploma Program",
           "identity_text": "Sec. 1.", "slice": CH18}
    src.update(kw)
    return src


def test_a_chapter_slice_runs_from_its_first_section_heading_and_stops_at_the_next_chapters_heading():
    lines = ic(CH18).splitlines()
    assert lines[0] == "IC 22-4.1-18-1 Applicability of chapter"
    assert "IC 22-4.1-18-5 High school equivalency certificate and GED diplomas equivalent" in lines
    assert not any("22-4.1-19" in l or "22-4.1-20" in l for l in lines)         # the repealed chapter 19 is not part of it


def test_a_chapter_slice_whose_end_heading_does_not_follow_it_is_refused():
    with pytest.raises(ValueError, match="does not follow"):
        ic({"section_start": "22-4.1-18-1", "section_end_before": "22-4.1-99-1"})


def test_a_chapter_is_the_cited_one_when_every_section_it_prints_is_in_that_chapter():
    states.check_identity(entry(), ic(CH18), "html")
    states.check_identity(entry(id="in-ic-22-4-1-20", citation="IC 22-4.1-20", slice=CH20, identity_text="Sec. 0.5."), ic(CH20), "html")
    with pytest.raises(ValueError, match="is not IC 22-4.1-20"):
        states.check_identity(entry(citation="IC 22-4.1-20"), ic(CH18), "html")


def test_a_title_file_is_never_a_document_without_a_slice():
    with pytest.raises(ValueError, match="must slice"):
        ic(None)


def test_a_statute_has_no_single_effective_date_the_file_prints():
    t = ic(CH18)
    assert states.effective_date(t, "statute", "indiana") is None


def test_the_conversion_notes_name_the_sections_and_the_title_file():
    notes = ingest.conversion_notes(entry(), "html", ic(CH18))
    assert "22-4.1-18-1" in notes and "22-4.1-20-0.5" in notes and "title" in notes


# ---- a page of the DWD site -----------------------------------------------------------------------------------------------

PAGE = {"id": "in-hse-page", "jurisdiction": "indiana", "doc_type": "procedure", "format": "html",
        "citation": "DWD, The Indiana High School Equivalency Exam (web page)", "title": "The Indiana High School Equivalency Exam (HSE)"}


def test_a_dwd_page_is_its_h1_and_article_without_the_site_menus_footer_and_ask_dwd_overlay():
    lines = states.to_text(HSE_PAGE, "html", "procedure", jurisdiction="indiana", slice_=None, host="www.in.gov").splitlines()
    assert lines[0] == "The Indiana High School Equivalency Exam (HSE)"
    assert "Who can take the HSE?" in lines
    assert not any("Ask DWD" in l or "Job Seekers" in l for l in lines)


def test_a_page_is_the_cited_one_only_when_it_opens_on_its_own_title():
    t = states.to_text(HSE_PAGE, "html", "procedure", jurisdiction="indiana", slice_=None, host="www.in.gov")
    states.check_identity(PAGE, t, "html")
    with pytest.raises(ValueError, match="not the cited page"):
        states.check_identity({**PAGE, "title": "Adult Education"}, t, "html")


def test_a_page_without_the_dwd_main_article_is_refused():
    with pytest.raises(ValueError, match="no main article"):
        states.to_text(b"<html><body><main><p>x</p></main></body></html>", "html", "procedure", jurisdiction="indiana", slice_=None, host="www.in.gov")


# ---- a DWD policy memo (PDF) ---------------------------------------------------------------------------------------------

def test_a_policy_prints_its_own_date_line_and_that_is_its_version_not_an_effective_date():
    from src import ingest_common
    t = ingest_common.pdf_to_text(POLICY_2013)
    assert states.source_version(t, "policy", "indiana", "pdf") == "Date: July 30, 2025"
    assert states.effective_date(t, "policy", "indiana") is None
    t19 = ingest_common.pdf_to_text(POLICY_2019)
    assert states.source_version(t19, "policy", "indiana", "pdf").startswith("Date: July 1")

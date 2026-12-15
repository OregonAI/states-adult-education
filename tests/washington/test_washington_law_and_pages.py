"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Washington's RCW and WAC chapter pages
(app.leg.wa.gov), the SBCTC Policy Manual chapter pages and the SBCTC Basic Education for Adults handbook pages (www.sbctc.edu).
Fixtures in tests/fixtures/washington/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "washington"
WAC_131_48 = (FIX / "wac-131-48.html").read_bytes()
RCW_28A_305 = (FIX / "rcw-28a-305.html").read_bytes()
POLICY_4 = (FIX / "sbctc-policy-chapter-4.html").read_bytes()
ELIGIBLE = (FIX / "sbctc-beda-eligible-students.html").read_bytes()


def text(raw, doc_type, slice_=None, host="app.leg.wa.gov"):
    return states.to_text(raw, "html", doc_type, jurisdiction="washington", slice_=slice_, host=host)


# ---- a WAC chapter, whole ----------------------------------------------------------------------------------------------

CHAPTER = {"id": "wa-wac-131-48", "jurisdiction": "washington", "doc_type": "rule", "citation": "WAC chapter 131-48",
           "title": "Chapter 131-48 WAC — HIGH SCHOOL EQUIVALENCY CERTIFICATE"}


def test_a_wac_chapter_is_its_heading_the_last_update_line_and_every_section_with_its_history_note():
    lines = text(WAC_131_48, "rule").splitlines()
    assert lines[0] == "Chapter 131-48 WAC — HIGH SCHOOL EQUIVALENCY CERTIFICATE"
    assert lines[1] == "Last update: 1/20/17"
    assert "131-48-010 Authority." in lines and "131-48-140 Effect of high school equivalency certificate." in lines
    assert sum(l.startswith("[Statutory Authority:") for l in lines) == 11
    assert "Legislative questions or comments" not in "\n".join(lines)


def test_a_chapter_is_the_cited_one_when_it_opens_on_its_own_heading_and_has_no_single_effective_date():
    t = text(WAC_131_48, "rule")
    states.check_identity(CHAPTER, t, "html")
    with pytest.raises(ValueError, match="not WAC chapter 131-49"):
        states.check_identity({**CHAPTER, "citation": "WAC chapter 131-49"}, t, "html")
    assert states.effective_date(t, "rule", "washington") is None
    assert states.source_version(t, "rule", "washington", "html") == "Last update: 1/20/17"


def test_a_single_section_takes_the_effective_date_its_newest_history_entry_prints():
    one = text(WAC_131_48, "rule", {"section_start": "131-48-140", "section_end_before": "Legislative questions or comments"})
    assert one.splitlines()[0] == "131-48-140 Effect of high school equivalency certificate."
    assert states.effective_date(one, "rule", "washington") == "2013-10-13"
    src = {"id": "wa-wac-131-48-140", "jurisdiction": "washington", "doc_type": "rule", "citation": "WAC 131-48-140",
           "title": "WAC 131-48-140: Effect of high school equivalency certificate.",
           "slice": {"section_start": "131-48-140", "section_end_before": "Legislative questions or comments"}}
    states.check_identity(src, one, "html")


# ---- an RCW slice -------------------------------------------------------------------------------------------------------

SLICE = {"section_start": "28A.305.190", "section_end_before": "28A.305.215"}
STATUTE = {"id": "wa-rcw-28a-305-190", "jurisdiction": "washington", "doc_type": "statute", "citation": "RCW 28A.305.190",
           "title": "RCW 28A.305.190: Eligibility to take test to earn a high school equivalency certificate.", "slice": SLICE}


def test_an_rcw_slice_runs_from_the_heading_of_its_first_section_to_the_one_before_its_end_marker():
    t = text(RCW_28A_305, "statute", SLICE)
    lines = t.splitlines()
    assert lines[0] == "28A.305.190 Eligibility to take test to earn a high school equivalency certificate."
    assert lines[1].startswith("The state board of education shall adopt rules governing the eligibility of a child sixteen years")
    assert "28A.305.215" not in t
    states.check_identity(STATUTE, t, "html")


def test_a_slice_whose_end_marker_does_not_follow_its_start_is_refused_and_never_guessed():
    with pytest.raises(ValueError, match="does not follow"):
        text(RCW_28A_305, "statute", {**SLICE, "section_end_before": "28A.305.195"})
    with pytest.raises(ValueError, match="printed 0 times"):
        text(RCW_28A_305, "statute", {**SLICE, "section_start": "28A.305.191"})


def test_a_slice_is_not_the_cited_provision_when_it_opens_on_another_section():
    t = text(RCW_28A_305, "statute", {"section_start": "28A.305.130", "section_end_before": "28A.305.190"})
    with pytest.raises(ValueError, match="not RCW 28A.305.190"):
        states.check_identity(STATUTE, t, "html")


# ---- the SBCTC Policy Manual --------------------------------------------------------------------------------------------

POLICY_SLICE = {"section_start": "4.50 Basic Education for Adults",
                "section_end_before": "4.60 High School College Dual Registration and Transition Programs"}
POLICY = {"id": "wa-sbctc-policy-4-50", "jurisdiction": "washington", "doc_type": "policy", "citation": "SBCTC Policy Manual 4.50 to 4.50.30",
          "title": "SBCTC Policy Manual 4.50 to 4.50.30: 4.50 Basic Education for Adults; 4.50.10 Certificate of High School Equivalency (HSE); "
                   "4.50.20 High school completion; 4.50.30 College issued high school diploma", "slice": POLICY_SLICE}


def test_a_policy_slice_is_the_headings_and_text_from_its_first_policy_to_the_next_policy_after_it():
    t = text(POLICY_4, "policy", POLICY_SLICE, host="www.sbctc.edu")
    lines = t.splitlines()
    assert lines[0] == "4.50 Basic Education for Adults"
    assert "4.50.10 Certificate of High School Equivalency (HSE)" in lines and "4.50.30 College issued high school diploma" in lines
    assert not any(l.startswith("4.60") for l in lines)
    states.check_identity(POLICY, t, "html")
    assert states.effective_date(t, "policy", "washington") is None


# ---- a handbook page of the Basic Education for Adults office -----------------------------------------------------------

PAGE = {"id": "wa-beda-handbook-eligible-students", "jurisdiction": "washington", "doc_type": "procedure",
        "citation": "SBCTC BEdA Handbook, Eligible BEdA Students (web page)", "title": "Eligible BEdA Students"}


def test_a_handbook_page_is_its_heading_then_its_content_and_nothing_of_the_sites_furniture():
    t = text(ELIGIBLE, "procedure", host="www.sbctc.edu")
    lines = t.splitlines()
    assert lines[0] == "Eligible BEdA Students"
    assert lines[1] == "Requirements for Enrollment in Basic Education for Adults"
    assert "A. At least 16 years of age;" in lines
    assert "Justice Involved Individuals" in lines
    joined = "\n".join(lines)
    for furniture in ("BEdA Handbook Contents", "Skip to main content", "1500 Jefferson St. SE", "Accept Cookies"):
        assert furniture not in joined
    states.check_identity(PAGE, t, "html")


def test_a_page_with_no_content_region_is_refused():
    with pytest.raises(ValueError, match="no content region"):
        text(b"<html><body><main><h1>Eligible BEdA Students</h1></main></body></html>", "procedure", host="www.sbctc.edu")


def test_the_conversion_notes_name_the_regions_that_were_read():
    notes = ingest.conversion_notes(PAGE, "html", text(ELIGIBLE, "procedure", host="www.sbctc.edu"))
    assert "heading" in notes and "navigation" in notes
    assert "Policy Manual" in ingest.conversion_notes(POLICY, "html", text(POLICY_4, "policy", POLICY_SLICE, host="www.sbctc.edu"))
    assert "history note" in ingest.conversion_notes(CHAPTER, "html", text(WAC_131_48, "rule"))

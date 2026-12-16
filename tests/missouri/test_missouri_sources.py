"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes) for Missouri's own sources: a section page of the
Revisor of Missouri, a page of the Department's site (dese.mo.gov), and one rule cut from the Secretary of State's chapter PDF (5 CSR 20-500).
Fixtures in tests/fixtures/missouri/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "missouri"
STATUTE = (FIX / "rsmo-161-094.html").read_bytes()
MONITORING = (FIX / "dese-ael-site-review.html").read_bytes()
IET = (FIX / "dese-iet-general-information.html").read_bytes()
CHAPTER = (FIX / "5c20-500.pdf").read_bytes()
SLICE = {"section_start": "5 CSR 20-500.320 Missouri State Plan for Adult Education",
         "section_end_before": "5 CSR 20-500.330 Administration of High School Equivalence\nProgram"}


def text(raw, fmt, doc_type, host, slice_=None):
    return states.to_text(raw, fmt, doc_type, jurisdiction="missouri", slice_=slice_, host=host)


# ---- the Revisor's section page ---------------------------------------------------------------------------------------

def test_a_section_is_its_text_block_one_line_per_paragraph_and_the_history_footnote():
    lines = text(STATUTE, "html", "statute", "revisor.mo.gov").splitlines()
    assert lines[0].startswith("161.094. Examinations for high school equivalency certificate, what tests acceptable. — 1. The department")
    assert lines[1].startswith("2. At each place of examination established by the department")
    assert lines[-2:] == ["--------", "(L. 1977 H.B. 130 § 2, A.L. 2018 H.B. 1606)"]
    assert not any("Revisor" in l or "Search" in l for l in lines)


STATUTE_SRC = {"id": "mo-rsmo-161-094", "jurisdiction": "missouri", "doc_type": "statute", "format": "html",
               "citation": "RSMo 161.094", "title": "161.094. Examinations for high school equivalency certificate, what tests acceptable."}


def test_a_page_is_the_cited_section_when_its_text_opens_on_that_number():
    states.check_identity(STATUTE_SRC, text(STATUTE, "html", "statute", "revisor.mo.gov"), "html")
    with pytest.raises(ValueError, match="is not RSMo 161.093"):
        states.check_identity({**STATUTE_SRC, "citation": "RSMo 161.093"}, text(STATUTE, "html", "statute", "revisor.mo.gov"), "html")


def test_a_page_with_no_section_text_block_is_refused_not_read_whole():
    with pytest.raises(ValueError, match="no section text block"):
        text(b"<html><body><p>Search</p></body></html>", "html", "statute", "revisor.mo.gov")


# ---- a page of the Department's site ---------------------------------------------------------------------------------------

def test_a_department_page_is_its_title_and_blocks_without_the_menus_and_the_sidebar():
    lines = text(MONITORING, "html", "policy", "dese.mo.gov").splitlines()
    assert lines[0] == "Program Monitoring"
    assert "- On-site Fiscal Review Form" in lines
    assert "Task | 2026-2027 | 2027-2028 | 2028-2029 | 2029-2030 | 2030-2031" in lines
    assert "Desk Review | Cohorts 2, 3, 4, 5 | Cohorts 1, 3, 4, 5 | Cohorts 1, 2, 4, 5 | Cohorts 1, 2, 3, 5 | Cohorts 1, 2, 3, 4" in lines
    whole = "\n".join(lines)
    assert "Skip to main content" not in whole and "Governor" not in whole and "MAIN OFFICE" not in whole


def test_text_set_in_a_definition_list_item_of_a_department_page_is_kept():
    lines = text(IET, "html", "policy", "dese.mo.gov").splitlines()
    assert lines[0] == "IET General Information"
    assert any(l.startswith("Integrated Education and Training (IET) is defined as") for l in lines)
    assert any(l.startswith("- Adult Education and Literacy") for l in lines)


def test_a_page_with_no_content_region_is_refused():
    with pytest.raises(ValueError, match="no content region"):
        text(b"<html><body><div class='x'><h1>Page</h1></div></body></html>", "html", "policy", "dese.mo.gov")


def test_a_department_page_gets_no_effective_date_and_its_notes_name_the_regions_read():
    assert states.effective_date("Program Monitoring\n", "policy", "missouri") is None
    src = {"id": "x", "doc_type": "policy", "format": "html"}
    assert "sidebar" in states.hook("missouri", "notes")(src, "html", "")


# ---- one rule of the Code of State Regulations ---------------------------------------------------------------------------

RULE_SRC = {"id": "mo-5-csr-20-500-320", "jurisdiction": "missouri", "doc_type": "rule", "format": "pdf",
            "citation": "5 CSR 20-500.320", "title": "Missouri State Plan for Adult Education", "slice": SLICE}


def test_a_rule_is_cut_from_its_heading_to_the_line_before_the_next_rules_heading():
    t = text(CHAPTER, "pdf", "rule", "www.sos.mo.gov", SLICE)
    lines = t.splitlines()
    assert lines[0] == "5 CSR 20-500.320 Missouri State Plan for Adult Education"
    assert lines[2] == "PURPOSE: This rule incorporates the current state plan for adult"
    assert any(l.startswith("AUTHORITY: sections 161.092 and 167.031, RSMo Supp. 2009") for l in lines)
    assert lines[-1] == "1963."
    assert "5 CSR 20-500.330" not in t


def test_a_rule_is_the_cited_one_and_its_dates_are_read_from_the_note_and_the_footer():
    t = text(CHAPTER, "pdf", "rule", "www.sos.mo.gov", SLICE)
    assert states.check_identity(RULE_SRC, t, "pdf") is not False
    assert states.effective_date(t, "rule", "missouri") == "2011-08-16"
    assert states.source_version(t, "rule", "missouri", "pdf") == "11/30/26"
    note = states.hook("missouri", "extra_notes")(RULE_SRC, "pdf", t, "2011-08-16", "11/30/26")
    assert "date of the renumbering to 5 CSR 20-500.320" in note and "(11/30/26)" in note


def test_a_cut_that_is_not_the_cited_rule_is_refused():
    t = text(CHAPTER, "pdf", "rule", "www.sos.mo.gov", SLICE)
    with pytest.raises(ValueError, match="not the cited rule"):
        states.check_identity({**RULE_SRC, "citation": "5 CSR 20-500.300"}, t, "pdf")


def test_a_marker_the_chapter_does_not_print_is_refused_and_a_page_the_columns_rule_refuses_is_named():
    with pytest.raises(ValueError, match="Pages the columns rule refused"):
        text(CHAPTER, "pdf", "rule", "www.sos.mo.gov", {**SLICE, "section_start": "5 CSR 20-500.999 Nothing"})

"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for North Carolina: the Title II (AEFLA) items of the state's WIOA plan on the DOL
State Plan Portal, the State Board of Community Colleges Code (one PDF of the whole Code, cut by section range for the adult education subchapters), and the System Office's guides
(PDF and Word). Fixtures in tests/fixtures/north-carolina/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "north-carolina"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
CODE = (FIX / "sbccc-entire-code.pdf").read_bytes()
MEMO = (FIX / "guidance-release-memo.pdf").read_bytes()
MPHSE = (FIX / "mphse-operating-guidelines.docx").read_bytes()
ASE = (FIX / "ase-page-with-accordions.html").read_bytes()
PLAN = "North Carolina PYs 2024-2027"
J = "north-carolina"
BASIC = {"section_start": "SUBCHAPTER 200. BASIC SKILLS", "section_end_before": "SUBCHAPTER 300. CONTINUING EDUCATION"}
FEES = {"section_start": "SUBCHAPTER 500. ADULT HIGH SCHOOL EQUIVALENCY", "section_end_before": "SUBCHAPTER 600. SELF-SUPPORTING COURSE SECTIONS"}


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("North Carolina PYs 2024-2027 - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "c. Corrections Education and other Education of Institutionalized Individuals"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "nc-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "North Carolina WIOA Unified State Plan PYs 2024-2027, Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "North Carolina PYs 2020-2023"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Code, cut by section range --------------------------------------------------------------------------------------------------

def cut(slice_):
    return states.to_text(CODE, "pdf", "rule", jurisdiction=J, slice_=slice_, host="wordpress.nccommunitycolleges.edu")


def test_the_basic_skills_subchapter_is_cut_from_its_heading_to_the_next_subchapters_and_not_from_the_table_of_contents():
    text = cut(BASIC)
    assert text.startswith("SUBCHAPTER 200. BASIC SKILLS")
    assert "1D SBCCC 200.99 Drivers' Eligibility Certificate" in text and "1D SBCCC 200.98 Basic Skills Plus" in text
    assert "SUBCHAPTER 300. CONTINUING EDUCATION" not in text and "1D SBCCC 300.1 Definitions" not in text
    assert "......" not in text


def test_the_adult_high_school_equivalency_test_fee_subchapter_is_cut_the_same_way():
    text = cut(FEES)
    assert text.startswith("SUBCHAPTER 500. ADULT HIGH SCHOOL EQUIVALENCY")
    assert "Adult High School Equivalency Testing Fee" in text and "SUBCHAPTER 600" not in text


def test_a_section_range_the_code_does_not_print_is_refused_rather_than_read_as_the_whole_code():
    with pytest.raises(ValueError, match="not found"):
        cut({"section_start": "SUBCHAPTER 999. NOTHING", "section_end_before": "SUBCHAPTER 300. CONTINUING EDUCATION"})
    with pytest.raises(ValueError, match="not found"):
        cut({"section_start": BASIC["section_start"], "section_end_before": "SUBCHAPTER 999. NOTHING"})


RULE_SRC = {"id": "nc-sbccc-1d-200", "jurisdiction": J, "doc_type": "rule", "format": "pdf", "citation": "1D SBCCC 200", "title": "State Board of Community Colleges Code, 1D SBCCC subchapter 200, Basic Skills",
            "identity_text": "1D SBCCC 200.99 Drivers' Eligibility Certificate", "slice": BASIC}


def test_a_slice_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(RULE_SRC, cut(BASIC), "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(RULE_SRC, cut(FEES), "pdf")


def test_the_code_prints_no_edition_and_no_single_effective_date_and_the_notes_say_how_it_was_cut():
    text = cut(BASIC)
    assert states.source_version(text, "rule", J, "pdf") == ""
    assert states.effective_date(text, "rule", J) is None
    note = states.hook(J, "notes")(RULE_SRC, "pdf", text)
    assert "section range" in note and "SUBCHAPTER 200. BASIC SKILLS" in note and "pdftotext -layout" in note


# ---- the System Office's guides --------------------------------------------------------------------------------------------------------

def test_a_one_page_memo_pdf_and_a_word_file_are_read_whole_by_the_shared_readers():
    memo = states.to_text(MEMO, "pdf", "policy", jurisdiction=J, host="wordpress.nccommunitycolleges.edu")
    assert memo.lstrip().startswith("MEMORANDUM") and "College and Career Readiness Providers" in memo
    guide = states.to_text(MPHSE, "docx", "procedure", jurisdiction=J, host="wordpress.nccommunitycolleges.edu")
    assert guide.startswith("Multiple Pathways to High School Equivalency (MPHSE) Diploma Program Operating Guidelines")


def test_a_page_of_the_systems_site_is_not_read_because_its_accordions_are_only_in_an_embedded_block_of_the_bytes():
    assert b"accordion_0_heading" in ASE and b"AHS Required Credits" in ASE
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(ASE, "html", "policy", jurisdiction=J, host="www.nccommunitycolleges.edu")


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
Q4 = (FIX / "portal-title-ii-section-427-q4.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/492251": CERTS, "https://wioaplans.dol.gov/node/492821": REP, "https://wioaplans.dol.gov/node/579281": Q4}
FORMS_SRC = {"id": "nc-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/492251",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492821", "https://wioaplans.dol.gov/node/579281"],
             "citation": "North Carolina WIOA Unified State Plan PYs 2024-2027, Title II forms",
             "title": "Title II program certifications, authorizing representative and Section 427 statement"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook(J, "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- nc-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("579281")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

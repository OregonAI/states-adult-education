"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for Nevada: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of the Department of Education's site (doe.nv.gov, whose page body is the `main-content` block of the page), and the Legislature's chapter pages of the Nevada Revised
Statutes and the Nevada Administrative Code cut to a section range. Fixtures in tests/fixtures/nevada/ are real bytes fetched on 2026-12-15 through the corpus Fetcher.
This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "nevada"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
FAQ_PAGE = (FIX / "doe-hse-faq-page.html").read_bytes()
NAC_390 = (FIX / "leg-nac-390.html").read_bytes()
NAC_388H = (FIX / "leg-nac-388h.html").read_bytes()
PLAN = "Nevada PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="nevada", host="wioaplans.dol.gov")


def page(raw, doc_type="policy", slice_=None):
    host = "www.leg.state.nv.us" if doc_type in ("statute", "rule") else "doe.nv.gov"
    return states.to_text(raw, "html", doc_type, jurisdiction="nevada", host=host, slice_=slice_)


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Nevada PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2].startswith("c. Corrections Education and other Education of Institutionalized Individuals")
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "nv-title-ii-plan-c", "jurisdiction": "nevada", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Nevada WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Nevada PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "nevada", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "nevada") is None


# ---- a page of the Department of Education's site ------------------------------------------------------------------------------------

def test_a_department_page_is_its_main_content_block_without_the_menus_the_sidebar_or_the_footer():
    text = page(FAQ_PAGE)
    lines = text.splitlines()
    assert lines[0] == "High School Equivalency Testing FAQ"
    assert "What are the minimum age requirements?" in lines
    assert "Select Language" not in text and "Privacy Policy" not in text and "Carson City Office" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_with_no_main_content_block_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no main-content"):
        page(b"<html><body><main><p>menu</p></main></body></html>")


PAGE_SRC = {"id": "nv-doe-hse-faq", "jurisdiction": "nevada", "doc_type": "policy", "format": "html",
            "citation": "Nevada Department of Education, web page: High School Equivalency Testing FAQ", "title": "High School Equivalency Testing FAQ",
            "identity_text": "High School Equivalency Testing FAQ"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(FAQ_PAGE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "Adult High School Diploma Program"}, page(FAQ_PAGE), "html")


def test_a_page_prints_no_effective_date_or_version():
    text = page(FAQ_PAGE)
    assert states.effective_date(text, "policy", "nevada") is None
    assert states.source_version(text, "policy", "nevada", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("nevada", "notes")(PAGE_SRC, "html", "")
    assert "main-content" in note and "menu" in note


# ---- the Legislature's chapter pages ------------------------------------------------------------------------------------------------

HSE_SLICE = {"section_start": "HIGH SCHOOL EQUIVALENCY ASSESSMENTS", "section_end_before": "ADMINISTRATION OF END-OF-COURSE FINALS"}
HSE_SRC = {"id": "nv-nac-390-hse", "jurisdiction": "nevada", "doc_type": "rule", "format": "html", "citation": "NAC 390.105 - 390.155",
           "title": "NAC 390.105 to 390.155, High School Equivalency Assessments", "identity_text": "HIGH SCHOOL EQUIVALENCY ASSESSMENTS", "slice": HSE_SLICE}
ONE_SLICE = {"section_start": "NAC 390.018 ", "section_end_before": "NAC 390.021 "}
ONE_SRC = {"id": "nv-nac-390-018", "jurisdiction": "nevada", "doc_type": "rule", "format": "html", "citation": "NAC 390.018",
           "title": "NAC 390.018 Adult standard diploma defined", "identity_text": "Adult standard diploma", "slice": ONE_SLICE}


def test_a_division_slice_keeps_the_revision_stamp_and_chapter_heading_then_runs_from_its_first_line_to_the_line_before_the_next_division():
    lines = page(NAC_390, "rule", HSE_SLICE).splitlines()
    assert lines[0] == "[Rev. 8/26/2026 9:34:57 AM]"
    assert lines[1] == "CHAPTER 390 - TESTING OF PUPILS AND GRADUATION"
    assert lines[2] == "HIGH SCHOOL EQUIVALENCY ASSESSMENTS"
    assert lines[3].startswith("NAC 390.105 Purpose.")
    assert lines[-1].startswith("[Bd. of Education") and not any(l.startswith("ADMINISTRATION OF") for l in lines)
    assert any(l.startswith("NAC 390.155 Certificate of educational equivalence") for l in lines)


def test_a_one_section_slice_is_that_section_alone_and_the_contents_rows_are_not_mistaken_for_it():
    lines = page(NAC_390, "rule", ONE_SLICE).splitlines()
    assert len([l for l in lines if l.startswith("NAC ")]) == 1
    assert len([l for l in lines if l.startswith("NAC 390.018 ")]) == 1


def test_a_slice_whose_start_or_end_is_not_printed_is_an_error_not_a_guess():
    with pytest.raises(ValueError, match="begins no line"):
        page(NAC_390, "rule", {**HSE_SLICE, "section_start": "NAC 390.999 "})
    with pytest.raises(ValueError, match="begins no line"):
        page(NAC_390, "rule", {**HSE_SLICE, "section_end_before": "NAC 391.001 "})


def test_a_whole_chapter_page_is_every_line_after_the_contents():
    lines = page(NAC_388H, "rule").splitlines()
    assert "CHAPTER 388H - PROGRAMS OF EDUCATION FOR INCARCERATED PERSONS" in lines[:3]
    assert any(l.startswith("NAC 388H.060 ") for l in lines)


def test_a_section_range_is_the_cited_one_only_when_its_first_and_last_headings_are_the_citations():
    states.check_identity(HSE_SRC, page(NAC_390, "rule", HSE_SLICE), "html")
    states.check_identity(ONE_SRC, page(NAC_390, "rule", ONE_SLICE), "html")
    with pytest.raises(ValueError, match="not NAC 390.021"):
        states.check_identity({**ONE_SRC, "citation": "NAC 390.021"}, page(NAC_390, "rule", ONE_SLICE), "html")
    with pytest.raises(ValueError, match="not NAC 390.105 - 390.145"):
        states.check_identity({**HSE_SRC, "citation": "NAC 390.105 - 390.145"}, page(NAC_390, "rule", HSE_SLICE), "html")


def test_the_revision_stamp_is_the_version_and_no_effective_date_is_read_from_a_history_line():
    text = page(NAC_390, "rule", HSE_SLICE)
    assert states.source_version(text, "rule", "nevada", "html") == "Rev. 8/26/2026 9:34:57 AM"
    assert states.effective_date(text, "rule", "nevada") is None


def test_the_notes_say_the_page_is_cut_to_a_section_range_and_read_as_windows_1252():
    note = states.hook("nevada", "notes")({"doc_type": "rule"}, "html", "")
    assert "section range" in note and "Windows-1252" in note


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616671": CERTS, "https://wioaplans.dol.gov/node/617241": REP,
         "https://wioaplans.dol.gov/node/617811": POINTER}
FORMS_SRC = {"id": "nv-title-ii-plan-forms", "jurisdiction": "nevada", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616671",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617241", "https://wioaplans.dol.gov/node/617811"],
             "citation": "Nevada WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("nevada", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- nv-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617811")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

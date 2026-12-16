"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Pennsylvania: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of the Department of Education on pa.gov (the Division of Adult Education's policy pages), and PDFs (a policy manual section, an Act of the General Assembly) read by
the shared reader. Fixtures in tests/fixtures/pennsylvania/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "pennsylvania"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HSE = (FIX / "pde-hse-cssd-page.html").read_bytes()
C100 = (FIX / "pde-policy-c100-page.html").read_bytes()
H400 = (FIX / "policy-h400.pdf").read_bytes()
ACT = (FIX / "act-143-of-1986.pdf").read_bytes()
PLAN = "Pennsylvania PYs 2026-2027 (Mod)"
J = "pennsylvania"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction=J, host="www.pa.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Pennsylvania PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2].startswith("c. Corrections Education and other Education of Institutionalized Individuals")
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "pa-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Pennsylvania WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": portal(CORRECTIONS).splitlines()[2]}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Pennsylvania PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- a page of the Department's site on pa.gov ------------------------------------------------------------------------------------------

def test_a_page_is_the_pages_heading_and_the_content_section_without_the_sites_menu_search_script_or_footer():
    lines = page(C100).splitlines()
    assert lines[0] == "Adult Education and Family Literacy Performance Standards"
    assert "Policy Statement" in lines and "Program Performance Standards" in lines
    text = "\n".join(lines)
    assert "Newsroom" not in text and "Return to top" not in text and "coveo" not in text.lower() and "Follow on Facebook" not in text
    assert text.endswith("") and not page(C100).endswith("\n\n")


def test_a_table_on_a_page_is_one_line_per_row_with_its_cells_separated_by_a_vertical_bar():
    text = page(HSE)
    assert any(l.startswith("Requirements | Passing score of 8 on each subtest") for l in text.splitlines())
    assert "Passing score of 145 on each subtest" in text


def test_a_page_with_no_content_section_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no content"):
        page(b"<html><body><main><p>menu</p></main></body></html>")


PAGE_SRC = {"id": "pa-pde-policy-c100", "jurisdiction": J, "doc_type": "policy", "format": "html", "citation": "Pennsylvania Department of Education, policy C.100",
            "title": "C.100 Adult Education and Family Literacy Performance Standards", "identity_text": "Adult Education and Family Literacy Performance Standards"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(C100), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "Verifying and Reporting Data"}, page(C100), "html")


def test_a_page_prints_no_effective_date_or_version_of_its_own():
    text = page(C100)
    assert states.effective_date(text, "policy", J) is None
    assert states.source_version(text, "policy", J, "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook(J, "notes")(PAGE_SRC, "html", "")
    assert "content section" in note and "menu" in note


# ---- PDFs: a policy manual section and an Act of the General Assembly -------------------------------------------------------------------

def test_a_policy_section_pdf_and_an_act_are_read_whole_by_the_shared_pdf_reader_and_checked_by_their_titles():
    section = states.to_text(H400, "pdf", "policy", jurisdiction=J, host="www.pa.gov")
    assert " ".join(section.split()).startswith("Pennsylvania Recognized High School Equivalency Tests") and "Reviewed July 2025" in section
    act = states.to_text(ACT, "pdf", "statute", jurisdiction=J, host="www.palegis.us")
    assert act.lstrip().startswith("PENNSYLVANIA ADULT AND FAMILY LITERACY EDUCATION ACT") and "Section 4.1. Duty of Department of Education." in act
    states.check_identity({"id": "x", "jurisdiction": J, "doc_type": "statute", "format": "pdf", "identity_text": "PENNSYLVANIA ADULT AND FAMILY LITERACY EDUCATION ACT", "citation": "Act 143 of 1986", "title": "Act 143"}, act, "pdf")
    assert states.effective_date(act, "statute", J) is None


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616731": CERTS, "https://wioaplans.dol.gov/node/617301": REP, "https://wioaplans.dol.gov/node/617871": POINTER}
FORMS_SRC = {"id": "pa-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616731",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617301", "https://wioaplans.dol.gov/node/617871"],
             "citation": "Pennsylvania WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook(J, "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- pa-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617871")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    states.check_identity(FORMS_SRC, portal(raw), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")


# ---- effective dates ---------------------------------------------------------------------------------------------------------------

def test_a_policy_section_prints_its_effective_date_and_the_hook_reads_only_that_line():
    section = states.to_text(H400, "pdf", "policy", jurisdiction=J, host="www.pa.gov")
    assert states.effective_date(section, "policy", J) == "2023-06-09"


def test_effective_immediately_is_no_date_and_an_issued_date_is_not_an_effective_date():
    assert states.effective_date("Policy H.100\nIssued: October 12, 2016\nEffective:    Immediately\n", "policy", J) is None
    assert states.effective_date("Replaces the section issued October 12, 2016\nEffective July 1, 2026, TABE will end.\n", "policy", J) is None
    assert states.effective_date("Effective:   July 1, 2026\n", "policy", J) == "2026-07-01"

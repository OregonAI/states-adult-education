"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Montana: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal, a page of the Office of Public Instruction (opi.mt.gov) and the section pages of the Montana Code Annotated (mca.legmt.gov). Fixtures in tests/fixtures/montana/ are real bytes
fetched on 2026-12-16 through the corpus Fetcher. The portal fixtures are the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "montana"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
OPI = (FIX / "opi-hse-ace-page.html").read_bytes()
SECTION = (FIX / "mca-20-7-704.html").read_bytes()
LONG_SECTION = (FIX / "mca-20-7-714.html").read_bytes()
PLAN = "Montana PYs 2024-2027"
J = "montana"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def opi(raw=OPI):
    return states.to_text(raw, "html", "policy", jurisdiction=J, host="opi.mt.gov")


def mca(raw=SECTION):
    return states.to_text(raw, "html", "statute", jurisdiction=J, host="mca.legmt.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Montana PYs 2024-2027 - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "c. Corrections Education and other Education of Institutionalized Individuals"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "mt-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Montana WIOA Combined State Plan PYs 2024-2027, Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Montana PYs 2020-2023"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Office of Public Instruction's page -------------------------------------------------------------------------------------------

def test_the_opi_page_is_its_content_area_without_the_breadcrumb_the_link_cards_and_the_site_footer():
    text = opi()
    lines = text.splitlines()
    assert lines[0] == "High School Equivalency (GED and HiSET) and Adult Community Education (ACE)"
    assert "- Billings Career Center" in lines and "Administrative Rules of Montana - HSE Testing" in lines
    assert "Third Party High School Equivalency (HiSET and GED) Education Verifications" in lines      # a block the page folds in an accordion
    assert "Skip to main content" not in text and "Main Menu" not in text
    assert "Montana Career Pathways - Secondary Programs of Study" not in text and "Teacher Licensure" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_with_no_content_area_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no content"):
        opi(b"<html><body><nav>menu</nav><p>x</p></body></html>")


PAGE_SRC = {"id": "mt-opi-hse-ace-page", "jurisdiction": J, "doc_type": "policy", "format": "html", "citation": "Montana Office of Public Instruction, web page",
            "title": "High School Equivalency (GED and HiSET) and Adult Community Education (ACE)",
            "identity_text": "High School Equivalency (GED and HiSET) and Adult Community Education (ACE)"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, opi(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "Perkins V"}, opi(), "html")


def test_a_page_prints_no_effective_date_or_version():
    assert states.effective_date(opi(), "policy", J) is None
    assert states.source_version(opi(), "policy", J, "html") == ""


# ---- a section of the Montana Code Annotated ----------------------------------------------------------------------------------------------

def test_a_section_is_its_catchline_text_and_history_without_the_navigation_and_the_disclaimer():
    lines = mca().splitlines()
    assert lines[0].startswith("20-7-704. Adult education tuition and fees. The trustees of a district")
    assert lines[1].startswith("History: En. 75-7516 by Sec. 387, Ch. 5, L. 1971")
    assert len(lines) == 2
    assert "Toggle navigation" not in "\n".join(lines) and "Disclaimer" not in "\n".join(lines)


def test_a_section_with_subsections_keeps_one_line_per_paragraph():
    lines = mca(LONG_SECTION).splitlines()
    assert lines[0].startswith("20-7-714. County adult literacy programs")
    assert any(l.startswith("(2)") for l in lines) and lines[-1].startswith("History:")


def test_a_page_that_is_not_a_section_is_refused():
    with pytest.raises(ValueError, match="section-content"):
        mca(b"<html><body><p>20-7-704</p></body></html>")


SECTION_SRC = {"id": "mt-mca-20-7-704", "jurisdiction": J, "doc_type": "statute", "format": "html", "citation": "Montana Code Annotated 20-7-704",
               "title": "MCA 20-7-704, Adult education tuition and fees", "identity_text": "20-7-704. Adult education tuition and fees"}


def test_a_section_is_the_cited_one_only_when_it_prints_its_number_and_catchline():
    states.check_identity(SECTION_SRC, mca(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SECTION_SRC, "identity_text": "20-7-705. Adult education fund"}, mca(), "html")


def test_a_section_prints_no_effective_date_because_its_history_lists_acts():
    assert states.effective_date(mca(), "statute", J) is None


def test_the_notes_say_what_part_of_each_page_was_read():
    note = states.hook(J, "notes")
    assert "content area" in note(PAGE_SRC, "html", "") and "link cards" in note(PAGE_SRC, "html", "")
    assert "History" in note(SECTION_SRC, "html", "") and "disclaimer" in note(SECTION_SRC, "html", "")


# ---- a PDF the module has no hook for is read whole by the shared reader ---------------------------------------------------------------------

def test_a_handbook_pdf_is_read_whole_and_cited_by_the_title_it_prints():
    snap = Path(__file__).resolve().parent.parent.parent / "_meta" / "snapshots" / "mt-opi-hiset-ged-comparison.pdf"
    text = states.to_text(snap.read_bytes(), "pdf", "procedure", jurisdiction=J, host="opifiles.mt.gov")
    assert "HiSET/GED Comparison" in text and "Online Proctored" in text
    states.check_identity({"id": "mt-opi-hiset-ged-comparison", "jurisdiction": J, "doc_type": "procedure", "format": "pdf",
                           "title": "HiSET/GED Comparison", "identity_text": "HiSET/GED Comparison"}, text, "pdf")


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
Q4 = (FIX / "portal-title-ii-section-427-q4.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/492216": CERTS, "https://wioaplans.dol.gov/node/492786": REP, "https://wioaplans.dol.gov/node/579246": Q4}
FORMS_SRC = {"id": "mt-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/492216",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492786", "https://wioaplans.dol.gov/node/579246"],
             "citation": "Montana WIOA Combined State Plan PYs 2024-2027, Title II forms",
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
    assert re.findall(rb"(?m)^<!-- mt-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("579246")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_authorizing_representatives_name_is_kept_as_published_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    assert any(l.startswith("First Name | ") for l in text.splitlines()) and any(l.startswith("Last Name | ") for l in text.splitlines())
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

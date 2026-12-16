"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Iowa: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of Iowa Workforce Development (workforce.iowa.gov) and the Department of Education (educate.iowa.gov), which share one Drupal theme, and the
Legislature's PDFs of a chapter of the Iowa Administrative Code and of the Iowa Code. Fixtures in tests/fixtures/iowa/ are real bytes fetched on 2026-12-15 through the corpus Fetcher.
This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "iowa"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
IWD_PAGE = (FIX / "iwd-hsed-program-page.html").read_bytes()
DOE_PAGE = (FIX / "doe-hsed-page.html").read_bytes()
RULE = (FIX / "iac-871-76.pdf").read_bytes()
CODE = (FIX / "ico-259a.pdf").read_bytes()
SECTION = (FIX / "ico-84a-19.pdf").read_bytes()
PLAN = "Iowa PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="iowa", host="wioaplans.dol.gov")


def page(raw, host, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="iowa", host=host)


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Iowa PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "ia-title-ii-plan-c", "jurisdiction": "iowa", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Iowa WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Iowa PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "iowa", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "iowa") is None


# ---- a page of the Drupal sites ------------------------------------------------------------------------------------------------------

def test_a_workforce_page_is_the_pages_article_without_the_sites_menus_or_the_sidebar_navigation():
    text = page(IWD_PAGE, "workforce.iowa.gov")
    lines = text.splitlines()
    assert lines[0] == "High School Equivalency Diploma (HSED) Program"
    assert "- Be a minimum of 17 years of age (unless granted exception)" in lines
    assert "Skip to main content" not in text and "Secondary Navigation Menu" not in text and "Find a Job" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_an_education_department_page_is_read_the_same_way_and_leaves_out_the_sidebar_contact_block():
    text = page(DOE_PAGE, "educate.iowa.gov")
    assert text.splitlines()[0] == "High School Equivalency Diploma"
    assert "Iowa Code 259A gives the State Board of Education authority to approve additional pathways" in text
    assert "Secondary Navigation Menu" not in text and "Claim Your Future" not in text


def test_a_page_with_no_article_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no article"):
        page(b"<html><body><main><p>menu</p></main></body></html>", "workforce.iowa.gov")


PAGE_SRC = {"id": "ia-iwd-hsed-program", "jurisdiction": "iowa", "doc_type": "policy", "format": "html",
            "citation": "Iowa Workforce Development, web page: High School Equivalency Diploma (HSED) Program", "title": "High School Equivalency Diploma (HSED) Program",
            "identity_text": "High School Equivalency Diploma (HSED) Program"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(IWD_PAGE, "workforce.iowa.gov"), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "Adult Education and Family Literacy Grants"}, page(IWD_PAGE, "workforce.iowa.gov"), "html")


def test_a_page_prints_dates_that_are_not_its_effective_date_or_version():
    text = page(IWD_PAGE, "workforce.iowa.gov")
    assert "Thursday, August 6, 2026" in text
    assert states.effective_date(text, "policy", "iowa") is None
    assert states.source_version(text, "policy", "iowa", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("iowa", "notes")(PAGE_SRC, "html", "")
    assert "article" in note and "sidebar" in note


# ---- the Legislature's PDFs: a chapter of the Iowa Administrative Code and of the Iowa Code ------------------------------------------

def read(raw, doc_type):
    return states.to_text(raw, "pdf", doc_type, jurisdiction="iowa", host="www.legis.iowa.gov")


RULE_SRC = {"id": "ia-iac-871-76", "jurisdiction": "iowa", "doc_type": "rule", "format": "pdf", "citation": "Iowa Administrative Code 871-76",
            "title": "Iowa Administrative Code chapter 871-76, Adult Education and Literacy Programs", "identity_text": "CHAPTER 76 ADULT EDUCATION AND LITERACY PROGRAMS"}


def test_a_chapter_pdf_is_the_cited_chapter_when_it_prints_its_number_and_heading():
    states.check_identity(RULE_SRC, read(RULE, "rule"), "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**RULE_SRC, "identity_text": "CHAPTER 32 ADULT EDUCATION AND LITERACY PROGRAMS"}, read(RULE, "rule"), "pdf")


def test_an_administrative_code_chapter_names_the_supplement_it_is_as_its_version_and_prints_no_single_effective_date():
    text = read(RULE, "rule")
    assert states.source_version(text, "rule", "iowa", "pdf") == "IAC 5/14/25"
    assert states.effective_date(text, "rule", "iowa") is None


def test_an_iowa_code_pdf_names_the_edition_in_its_page_footer_as_its_version():
    assert states.source_version(read(CODE, "statute"), "statute", "iowa", "pdf") == "Iowa Code 2026"
    assert states.source_version(read(SECTION, "statute"), "statute", "iowa", "pdf") == "Iowa Code 2026"
    assert states.effective_date(read(CODE, "statute"), "statute", "iowa") is None


def test_the_notes_say_what_the_legislatures_pdf_prints_at_the_foot_of_each_page():
    note = states.hook("iowa", "extra_notes")({"doc_type": "statute"}, "pdf", read(CODE, "statute"), None, "Iowa Code 2026")
    assert "Iowa Code 2026" in note and "foot" in note


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616606": CERTS, "https://wioaplans.dol.gov/node/617176": REP,
         "https://wioaplans.dol.gov/node/617746": POINTER}
FORMS_SRC = {"id": "ia-title-ii-plan-forms", "jurisdiction": "iowa", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616606",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617176", "https://wioaplans.dol.gov/node/617746"],
             "citation": "Iowa WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("iowa", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ia-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617746")}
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

"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for Hawaii: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of the Department of Education's site (hawaiipublicschools.org, a WordPress site whose page body is its `<main>` element), and the Board of Education's rules as PDFs
(read whole by the shared reader). Fixtures in tests/fixtures/hawaii/ are real bytes fetched on 2026-12-15 through the corpus Fetcher.
This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "hawaii"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
PAGE = (FIX / "doe-adult-education-page.html").read_bytes()
RULE = (FIX / "har-8-33.pdf").read_bytes()
PLAN = "Hawaii PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="hawaii", host="wioaplans.dol.gov")


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="hawaii", host="hawaiipublicschools.org")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Hawaii PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2].startswith("c. Corrections Education and other Education of Institutionalized Individuals")
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "hi-title-ii-plan-c", "jurisdiction": "hawaii", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Hawaii WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Hawaii PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "hawaii", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "hawaii") is None


# ---- a page of the Department of Education's site ------------------------------------------------------------------------------------

def test_a_department_page_is_its_main_element_without_the_menus_or_the_footer():
    text = page(PAGE)
    lines = text.splitlines()
    assert lines[0] == "Adult Education"
    assert any(l.startswith("[§302A-432] Adult and community education authorized.") for l in lines)
    assert "Skip to content" not in text and "Notice of Non-Discrimination" not in text and "Mega Menu" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_with_no_main_element_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no main element"):
        page(b"<html><body><div><p>menu</p></div></body></html>")


PAGE_SRC = {"id": "hi-doe-adult-education", "jurisdiction": "hawaii", "doc_type": "policy", "format": "html",
            "citation": "Hawaii State Department of Education, web page: Adult Education", "title": "Adult Education",
            "identity_text": "The Adult Education Program provides a wide range of courses"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(PAGE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "Federal Grants for Adult Education"}, page(PAGE), "html")


def test_a_page_prints_no_effective_date_or_version():
    text = page(PAGE)
    assert states.effective_date(text, "policy", "hawaii") is None
    assert states.source_version(text, "policy", "hawaii", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("hawaii", "notes")(PAGE_SRC, "html", "")
    assert "main element" in note and "menu" in note


# ---- a rule of the Board of Education (PDF, read whole) and a repost of a federal file --------------------------------------------------

RULE_SRC = {"id": "hi-har-8-33", "jurisdiction": "hawaii", "doc_type": "rule", "format": "pdf", "citation": "HAR chapter 8-33",
            "title": "Hawaii Administrative Rules chapter 8-33, Adult Education Fees", "identity_text": "ADULT EDUCATION FEES"}


def test_a_rule_pdf_is_the_cited_chapter_when_it_prints_its_heading():
    text = states.to_text(RULE, "pdf", "rule", jurisdiction="hawaii", host="boe.hawaii.gov")
    states.check_identity(RULE_SRC, text, "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**RULE_SRC, "identity_text": "COMPULSORY ATTENDANCE EXCEPTIONS"}, text, "pdf")


def test_a_repost_of_a_federal_file_is_labelled_a_repost_with_the_states_address_as_the_source():
    note = states.hook("hawaii", "extra_notes")({"doc_type": "policy", "tags": ["repost"], "url": "https://hawaiipublicschools.org/x.pdf"}, "pdf", "", None, "")
    assert "repost" in note and "https://hawaiipublicschools.org/x.pdf" in note
    assert states.hook("hawaii", "extra_notes")({"doc_type": "policy", "tags": ["hse"], "url": "u"}, "pdf", "", None, "") == ""


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616586": CERTS, "https://wioaplans.dol.gov/node/617156": REP,
         "https://wioaplans.dol.gov/node/617726": POINTER}
FORMS_SRC = {"id": "hi-title-ii-plan-forms", "jurisdiction": "hawaii", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616586",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617156", "https://wioaplans.dol.gov/node/617726"],
             "citation": "Hawaii WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("hawaii", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- hi-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617726")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

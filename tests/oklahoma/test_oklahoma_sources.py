"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for Oklahoma: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of the Department of Education's site (www.cde.ca.gov, a WordPress site whose page body is its `<main>` element), and the Board of Education's rules as PDFs
(read whole by the shared reader). Fixtures in tests/fixtures/oklahoma/ are real bytes fetched on 2026-12-15 through the corpus Fetcher.
This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "oklahoma"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
PAGE = (FIX / "oklahoma-about-page.html").read_bytes()
RULES = (FIX / "oac-780-pages-2-and-66-69.pdf").read_bytes()
PLAN = "Oklahoma PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="oklahoma", host="wioaplans.dol.gov")


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="oklahoma", host="oklahoma.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Oklahoma PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2].startswith("c. Corrections Education and other Education of Institutionalized Individuals")
    assert len(lines) > 3


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "ok-title-ii-plan-c", "jurisdiction": "oklahoma", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Oklahoma WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Oklahoma PYs 2018-2021"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "oklahoma", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "oklahoma") is None


# ---- a page of the Department's site -----------------------------------------------------------------------------------------------

def test_a_department_page_is_its_main_element_without_the_menus_or_the_footer():
    text = page(PAGE)
    lines = text.splitlines()
    assert lines[0] == "About Us"
    assert "acts as the pass-through agency for the Adult Education Family Literacy Act" in text
    assert "Skip to main content" not in text and "Weekly Memo" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_with_no_main_element_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no main element"):
        page(b"<html><body><div><p>menu</p></div></body></html>")


PAGE_SRC = {"id": "ok-about", "jurisdiction": "oklahoma", "doc_type": "policy", "format": "html",
            "citation": "Oklahoma Department of Career and Technology Education, web page: About Us", "title": "About Us",
            "identity_text": "acts as the pass-through agency"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(PAGE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "English Learner Roadmap"}, page(PAGE), "html")


def test_a_page_prints_no_effective_date_or_version():
    text = page(PAGE)
    assert states.effective_date(text, "policy", "oklahoma") is None
    assert states.source_version(text, "policy", "oklahoma", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("oklahoma", "notes")(PAGE_SRC, "html", "")
    assert "main element" in note and "section menu" in note and "kept as printed" in note


# ---- chapter 35 of the Department's rules, cut from the whole title ---------------------------------------------------------------

SLICE = {"section_start": "CHAPTER 35. ADULT EDUCATION AND FAMILY LITERACY", "section_end_before": "END OF FILE"}
RULE_SRC = {"id": "ok-oac-780-35", "jurisdiction": "oklahoma", "doc_type": "rule", "format": "pdf", "slice": SLICE,
            "citation": "OAC 780:35", "title": "Chapter 35. Adult Education and Family Literacy",
            "identity_text": "CHAPTER 35. ADULT EDUCATION AND FAMILY LITERACY"}


def rule():
    return states.to_text(RULES, "pdf", "rule", jurisdiction="oklahoma", slice_=SLICE, host="oklahoma.gov")


def test_the_chapter_begins_at_its_own_heading_not_at_the_contents_row_that_names_it():
    lines = rule().splitlines()
    assert lines[0].strip() == "CHAPTER 35. ADULT EDUCATION AND FAMILY LITERACY"
    assert "780:35-1-1. General Provisions" in rule()
    assert "TABLE OF CONTENTS" not in rule() and "CHAPTER 30" not in rule().replace("780:30", "")


def test_the_chapter_runs_to_the_last_page_of_the_file():
    assert "[Source: Transferred from 210:10-9-2 by SB 1661 (2014)" in rule()


def test_a_marker_that_is_not_printed_refuses_the_cut_rather_than_guessing():
    with pytest.raises(ValueError, match="is not printed"):
        states.to_text(RULES, "pdf", "rule", jurisdiction="oklahoma", slice_={**SLICE, "section_start": "CHAPTER 99. NOTHING"}, host="oklahoma.gov")


def test_the_rule_is_the_cited_chapter_only_when_it_prints_its_heading():
    states.check_identity(RULE_SRC, rule(), "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**RULE_SRC, "identity_text": "CHAPTER 20. PROGRAMS AND SERVICES"}, rule(), "pdf")


def test_a_word_file_note_says_the_toolkit_runs_a_tables_alt_text_together():
    note = states.hook("oklahoma", "extra_notes")({"doc_type": "policy", "id": "ok-x", "tags": []}, "docx", "", None, "")
    assert "corpus-toolkit #266" in note
    assert states.hook("oklahoma", "extra_notes")({"doc_type": "policy", "id": "ok-x", "tags": []}, "pdf", "", None, "") == ""


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616716": CERTS, "https://wioaplans.dol.gov/node/617286": REP,
         "https://wioaplans.dol.gov/node/617856": POINTER}
FORMS_SRC = {"id": "ok-title-ii-plan-forms", "jurisdiction": "oklahoma", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616716",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617286", "https://wioaplans.dol.gov/node/617856"],
             "citation": "Oklahoma WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("oklahoma", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ok-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617856")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

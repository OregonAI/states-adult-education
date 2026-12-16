"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for California: the Title II (AEFLA) items of the state's WIOA plan on the DOL State
Plan Portal, pages of the Department of Education's site (www.cde.ca.gov, a WordPress site whose page body is its `<main>` element), and the Board of Education's rules as PDFs
(read whole by the shared reader). Fixtures in tests/fixtures/california/ are real bytes fetched on 2026-12-15 through the corpus Fetcher.
This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "california"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
PAGE = (FIX / "cde-adult-education-page.html").read_bytes()
PLAN = "California PYs 2024-2027"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="california", host="wioaplans.dol.gov")


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="california", host="www.cde.ca.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_heading_and_the_states_answer_and_a_plan_with_no_modification_prints_no_label():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("California PYs 2024-2027 - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1].startswith("c. Corrections Education and other Education of Institutionalized Individuals")
    assert "2 Year Modification" not in lines and len(lines) > 3


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "ca-title-ii-plan-c", "jurisdiction": "california", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "California WIOA Unified State Plan PYs 2024-2027, Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "California PYs 2020-2023"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "california", "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", "california") is None


# ---- a page of the Department of Education's site ------------------------------------------------------------------------------------

def test_a_department_page_is_its_content_column_without_the_menus_the_sidebar_or_the_footer():
    text = page(PAGE)
    lines = text.splitlines()
    assert lines[0] == "State Funding"
    assert "Adult education is a public education program for all adults." in text
    assert "Trending in Adult Education" not in text and "Footer Navigation Menu" not in text and "Popular Content" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_with_no_content_column_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no content column"):
        page(b"<html><body><div><p>menu</p></div></body></html>")


def test_the_bot_challenge_the_site_answers_in_place_of_a_page_is_refused_not_read_as_the_page():
    challenge = b"<html><head><title>Radware Captcha Page</title></head><body><h1>Radware Captcha Page</h1><p>Please solve this CAPTCHA to request unblock to the website</p></body></html>"
    with pytest.raises(ValueError, match="no content column"):
        page(challenge)


PAGE_SRC = {"id": "ca-cde-adult-education", "jurisdiction": "california", "doc_type": "policy", "format": "html",
            "citation": "California Department of Education, web page: Adult Education", "title": "Adult Education",
            "identity_text": "Adult education is a public education program for all adults"}


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(PAGE), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "English Learner Roadmap"}, page(PAGE), "html")


def test_a_page_prints_no_effective_date_or_version():
    text = page(PAGE)
    assert states.effective_date(text, "policy", "california") is None
    assert states.source_version(text, "policy", "california", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("california", "notes")(PAGE_SRC, "html", "")
    assert "content column" in note and "menu" in note


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/492101": CERTS, "https://wioaplans.dol.gov/node/492671": REP,
         "https://wioaplans.dol.gov/node/579131": POINTER}
FORMS_SRC = {"id": "ca-title-ii-plan-forms", "jurisdiction": "california", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/492101",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492671", "https://wioaplans.dol.gov/node/579131"],
             "citation": "California WIOA Unified State Plan PYs 2024-2027, Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("california", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ca-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("579131")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

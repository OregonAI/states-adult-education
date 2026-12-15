"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of Massachusetts' WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov): the 2024-2027 plan, the newest the
portal shows for the state (owner ruling G9). Fixtures in tests/fixtures/massachusetts/ are real bytes fetched on 2026-12-15 through
the corpus Fetcher, one portal node each: the certifications node (a Yes/No table), the authorizing representative node, the first
General Education Provisions Act question node, the performance indicators node and item (a). This is the fixture the spec requires
before any Title II document is written: it proves what the shared reader (`src/title_ii_plan.py`) reads in Massachusetts' nodes,
whose cycle label has no modification part ("PYs 2024-2027") and whose nodes print no modification line."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "massachusetts"
CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
GEPA = (FIX / "portal-title-ii-gepa-question-1.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
ITEM_A = (FIX / "portal-title-ii-item-a.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = "Massachusetts PYs 2024-2027"


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="massachusetts", host=HOST)


def test_a_node_is_the_page_title_the_heading_and_the_states_answer_with_no_modification_line():
    lines = node(CERTS).splitlines()
    assert lines[:3] == [
        "Massachusetts PYs 2024-2027 - Adult Education and Family Literacy Act Program - "
        "Adult Education and Family Literacy Act Program Certifications",
        "Adult Education and Family Literacy Act Program Certifications",
        "The State Plan must include | Include"]


def test_a_yes_no_table_is_one_line_a_row_with_its_cells_joined_by_a_pipe():
    assert "1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes" in node(CERTS).splitlines()


def test_a_performance_indicator_table_keeps_its_header_row_and_its_footnote():
    lines = node(INDICATORS).splitlines()
    assert ("Performance Indicators | PY 2024 Expected Level | PY 2024 Negotiated Level | PY 2025 Expected Level | "
            "PY 2025 Negotiated Level") in lines
    assert "Median Earnings (Second Quarter After Exit) | $7,500 | $7,920 | $7,800 | $7,925" in lines
    assert lines[-1].startswith("1 The Departments have not issued the final rule defining Effectiveness in Serving Employers.")


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it():
    lines = node(REP).splitlines()
    assert "First Name | Wyvonne" in lines and "Last Name | Stevens-Carter" in lines


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = GEPA.decode("utf-8")
    assert 'class="plan-description' in page
    prompt = re.search(r'class="plan-description[^"]*">\s*(?:<[^>]+>\s*)*([^<]{40,})', page)
    assert prompt and prompt.group(1).strip() not in node(GEPA)


NODE_SRC = {"id": "ma-title-ii-plan-a", "jurisdiction": "massachusetts", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "Massachusetts WIOA Combined State Plan PYs 2024-2027, Title II, item a",
            "title": "a. Aligning of Content Standards"}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(ITEM_A), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Massachusetts PYs 2020-2023"}, node(ITEM_A), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(ITEM_A)
    assert states.source_version(text, "title_ii_plan", "massachusetts", "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", "massachusetts") is None


# ---- the forms group: certifications, assurances, representative and the four General Education Provisions Act questions ---

NODES = {"https://wioaplans.dol.gov/node/492191": CERTS, "https://wioaplans.dol.gov/node/492761": REP,
         "https://wioaplans.dol.gov/node/493046": GEPA}
FORMS_SRC = {"id": "ma-title-ii-plan-forms", "jurisdiction": "massachusetts", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": "https://wioaplans.dol.gov/node/492191",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492761", "https://wioaplans.dol.gov/node/493046"],
             "citation": "Massachusetts WIOA Combined State Plan PYs 2024-2027, Title II forms",
             "title": "Title II program certifications, authorizing representative and General Education Provisions Act questions"}


def bundle(tmp_path, routes=None, refetch=True):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("massachusetts", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", refetch)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ma-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot_so_a_shorter_document_never_passes_for_the_whole(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("493046")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_merged_forms_are_each_nodes_text_in_order_and_cited_only_when_every_named_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    assert "\n\n".join(node(b).rstrip("\n") for b in (CERTS, REP, GEPA)) == text.rstrip("\n")
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTS), "html")


def test_the_notes_list_every_other_nodes_address(tmp_path):
    from src import ingest
    raw, _ = bundle(tmp_path)
    notes = ingest.conversion_notes(FORMS_SRC, "html", node(raw))
    assert "https://wioaplans.dol.gov/node/492761" in notes and "https://wioaplans.dol.gov/node/493046" in notes

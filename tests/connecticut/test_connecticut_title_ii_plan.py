"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of Connecticut's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov): the plan for PYs 2026-2027 (Mod), the newest the portal
shows for the state (owner ruling G9; Unified State Plan). Fixtures in tests/fixtures/connecticut/ are real bytes fetched on 2026-12-15 through the
corpus Fetcher, one portal node each: the certifications node (a Yes/No table), the authorizing representative node, the second Section 427 node (the state's answer to the assurance),
the corrections item (c) and the performance indicators node. This is the fixture the spec requires before any Title II document
is written: it proves what the shared reader (`src/title_ii_plan.py`) reads in Connecticut's nodes (tables, the plan-modification label)."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "connecticut"
CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
LAST = (FIX / "portal-title-ii-section-427-answer.html").read_bytes()
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = 'Connecticut PYs 2026-2027 (Mod)'


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="connecticut", host=HOST)


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = node(CERTS).splitlines()
    assert lines[:3] == ['Connecticut PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Adult Education and Family Literacy Act Program Certifications', '2 Year Modification', 'Adult Education and Family Literacy Act Program Certifications']


def test_a_yes_no_table_is_one_line_a_row_with_its_cells_joined_by_a_pipe():
    assert '1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes' in node(CERTS).splitlines()


def test_a_performance_indicator_table_keeps_its_header_row():
    lines = node(INDICATORS).splitlines()
    assert 'Performance Indicators | PY 2026 Expected Level | PY 2026 Negotiated Level | PY 2027 Expected Level | PY 2027 Negotiated Level' in lines


def test_the_authorizing_representatives_node_is_kept_as_the_state_published_it():
    assert 'Email | kelli-marie.vallieres@ct.gov' in node(REP).splitlines()


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = CORRECTIONS.decode("utf-8")
    assert 'class="plan-description' in page
    prompt = re.search(r'class="plan-description[^"]*">\s*(?:<[^>]+>\s*)*([^<]{40,})', page)
    assert prompt and prompt.group(1).strip() not in node(CORRECTIONS)


NODE_SRC = {"id": "ct-title-ii-plan-c", "jurisdiction": "connecticut", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "Connecticut WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": 'c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))'}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(CORRECTIONS), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Connecticut PYs 2020-2023"}, node(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "connecticut", "html") == 'PYs 2026-2027 (Mod)'
    assert states.effective_date(text, "title_ii_plan", "connecticut") is None


NODES = {"https://wioaplans.dol.gov/node/616556": CERTS, "https://wioaplans.dol.gov/node/617126": REP,
         "https://wioaplans.dol.gov/node/617696": LAST}
FORMS_SRC = {"id": "ct-title-ii-plan-forms", "jurisdiction": "connecticut", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": "https://wioaplans.dol.gov/node/616556",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617126", "https://wioaplans.dol.gov/node/617696"],
             "citation": "Connecticut WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": 'Title II program certifications, assurances, authorizing representative and Section 427 assurance'}


def bundle(tmp_path, routes=None):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("connecticut", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ct-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617696")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_merged_forms_are_each_nodes_text_in_order_and_cited_only_when_every_named_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    assert "\n\n".join(node(b).rstrip("\n") for b in (CERTS, REP, LAST)) == text.rstrip("\n")
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTS), "html")


def test_the_notes_list_every_other_nodes_address(tmp_path):
    from src import ingest
    raw, _ = bundle(tmp_path)
    notes = ingest.conversion_notes(FORMS_SRC, "html", node(raw))
    assert "https://wioaplans.dol.gov/node/617126" in notes and "https://wioaplans.dol.gov/node/617696" in notes

"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of Wisconsin's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov). Fixtures in tests/fixtures/wisconsin-title-ii/ are
real bytes fetched on 2026-12-16 UTC through the corpus Fetcher, one portal node each. This is the fixture the spec requires before any
Title II document is written: it proves what the shared reader (`src/title_ii_plan.py`) reads in Wisconsin's nodes."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "wisconsin-title-ii"
CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
ITEM = (FIX / "portal-title-ii-item.html").read_bytes()
POINTER = (FIX / "portal-title-ii-pointer.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = "Wisconsin PYs 2024-2027"
MARKER = "wi-node"


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="wisconsin", host=HOST)


def test_a_node_with_no_modification_label_is_the_page_title_the_heading_and_the_states_answer():
    lines = node(CERTS).splitlines()
    assert lines[:2] == ['Wisconsin PYs 2024-2027 - Adult Education and Family Literacy Act Program - Adult Education and Family Literacy Act Program Certifications', 'Adult Education and Family Literacy Act Program Certifications']
    assert '1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes' in lines


def test_a_performance_indicator_table_keeps_its_header_row():
    lines = node(INDICATORS).splitlines()
    assert any(l.startswith('Performance Indicators | PY 2024 Expected Level') for l in lines)


def test_the_assurances_answers_are_kept_as_the_state_published_them():
    lines = node(REP).splitlines()
    for want in ['2. The eligible agency will ensure that there is at least one eligible provider serving each local area, as defined in section 3(32) of WIOA; | Yes']:
        assert want in lines


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = CERTS.decode("utf-8")
    prompt = re.search(r'class="plan-description[^"]*">\s*(?:<[^>]+>\s*)*(States must provide written and signed certifications that:)', page)
    assert prompt and prompt.group(1) not in node(CERTS)


NODE_SRC = {"id": "wi-title-ii-plan-c", "jurisdiction": "wisconsin", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "Wisconsin WIOA Combined State Plan PYs 2024-2027, Title II, item c", "title": 'c. Corrections Education and other Education of Institutionalized Individuals'}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(ITEM), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Wisconsin PYs 2020-2023"}, node(ITEM), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(ITEM)
    assert states.source_version(text, "title_ii_plan", "wisconsin", "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", "wisconsin") is None


NODES = {"https://wioaplans.dol.gov/node/492351": CERTS, "https://wioaplans.dol.gov/node/492636": REP, "https://wioaplans.dol.gov/node/579381": POINTER}
FORMS_SRC = {"id": "wi-title-ii-plan-forms", "jurisdiction": "wisconsin", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": 'https://wioaplans.dol.gov/node/492351',
             "bundle_urls": ['https://wioaplans.dol.gov/node/492636', 'https://wioaplans.dol.gov/node/579381'],
             "citation": "Wisconsin WIOA Combined State Plan PYs 2024-2027, Title II forms",
             "title": "Title II program certifications and representative"}


def bundle(tmp_path, routes=None):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("wisconsin", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- wi-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith('579381')}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_merged_forms_are_each_nodes_text_in_order_and_cited_only_when_every_named_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    assert "\n\n".join(node(b).rstrip("\n") for b in NODES.values()).rstrip("\n") == text.rstrip("\n")
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTS), "html")


def test_a_node_that_prints_narrative_not_saved_yet_is_refused_and_is_not_one_of_the_forms_documents_nodes():
    """Wisconsin's Authorizing or Certifying Representative node (492921) prints only the portal's placeholder, so there is no answer to mirror."""
    raw = (FIX / "portal-title-ii-representative-not-saved.html").read_bytes()
    with pytest.raises(ValueError, match="no answer"):
        states.to_text(raw, "html", "title_ii_plan", jurisdiction="wisconsin", host="wioaplans.dol.gov")


def test_the_forms_documents_notes_name_the_representative_node_that_is_not_held():
    note = states.hook("wisconsin", "extra_notes")(FORMS_SRC, "html", "", None, None)
    assert "https://wioaplans.dol.gov/node/492921" in note and "Narrative not saved yet." in note
    other = dict(FORMS_SRC, id="wi-title-ii-plan-a", bundle_urls=[])
    assert "492921" not in states.hook("wisconsin", "extra_notes")(other, "html", "", None, None)

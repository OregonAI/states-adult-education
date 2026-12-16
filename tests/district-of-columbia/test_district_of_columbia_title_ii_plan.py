"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of District of Columbia's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov). Fixtures in tests/fixtures/district-of-columbia-title-ii/ are
real bytes fetched on 2026-12-16 UTC through the corpus Fetcher, one portal node each. This is the fixture the spec requires before any
Title II document is written: it proves what the shared reader (`src/title_ii_plan.py`) reads in District of Columbia's nodes."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "district-of-columbia-title-ii"
CERTIFICATIONS = (FIX / "portal-title-ii-certifications.html").read_bytes()
ASSURANCES = (FIX / "portal-title-ii-assurances.html").read_bytes()
REPRESENTATIVE = (FIX / "portal-title-ii-representative.html").read_bytes()
GEPA_1 = (FIX / "portal-title-ii-gepa-1.html").read_bytes()
POINTER = (FIX / "portal-title-ii-pointer.html").read_bytes()
ITEM = (FIX / "portal-title-ii-item.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = "District of Columbia PYs 2026-2027 (Mod)"
MARKER = "dc-node"


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="district-of-columbia", host=HOST)


def test_a_node_is_the_page_title_the_modification_labelthe_heading_and_the_states_answer():
    lines = node(CERTIFICATIONS).splitlines()
    assert lines[:3] == ['District of Columbia PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Adult Education and Family Literacy Act Program Certifications', '2 Year Modification', 'Adult Education and Family Literacy Act Program Certifications']
    assert '1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes' in lines


def test_a_performance_indicator_table_keeps_its_header_row():
    lines = node(INDICATORS).splitlines()
    assert any(l.startswith('Performance Indicators | PY 2026 Expected Level | PY 2026 Negotiated Level | PY 2027 Expected Level | PY 2027 Negotiated Level') for l in lines)


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it():
    lines = node(REPRESENTATIVE).splitlines()
    for want in ['First Name | Michelle', 'Last Name | Johnson', 'Email | jmichelle.johnson@dc.gov']:
        assert want in lines


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = CERTIFICATIONS.decode("utf-8")
    prompt = re.search(r'class="plan-description[^"]*">\s*(?:<[^>]+>\s*)*([^<]{40,})', page)
    assert prompt and prompt.group(1) not in node(CERTIFICATIONS)


NODE_SRC = {"id": "dc-title-ii-plan-c", "jurisdiction": "district-of-columbia", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "District of Columbia WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c", "title": 'c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))'}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(ITEM), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTIFICATIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "District of Columbia PYs 2020-2023"}, node(ITEM), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(ITEM)
    assert states.source_version(text, "title_ii_plan", "district-of-columbia", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "district-of-columbia") is None


NODES = {"https://wioaplans.dol.gov/node/616566": CERTIFICATIONS, "https://wioaplans.dol.gov/node/616851": ASSURANCES, "https://wioaplans.dol.gov/node/617136": REPRESENTATIVE, "https://wioaplans.dol.gov/node/617421": GEPA_1, "https://wioaplans.dol.gov/node/617706": POINTER}
FORMS_SRC = {"id": "dc-title-ii-plan-forms", "jurisdiction": "district-of-columbia", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": 'https://wioaplans.dol.gov/node/616566',
             "bundle_urls": ['https://wioaplans.dol.gov/node/616851', 'https://wioaplans.dol.gov/node/617136', 'https://wioaplans.dol.gov/node/617421', 'https://wioaplans.dol.gov/node/617706'],
             "citation": "District of Columbia WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications and representative"}


def bundle(tmp_path, routes=None):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("district-of-columbia", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- dc-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith('617706')}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_merged_forms_are_each_nodes_text_in_order_and_cited_only_when_every_named_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    assert "\n\n".join(node(b).rstrip("\n") for b in NODES.values()).rstrip("\n") == text.rstrip("\n")
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTIFICATIONS), "html")

"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of Maryland's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov). Maryland's plan is a Combined State Plan
(its Title II items carry the combined-plan tag). Fixtures in tests/fixtures/maryland/ are real bytes fetched on
2026-12-15 through the corpus Fetcher, one portal node each: the certifications node (a Yes/No table), the authorizing
representative node, the Section 427 response node (question 1 of four), the corrections item (c) and the performance indicators node. This is the
fixture the spec requires before any Title II document is written: it proves what the shared reader (`src/title_ii_plan.py`) reads
in Maryland's nodes (tables, the plan-modification label)."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "maryland"
CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
SECTION427 = (FIX / "portal-title-ii-section-427.html").read_bytes()
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = "Maryland PYs 2024-2027"


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="maryland", host=HOST)


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = node(CERTS).splitlines()
    assert lines[:3] == [
        "Maryland PYs 2024-2027 - Adult Education and Family Literacy Act Program - "
        "Adult Education and Family Literacy Act Program Certifications",
        "Adult Education and Family Literacy Act Program Certifications",
        "The State Plan must include | Include"]
    assert "1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes" in lines


def test_a_performance_indicator_table_keeps_its_header_row():
    lines = node(INDICATORS).splitlines()
    assert any(l.startswith("Performance Indicators | PY 2024 Expected Level") for l in lines)


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it():
    lines = node(REP).splitlines()
    assert "Applicant’s Organization | Maryland Department of Labor" in lines and "First Name | Portia" in lines and "Last Name | Wu" in lines and "Title | Secretary" in lines


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = CERTS.decode("utf-8")
    prompt = re.search(r'class="plan-description[^"]*">\s*(?:<[^>]+>\s*)*(States must provide written and signed certifications that:)', page)
    assert prompt and prompt.group(1) not in node(CERTS)


NODE_SRC = {"id": "md-title-ii-plan-c", "jurisdiction": "maryland", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "Maryland WIOA Combined State Plan PYs 2024-2027, Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals"}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(CORRECTIONS), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Maryland PYs 2022-2023 (Mod)"}, node(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "maryland", "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", "maryland") is None


NODES = {"https://wioaplans.dol.gov/node/492186": CERTS, "https://wioaplans.dol.gov/node/492756": REP,
         "https://wioaplans.dol.gov/node/493041": SECTION427}
FORMS_SRC = {"id": "md-title-ii-plan-forms", "jurisdiction": "maryland", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": "https://wioaplans.dol.gov/node/492186",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492756", "https://wioaplans.dol.gov/node/493041"],
             "citation": "Maryland WIOA Combined State Plan PYs 2024-2027, Title II forms",
             "title": "Title II program certifications, authorizing representative and Section 427 assurance"}


def bundle(tmp_path, routes=None):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("maryland", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- md-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("493041")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_merged_forms_are_each_nodes_text_in_order_and_cited_only_when_every_named_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    assert "\n\n".join(node(b).rstrip("\n") for b in (CERTS, REP, SECTION427)) == text.rstrip("\n")
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTS), "html")

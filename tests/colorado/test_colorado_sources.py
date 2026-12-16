"""Seam: src.states (to_text, check_identity, effective_date, source_version, snapshot) for Colorado: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal and the
Department of Education's State Assessment Policy (a Word file). Fixtures in tests/fixtures/colorado/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "colorado"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
POLICY = (FIX / "state-assessment-policy.docx").read_bytes()
PLAN = "Colorado PYs 2024-2027"
J = "colorado"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Colorado PYs 2024-2027 - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "c. Corrections Education and other Education of Institutionalized Individuals"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "co-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Colorado WIOA Unified State Plan PYs 2024-2027, Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Colorado PYs 2020-2023"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2024-2027"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Department's State Assessment Policy (a Word file served at an address with no file extension) --------------------------------------

POLICY_SRC = {"id": "co-state-assessment-policy", "jurisdiction": J, "doc_type": "policy", "format": "docx", "citation": "Colorado Department of Education, Office of Adult Education Initiatives, 2024-25 State Assessment Policy",
              "title": "2024-25 State Assessment Policy", "identity_text": "2024-25 State Assessment Policy"}


def policy():
    return states.to_text(POLICY, "docx", "policy", jurisdiction=J, host="www.cde.state.co.us")


def test_the_assessment_policy_is_read_whole_by_the_shared_word_reader():
    text = policy()
    assert text.startswith("2024-25 State Assessment Policy") and "Office of Adult Education Initiatives" in text
    assert "Pre- and Post-Test Requirements" in text and "Contact Us" in text


def test_the_policy_is_the_cited_one_only_when_it_prints_its_title():
    states.check_identity(POLICY_SRC, policy(), "docx")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**POLICY_SRC, "identity_text": "2026-27 State Assessment Policy"}, policy(), "docx")


def test_the_policy_prints_its_effective_date_and_no_edition_beyond_it():
    text = policy()
    assert states.effective_date(text, "policy", J) == "2024-07-01"
    assert states.source_version(text, "policy", J, "docx") == ""


def test_a_page_of_the_departments_site_has_no_reader_so_it_is_stubbed_rather_than_guessed():
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(b"<html><body><p>x</p></body></html>", "html", "policy", jurisdiction=J, host="www.cde.state.co.us")


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
Q4 = (FIX / "portal-title-ii-section-427-q4.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/492106": CERTS, "https://wioaplans.dol.gov/node/492676": REP, "https://wioaplans.dol.gov/node/579136": Q4}
FORMS_SRC = {"id": "co-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/492106",
             "bundle_urls": ["https://wioaplans.dol.gov/node/492676", "https://wioaplans.dol.gov/node/579136"],
             "citation": "Colorado WIOA Unified State Plan PYs 2024-2027, Title II forms",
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
    assert re.findall(rb"(?m)^<!-- co-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("579136")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

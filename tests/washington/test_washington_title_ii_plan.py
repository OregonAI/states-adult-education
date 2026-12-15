"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, extra_notes, snapshot) for the Title II
(AEFLA) items of Washington's WIOA plan on the DOL State Plan Portal (wioaplans.dol.gov).
Fixtures in tests/fixtures/washington/ are real bytes fetched on 2026-12-15 through the corpus Fetcher, one portal node each:
the certifications node (a Yes/No table), the authorizing representative node, the Section 427 "Compliance can be found"
pointer node, the corrections item (c) and the performance indicators node (a table with a footnote). This is the fixture the
spec requires before any Title II document is written ("State modules"): it proves what the shared Title II reader
(`src/title_ii_plan.py`) reads in Washington's nodes (tables, the plan-modification label)."""
import re
from pathlib import Path

import pytest

from src import states
from tests.seedutil import make_corpus, make_fetcher

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "washington"
CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HOST = "wioaplans.dol.gov"
PLAN = "Washington PYs 2026-2027 (Mod)"


def node(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="washington", host=HOST)


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = node(CERTS).splitlines()
    assert lines[:3] == [
        "Washington PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - "
        "Adult Education and Family Literacy Act Program Certifications",
        "2 Year Modification",
        "Adult Education and Family Literacy Act Program Certifications"]
    assert lines[3] == "The State Plan must include | Include"


def test_a_yes_no_table_is_one_line_a_row_with_its_cells_joined_by_a_pipe():
    lines = node(CERTS).splitlines()
    assert "1. The plan is submitted by the State agency that is eligible to submit the plan; | Yes" in lines
    assert "8. The plan is the basis for State operation and administration of the program; | Yes" in lines


def test_the_federal_prompt_the_portal_prints_apart_from_the_answer_is_not_read():
    page = CERTS.decode("utf-8")
    prompt = re.search(r'class="plan-description">\s*(?:<[^>]+>\s*)*(States must provide written and signed certifications that:)', page)
    assert prompt, "the fixture prints the federal prompt in its own element"
    assert prompt.group(1) not in node(CERTS)
    assert "View corresponding narrative" not in node(CERTS)


def test_a_performance_indicator_table_keeps_its_header_rows_and_its_footnote():
    lines = node(INDICATORS).splitlines()
    assert "Performance indicators table" in lines
    assert ("Performance Indicators | PY 2026 Expected Level | PY 2026 Negotiated Level | PY 2027 Expected Level | "
            "PY 2027 Negotiated Level") in lines
    assert "Median Earnings (Second Quarter After Exit) | $6,900 | $6,900 | $7,000 | $7,000" in lines
    assert lines[-1].startswith("1 The Departments have not issued the final rule defining Effectiveness in Serving Employers.")


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it():
    assert "First Name | Troy" in node(REP).splitlines()
    assert "Last Name | Goracke" in node(REP).splitlines()


def test_a_node_whose_answer_says_the_narrative_is_not_saved_is_refused():
    empty = CORRECTIONS.replace(b'plan-answer__value plan-answer__value--not-empty">',
                                b'plan-answer__value">Narrative not saved yet.</div><div hidden>', 1)
    assert empty != CORRECTIONS
    with pytest.raises(ValueError, match="no answer"):
        node(empty)


def test_a_page_that_is_not_a_portal_node_is_refused():
    with pytest.raises(ValueError):
        node(b"<html><head><title>Access denied</title></head><body>none</body></html>")


NODE_SRC = {"id": "wa-title-ii-plan-c", "jurisdiction": "washington", "doc_type": "title_ii_plan", "identity_text": PLAN,
            "citation": "Washington WIOA Combined State Plan PYs 2026-2027 (Mod), Title II item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals "
                     "(WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, node(CORRECTIONS), "html")


def test_a_node_of_another_item_or_another_plan_cycle_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, node(CERTS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Washington PYs 2024-2027"}, node(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_as_the_portal_prints_it_and_no_date_is_invented():
    text = node(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "washington", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "washington") is None


def test_the_conversion_notes_say_what_the_reader_left_out_and_what_it_wrote():
    from src import ingest
    notes = ingest.conversion_notes(NODE_SRC, "html", node(CORRECTIONS))
    assert "federal" in notes and "prompt" in notes
    assert "modification" in notes.lower()


# ---- the forms group: one document merged from several nodes (docs/spec.md, Open table, G4) ----------------------------

NODES = {"https://wioaplans.dol.gov/node/616786": CERTS, "https://wioaplans.dol.gov/node/617356": REP,
         "https://wioaplans.dol.gov/node/617926": POINTER}
FORMS_SRC = {"id": "wa-title-ii-plan-forms", "jurisdiction": "washington", "doc_type": "title_ii_plan", "format": "html",
             "identity_text": PLAN, "url": "https://wioaplans.dol.gov/node/616786",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617356", "https://wioaplans.dol.gov/node/617926"],
             "citation": "Washington WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and Section 427 assurance"}


def bundle(tmp_path, routes=None, refetch=True, calls=None):
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, calls)
    return states.hook("washington", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", refetch)


def test_the_snapshot_of_a_merged_document_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- wa-node: (\S+) -->$", raw) == [u.encode() for u in NODES]
    assert (tmp_path / "forms.html").read_bytes() == raw


def test_a_kept_snapshot_is_not_fetched_again_unless_a_refetch_is_asked_for(tmp_path):
    bundle(tmp_path)
    calls = []
    raw, fresh = bundle(tmp_path, refetch=False, calls=calls)
    assert fresh is False and calls == [] and raw == (tmp_path / "forms.html").read_bytes()


def test_a_node_that_is_not_served_leaves_no_snapshot_so_a_shorter_document_never_passes_for_the_whole(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617926")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_a_snapshot_with_no_bundle_is_the_one_get_of_the_entrys_url():
    assert states.hook("washington", "snapshot")({**FORMS_SRC, "bundle_urls": []}, None, Path("/nonexistent/x.html"), True) is None


def test_the_merged_text_is_each_nodes_text_in_order_with_one_blank_line_between(tmp_path):
    raw, _ = bundle(tmp_path)
    text = node(raw)
    blocks = text.rstrip("\n").split("\n\n")
    assert [b.splitlines()[0] for b in blocks] == [node(b).splitlines()[0] for b in (CERTS, REP, POINTER)]
    assert "\n\n".join(node(b).rstrip("\n") for b in (CERTS, REP, POINTER)) == text.rstrip("\n")


def test_a_merged_document_is_the_cited_group_only_when_every_named_node_is_in_it(tmp_path):
    raw, _ = bundle(tmp_path)
    states.check_identity(FORMS_SRC, node(raw), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, node(CERTS), "html")           # one node of the three


def test_the_notes_list_every_other_nodes_address_and_the_entry_url_is_the_first(tmp_path):
    from src import ingest
    raw, _ = bundle(tmp_path)
    notes = ingest.conversion_notes(FORMS_SRC, "html", node(raw))
    assert "https://wioaplans.dol.gov/node/617356" in notes and "https://wioaplans.dol.gov/node/617926" in notes
    assert notes.index("617356") < notes.index("617926")
    assert "https://wioaplans.dol.gov/node/616786" in notes          # named as the source_url node

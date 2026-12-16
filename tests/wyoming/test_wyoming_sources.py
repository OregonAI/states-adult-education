"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Wyoming: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal, pages of the Wyoming Community College Commission's site (communitycolleges.wy.edu), the rest being PDFs read whole by the shared reader. Fixtures in
tests/fixtures/wyoming/ are real bytes fetched on 2026-12-16 through the corpus Fetcher. The portal fixtures are the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "wyoming"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
ENROLLING = (FIX / "wccc-enrolling-page.html").read_bytes()
HSEC = (FIX / "wccc-hsec-page.html").read_bytes()
PLAN = "Wyoming PYs 2026-2027 (Mod)"
J = "wyoming"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def wccc(raw):
    return states.to_text(raw, "html", "policy", jurisdiction=J, host="communitycolleges.wy.edu")


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Wyoming PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "wy-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Wyoming WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Wyoming PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Commission's pages ---------------------------------------------------------------------------------------------------------

def test_a_page_is_its_content_block_without_the_menus_the_contact_block_and_the_footer():
    text = wccc(ENROLLING)
    assert "Who can enroll?" in text and "If a student is 16 or 17 years old, the student must complete an age waiver application form" in text
    for outside in ("Drawdown Portal", "Commission Rules & Statutes", "Skip to main content", "Terms & Conditions", "2300 Capitol Ave."):
        assert outside not in text


def test_the_equivalency_page_keeps_the_costs_and_the_retake_rule():
    text = wccc(HSEC)
    assert "What is the High School Equivalency program?" in text
    assert "retake a high school equivalency subtest up to six times per calendar year" in text
    assert "Virtual testing is not allowed for 16 and 17-year old students." in text


def test_a_page_with_no_content_block_is_refused_so_a_changed_layout_is_not_mirrored_empty():
    with pytest.raises(ValueError, match="no content"):
        wccc(b"<html><body><div>Nothing here</div></body></html>")


def test_a_page_of_another_host_has_no_reader():
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(ENROLLING, "html", "policy", jurisdiction=J, host="ae.wyo.gov")


def test_the_pages_are_mirrored_with_a_note_saying_what_was_read_and_what_was_not():
    note = states.hook(J, "notes")({"doc_type": "policy"}, "html", wccc(ENROLLING))
    assert "content block" in note and "menus, contact block and footer are not read" in note
    assert states.effective_date(wccc(ENROLLING), "policy", J) is None


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616801": CERTS, "https://wioaplans.dol.gov/node/617371": REP, "https://wioaplans.dol.gov/node/617941": POINTER}
FORMS_SRC = {"id": "wy-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616801",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617371", "https://wioaplans.dol.gov/node/617941"],
             "citation": "Wyoming WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook(J, "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- wy-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617941")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_representative_node_names_the_organization_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    rep = portal(REP)
    assert "Applicant’s Organization | Wyoming Community College Commission" in rep     # the eligible agency, as the state entered it
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

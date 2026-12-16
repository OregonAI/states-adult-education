"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Utah: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal, a page and a rule page of the Utah State Board of Education's site (schools.utah.gov), the rest being PDFs read whole by the shared reader. Fixtures in
tests/fixtures/utah/ are real bytes fetched on 2026-12-16 through the corpus Fetcher. The portal fixtures are the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "utah"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
HSE = (FIX / "board-hse-page.html").read_bytes()
RULE = (FIX / "board-rule-r277-722.html").read_bytes()
PLAN = "Utah PYs 2026-2027 (Mod)"
J = "utah"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def board(raw):
    return states.to_text(raw, "html", "policy", jurisdiction=J, host="schools.utah.gov")


def rule(raw):
    return states.to_text(raw, "html", "rule", jurisdiction=J, host="www.schools.utah.gov")


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("Utah PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "ut-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Utah WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Utah PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Board's pages and rule pages -----------------------------------------------------------------------------------------------------

def test_a_board_page_is_its_content_block_without_the_menus_the_sidebar_and_the_footer():
    text = board(HSE)
    lines = text.splitlines()
    assert lines[:3] == ["1. Home", "2. Adult Education", "3. High School Equivalency (HSE) GED"]
    assert "Anyone who is 18 years of age or older whose high school class has graduated is eligible to take the GED" in text
    for outside in ("Mailing Address", "Site Map", "Accessibility and Nondiscrimination", "Search Our Agency", "Translate"):
        assert outside not in text


def test_a_rule_page_is_its_rule_text_tab_only_and_the_other_tabs_are_not_the_rule():
    text = rule(RULE)
    lines = text.splitlines()
    assert lines[0] == "R277. Education, Administration." and lines[1] == "R277-722. Procedures for the Focused Graduation Pathway."
    assert "(2) The purpose of this rule is to describe the standards and procedures required for an individual to utilize the Focused Graduation Pathway." in text
    assert "R277-702, Procedures for the High School Completion Diploma" in text and "Primary Contact:" in text
    assert "R277722EffectiveFebruary2025" not in text and "About this Rule" not in text


def test_a_page_with_no_content_block_or_no_active_tab_is_refused_so_a_changed_layout_is_not_mirrored_empty():
    page = b"<html><body><div>Nothing here</div></body></html>"
    with pytest.raises(ValueError, match="no content"):
        board(page)
    with pytest.raises(ValueError, match="no rule text"):
        rule(page)


def test_a_page_of_another_host_has_no_reader_and_the_legislatures_site_is_not_read():
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(HSE, "html", "policy", jurisdiction=J, host="le.utah.gov")


def test_the_notes_say_what_was_read_and_no_date_is_invented():
    note = states.hook(J, "notes")({"doc_type": "rule"}, "html", rule(RULE))
    assert "first tab (Rule Text)" in note and "History tab" in note
    assert "content block" in states.hook(J, "notes")({"doc_type": "policy"}, "html", board(HSE))
    assert states.effective_date(rule(RULE), "rule", J) is None

# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616766": CERTS, "https://wioaplans.dol.gov/node/617336": REP, "https://wioaplans.dol.gov/node/617906": POINTER}
FORMS_SRC = {"id": "ut-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616766",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617336", "https://wioaplans.dol.gov/node/617906"],
             "citation": "Utah WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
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
    assert re.findall(rb"(?m)^<!-- ut-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617906")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_representative_node_names_the_organization_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    rep = portal(REP)
    assert "Applicant’s Organization | Utah State Board of Education" in rep     # the eligible agency, as the state entered it
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")


def test_the_overview_pages_in_page_navigation_sidebar_is_not_part_of_the_text():
    text = board((FIX / "board-overview-page.html").read_bytes())
    assert "Adult Education" in text
    assert "Navigate this section:" not in text

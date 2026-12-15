"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Michigan: the Title II (AEFLA) items of the state's WIOA plan on the
DOL State Plan Portal, and the section of the Michigan Compiled Laws the Legislature serves as a PDF. Fixtures in tests/fixtures/michigan/ are real bytes fetched on
2026-12-15 through the corpus Fetcher. This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "michigan"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
SECTION = (FIX / "mcl-388-1707.pdf").read_bytes()
PLAN = "Michigan PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="michigan", host="wioaplans.dol.gov")


def statute():
    return states.to_text(SECTION, "pdf", "statute", jurisdiction="michigan", host="www.legislature.mi.gov")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0] == ("Michigan PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - "
                        "Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "mi-title-ii-plan-c", "jurisdiction": "michigan", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Michigan WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Michigan PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "michigan", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "michigan") is None


# ---- a section of the Michigan Compiled Laws, as the Legislature's PDF ------------------------------------------------------------------

STATUTE_SRC = {"id": "mi-mcl-388-1707", "jurisdiction": "michigan", "doc_type": "statute", "format": "pdf", "citation": "MCL 388.1707",
               "title": "State School Aid Act of 1979, section 388.1707: Adult education programs; eligibility requirements; calculation of payments; definitions.",
               "identity_text": "388.1707 Adult education programs"}


def test_the_section_is_read_whole_from_its_act_heading_to_its_history_notes():
    lines = statute().splitlines()
    assert lines[0].strip() == "THE STATE SCHOOL AID ACT OF 1979 (EXCERPT)"
    assert any(l.strip().startswith("388.1707 Adult education programs; eligibility requirements") for l in lines)
    assert any("(3) To be eligible to be a participant funded under this section" in l for l in lines)


def test_a_pdf_is_the_cited_section_when_it_opens_a_line_on_that_number_and_no_other():
    states.check_identity(STATUTE_SRC, statute(), "pdf")
    with pytest.raises(ValueError, match="is not MCL 388.170"):
        states.check_identity({**STATUTE_SRC, "citation": "MCL 388.170"}, statute(), "pdf")


def test_a_section_gets_no_effective_date_and_its_version_is_the_compilation_the_page_footer_prints():
    assert states.effective_date(statute(), "statute", "michigan") is None
    assert states.source_version(statute(), "statute", "michigan", "pdf") == "Complete Through PA 114 of 2026"


def test_the_notes_say_what_the_statute_pdfs_header_and_footer_are():
    note = states.hook("michigan", "extra_notes")(STATUTE_SRC, "pdf", statute(), None, "Complete Through PA 114 of 2026")
    assert "Michigan Compiled Laws Complete Through PA 114 of 2026" in note and "Rendered" in note


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616641": CERTS, "https://wioaplans.dol.gov/node/617211": REP,
         "https://wioaplans.dol.gov/node/617781": POINTER}
FORMS_SRC = {"id": "mi-title-ii-plan-forms", "jurisdiction": "michigan", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616641",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617211", "https://wioaplans.dol.gov/node/617781"],
             "citation": "Michigan WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("michigan", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- mi-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617781")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    assert "First Name | Stephanie" in text.splitlines() and "Last Name | Beckhorn" in text.splitlines()
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

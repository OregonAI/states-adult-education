"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for North Dakota: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal, and the Legislature's PDFs of a Century Code chapter and an Administrative Code chapter (read whole by the shared reader). Fixtures in tests/fixtures/north-dakota/ are real bytes
fetched on 2026-12-16 through the corpus Fetcher; the PDFs are read from the committed snapshots. The portal fixtures are the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "north-dakota"
SNAP = ROOT / "_meta" / "snapshots"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
PLAN = "North Dakota PYs 2026-2027 (Mod)"
J = "north-dakota"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("North Dakota PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "nd-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "North Dakota WIOA Unified State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "North Dakota PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the Legislature's PDFs ----------------------------------------------------------------------------------------------------------

def read(name, doc_type):
    return states.to_text((SNAP / name).read_bytes(), "pdf", doc_type, jurisdiction=J, host="ndlegis.gov")


CODE_SRC = {"id": "nd-ndcc-15-1-26", "jurisdiction": J, "doc_type": "statute", "format": "pdf", "citation": "North Dakota Century Code chapter 15.1-26",
            "title": "North Dakota Century Code chapter 15.1-26, Adult Education", "identity_text": "CHAPTER 15.1-26 ADULT EDUCATION"}
RULE_SRC = {"id": "nd-ndac-67-17-01", "jurisdiction": J, "doc_type": "rule", "format": "pdf", "citation": "North Dakota Administrative Code chapter 67-17-01",
            "title": "North Dakota Administrative Code chapter 67-17-01, Adult Education Programs", "identity_text": "CHAPTER 67-17-01 ADULT EDUCATION PROGRAMS"}


def test_the_century_code_chapter_is_read_whole_and_is_the_cited_chapter_when_it_prints_its_number_and_heading():
    text = read("nd-ndcc-15-1-26.pdf", "statute")
    assert "15.1-26-05. General equivalency diplomas" in " ".join(text.split()) and "15.1-26-08" in text
    states.check_identity(CODE_SRC, text, "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**CODE_SRC, "identity_text": "CHAPTER 15.1-27 STATE AID"}, text, "pdf")


def test_the_administrative_code_chapter_is_read_whole_and_the_wrong_chapter_is_refused():
    text = read("nd-ndac-67-17-01.pdf", "rule")
    assert "67-17-01-08" in text and "Reporting" in text
    states.check_identity(RULE_SRC, text, "pdf")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**RULE_SRC, "identity_text": "CHAPTER 67-16-01 ALTERNATIVE HIGH SCHOOLS"}, text, "pdf")


def test_the_chapters_print_histories_not_an_effective_date_so_none_is_recorded_and_the_notes_say_so():
    text = read("nd-ndac-67-17-01.pdf", "rule")
    assert "History: Effective January 1, 2000; amended effective July 1, 2016." in text
    assert states.effective_date(text, "rule", J) is None and states.effective_date(read("nd-ndcc-15-1-26.pdf", "statute"), "statute", J) is None
    note = states.hook(J, "extra_notes")(RULE_SRC, "pdf", text, None, "")
    assert "History" in note and "no single effective date" in note


def test_a_page_of_the_departments_site_has_no_reader_so_it_is_not_read_as_a_generic_page():
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(b"<html><body><p>x</p></body></html>", "html", "policy", jurisdiction=J, host="www.nd.gov")


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616701": CERTS, "https://wioaplans.dol.gov/node/617271": REP, "https://wioaplans.dol.gov/node/617841": POINTER}
FORMS_SRC = {"id": "nd-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616701",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617271", "https://wioaplans.dol.gov/node/617841"],
             "citation": "North Dakota WIOA Unified State Plan PYs 2026-2027 (Mod), Title II forms",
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
    assert re.findall(rb"(?m)^<!-- nd-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617841")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_representative_node_is_the_lobbying_certification_with_no_organization_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    rep = portal(REP)
    assert "CERTIFICATION REGARDING LOBBYING" in rep      # the state entered no organization or name: its answer is the federal text itself (research note 06)
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

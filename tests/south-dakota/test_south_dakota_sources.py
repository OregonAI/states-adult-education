"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for South Dakota: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal, a page of the Department of Labor and Regulation (dlr.sd.gov) and the Department of Education's GED page (doe.sd.gov), the rest being PDFs read whole by the shared reader. Fixtures in
tests/fixtures/south-dakota/ are real bytes fetched on 2026-12-16 through the corpus Fetcher. The portal fixtures are the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "south-dakota"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
DLR = (FIX / "dlr-adult-education-page.html").read_bytes()
DOE = (FIX / "doe-ged-page.html").read_bytes()
PLAN = "South Dakota PYs 2026-2027 (Mod)"
J = "south-dakota"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction=J, host="wioaplans.dol.gov")


def dlr(raw=DLR):
    return states.to_text(raw, "html", "policy", jurisdiction=J, host="dlr.sd.gov")


def doe(raw=DOE):
    return states.to_text(raw, "html", "policy", jurisdiction=J, host="doe.sd.gov")


def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0].startswith("South Dakota PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - Corrections Education")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "sd-title-ii-plan-c", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "South Dakota WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "South Dakota PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", J, "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", J) is None


# ---- the two departments' pages -----------------------------------------------------------------------------------------------------

def test_the_agencys_page_is_its_article_without_the_forms_list_the_menus_and_the_footer():
    text = dlr()
    lines = text.splitlines()
    assert lines[0] == "Workforce Services for Individuals" and lines[1] == "Adult Education"
    assert "Assist adults in attaining a secondary school diploma" in text and "Phone: 605.202.5937" in text
    for outside in ("Find a Form", "Abstracter Licensing", "Reemployment Assistance", "Request Public Records", "skip to Main Content"):
        assert outside not in text
    assert any(l.startswith("1. Assist adults to become literate") for l in lines)    # the ordered list keeps its numbers


def test_the_geds_page_keeps_the_age_rules_and_the_accordion_text_the_browser_folds_and_drops_the_header_and_footer():
    text = doe()
    assert text.splitlines()[2] == "High School Equivalency (GED®)"
    assert "Students who are at least 16 years old, may be eligible to take the GED® Test" in text
    assert "Anyone over the age of 18 who is not currently enrolled" in text
    assert "The South Dakota Department of Education does NOT provide official transcripts or certificates." in text
    for outside in ("A-Z Index", "Request Public Records", "Online Disclaimer and Limitation of Liability", "800 Governors Dr."):
        assert outside not in text


def test_a_page_with_no_content_block_is_refused_so_a_changed_layout_is_not_mirrored_empty():
    page = b"<html><body><div>Nothing here</div></body></html>"
    with pytest.raises(ValueError, match="no content"):
        dlr(page)
    with pytest.raises(ValueError, match="no content"):
        doe(page)


def test_a_page_of_another_host_has_no_reader():
    with pytest.raises(ValueError, match="no to_text"):
        states.to_text(DLR, "html", "policy", jurisdiction=J, host="www.sd.gov")


def test_the_pages_are_mirrored_with_a_note_saying_what_was_read_and_what_was_not():
    note = states.hook(J, "notes")({"doc_type": "policy"}, "html", dlr())
    assert "content block" in note and "header, menus and footer are not read" in note
    assert states.effective_date(dlr(), "policy", J) is None

# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616751": CERTS, "https://wioaplans.dol.gov/node/617321": REP, "https://wioaplans.dol.gov/node/617891": POINTER}
FORMS_SRC = {"id": "sd-title-ii-plan-forms", "jurisdiction": J, "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616751",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617321", "https://wioaplans.dol.gov/node/617891"],
             "citation": "South Dakota WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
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
    assert re.findall(rb"(?m)^<!-- sd-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617891")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_representative_node_names_the_organization_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    rep = portal(REP)
    assert "Applicant’s Organization | South Dakota Department of Labor and Regulation" in rep     # the eligible agency, as the state entered it
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")

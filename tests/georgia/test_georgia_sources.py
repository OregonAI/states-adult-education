"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes, snapshot) for Georgia: the Title II (AEFLA) items of the state's WIOA plan on the
DOL State Plan Portal, a page of the Technical College System of Georgia's site (www.tcsg.edu, WordPress), and a Word file of the Office of Adult Education.
Fixtures in tests/fixtures/georgia/ are real bytes fetched on 2026-12-15 through the corpus Fetcher. This is the fixture the spec requires before any Title II document is written."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "georgia"
CORRECTIONS = (FIX / "portal-title-ii-corrections.html").read_bytes()
INDICATORS = (FIX / "portal-title-ii-indicators.html").read_bytes()
GED_PAGE = (FIX / "tcsg-ged-page.html").read_bytes()
UNDERAGE = (FIX / "underage-students.docx").read_bytes()
PLAN = "Georgia PYs 2026-2027 (Mod)"


def portal(raw):
    return states.to_text(raw, "html", "title_ii_plan", jurisdiction="georgia", host="wioaplans.dol.gov")


def page(raw=GED_PAGE, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="georgia", host="www.tcsg.edu")


# ---- the plan's Title II nodes -----------------------------------------------------------------------------------------------

def test_a_node_is_the_page_title_the_modification_label_the_heading_and_the_states_answer():
    lines = portal(CORRECTIONS).splitlines()
    assert lines[0] == ("Georgia PYs 2026-2027 (Mod) - Adult Education and Family Literacy Act Program - "
                        "Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))")
    assert lines[1] == "2 Year Modification"
    assert lines[2] == "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"
    assert len(lines) > 4


def test_a_performance_indicator_table_keeps_its_header_row():
    assert any(l.startswith("Performance Indicators | ") for l in portal(INDICATORS).splitlines())


NODE_SRC = {"id": "ga-title-ii-plan-c", "jurisdiction": "georgia", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
            "citation": "Georgia WIOA Combined State Plan PYs 2026-2027 (Mod), Title II, item c",
            "title": "c. Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb))"}


def test_a_node_is_the_cited_item_only_when_it_prints_the_plan_name_and_the_items_heading():
    states.check_identity(NODE_SRC, portal(CORRECTIONS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(NODE_SRC, portal(INDICATORS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**NODE_SRC, "identity_text": "Georgia PYs 2024-2027"}, portal(CORRECTIONS), "html")


def test_the_plan_cycle_is_the_source_version_and_no_date_is_invented():
    text = portal(CORRECTIONS)
    assert states.source_version(text, "title_ii_plan", "georgia", "html") == "PYs 2026-2027 (Mod)"
    assert states.effective_date(text, "title_ii_plan", "georgia") is None


# ---- a page of the Technical College System of Georgia's site --------------------------------------------------------------------

PAGE_SRC = {"id": "ga-tcsg-ged-test", "jurisdiction": "georgia", "doc_type": "policy", "format": "html",
            "citation": "Technical College System of Georgia, Office of Adult Education, GED Test in Georgia",
            "title": "GED Test in Georgia", "identity_text": "GED Test in Georgia"}


def test_a_page_is_its_main_content_with_the_states_own_wording_and_none_of_the_sites_header_menu_or_footer():
    text = page()
    lines = text.splitlines()
    assert "GED Test in Georgia" in lines
    assert any(l.startswith("In Georgia, if you take the test in person or online, the cost if the same. It is $46 per subject or $184") for l in lines)
    assert "Skip to content" not in text and "Find a Class Near You" not in text and "Powered by TCSG Web Services" not in text
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_page_is_the_cited_one_only_when_it_prints_the_identity_text():
    states.check_identity(PAGE_SRC, page(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "identity_text": "HiSET Exam in Georgia"}, page(), "html")


def test_a_page_with_no_main_content_is_refused_rather_than_read_as_its_whole_html():
    with pytest.raises(ValueError, match="no main content"):
        page(b"<html><body><p>Skip to content</p><div>menu</div></body></html>")


def test_a_page_gets_no_effective_date_and_no_version():
    assert states.effective_date(page(), "policy", "georgia") is None
    assert states.source_version(page(), "policy", "georgia", "html") == ""


def test_the_notes_say_what_part_of_the_page_was_read():
    note = states.hook("georgia", "notes")(PAGE_SRC, "html", page())
    assert "main content" in note and "header" in note and "footer" in note


# ---- a Word file of the Office of Adult Education ----------------------------------------------------------------------------------

def test_a_word_file_prints_its_effective_date_and_the_shared_reader_takes_it():
    text = states.to_text(UNDERAGE, "docx", "policy", jurisdiction="georgia")
    assert text.startswith("Requirements for 16 & 17 year-olds to Take the")
    assert states.effective_date(text, "policy", "georgia") == "2026-07-01"


# ---- the forms, merged ------------------------------------------------------------------------------------------------------------

CERTS = (FIX / "portal-title-ii-certifications.html").read_bytes()
REP = (FIX / "portal-title-ii-representative.html").read_bytes()
POINTER = (FIX / "portal-title-ii-compliance-pointer.html").read_bytes()
NODES = {"https://wioaplans.dol.gov/node/616576": CERTS, "https://wioaplans.dol.gov/node/617146": REP,
         "https://wioaplans.dol.gov/node/617716": POINTER}
FORMS_SRC = {"id": "ga-title-ii-plan-forms", "jurisdiction": "georgia", "doc_type": "title_ii_plan", "format": "html", "identity_text": PLAN,
             "url": "https://wioaplans.dol.gov/node/616576",
             "bundle_urls": ["https://wioaplans.dol.gov/node/617146", "https://wioaplans.dol.gov/node/617716"],
             "citation": "Georgia WIOA Combined State Plan PYs 2026-2027 (Mod), Title II forms",
             "title": "Title II program certifications, authorizing representative and compliance pointer"}


def bundle(tmp_path, routes=None):
    from tests.seedutil import make_corpus, make_fetcher
    cfg = make_corpus(tmp_path, [])
    fetcher = make_fetcher(cfg, {u: (200, b) for u, b in (routes or NODES).items()}, None)
    return states.hook("georgia", "snapshot")(FORMS_SRC, fetcher, tmp_path / "forms.html", True)


def test_the_snapshot_of_the_forms_is_each_node_behind_a_line_naming_its_address_in_the_plan_pages_order(tmp_path):
    import re
    raw, fresh = bundle(tmp_path)
    assert fresh is True
    assert re.findall(rb"(?m)^<!-- ga-node: (\S+) -->$", raw) == [u.encode() for u in NODES]


def test_a_node_that_is_not_served_leaves_no_snapshot(tmp_path):
    import httpx
    routes = {u: b for u, b in NODES.items() if not u.endswith("617716")}
    with pytest.raises(httpx.HTTPStatusError):
        bundle(tmp_path, routes)
    assert not (tmp_path / "forms.html").exists()


def test_the_authorizing_representatives_name_is_kept_as_the_state_published_it_and_the_forms_cite_only_when_every_node_is_in_them(tmp_path):
    raw, _ = bundle(tmp_path)
    text = portal(raw)
    assert "First Name | Serena" in text.splitlines() and "Last Name | Walker" in text.splitlines()
    states.check_identity(FORMS_SRC, text, "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(FORMS_SRC, portal(CERTS), "html")


def test_the_screen_reader_only_expand_label_is_not_glued_to_the_accordion_headings():
    text = page()
    assert "Who is eligible to take the GED test?" in text.splitlines()
    assert "ExpandWho" not in text and "Expand" not in " ".join(l.split()[0] for l in text.splitlines() if l.strip())
    assert not any(l.endswith("Expand") for l in text.splitlines())


def test_script_style_and_noscript_inside_main_are_not_read():
    raw = b"<html><body><main><h1>Title</h1><script>var x = 1;</script><style>p {color: red}</style><noscript>enable scripts</noscript><p>Body text</p></main></body></html>"
    assert page(raw).splitlines() == ["Title", "Body text"]


def test_the_notes_say_the_expand_label_is_not_read_and_that_tab_labels_run_together():
    note = " ".join(states.hook("georgia", "notes")(PAGE_SRC, "html", page()).split())
    assert "screen-reader-only label \"Expand\"" in note and "tab labels" in note and "no space" in note

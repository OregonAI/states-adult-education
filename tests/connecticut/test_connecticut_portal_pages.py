"""Seam: src.states (to_text, check_identity, source_version, effective_date, notes) for the pages of the Connecticut State Department of
Education's adult education section on portal.ct.gov. Each page is a page title and a block of tabs; each tab (Overview, Documents/Forms,
Laws/Regulations and so on) is a page of its own at its own address. The fixtures in tests/fixtures/connecticut/ are real bytes fetched on
2026-12-15 through the corpus Fetcher. PDFs, Word and Excel files are read by the shared readers."""
from pathlib import Path

import pytest

from corpus_toolkit import html_reader as hr
from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "connecticut"
GRANTS = (FIX / "csde-adult-education-state-grants.html").read_bytes()
LAWS = (FIX / "csde-adult-education-state-grants-regulations.html").read_bytes()
REGISTER = (FIX / "csde-ged-registration-and-testing.html").read_bytes()


def page(raw, doc_type="procedure"):
    return states.to_text(raw, "html", doc_type, jurisdiction="connecticut", host="portal.ct.gov")


def test_an_overview_page_is_its_title_then_its_content_one_line_a_paragraph_and_list_item():
    lines = page(GRANTS).splitlines()
    assert lines[0] == "Adult Education State Grants"
    assert lines[1] == "Overview"
    assert "All adult education providers must offer the mandated programs:" in lines
    assert "At least one pathway to a high school diploma (Credit Diploma, GED or NEDP)" in "\n".join(lines)


def test_another_tab_is_named_after_its_page_and_its_tab_and_holds_the_tabs_list():
    lines = page(LAWS).splitlines()
    assert lines[0] == "Adult Education State Grants: Laws/Regulations"
    assert lines[1] == "Laws/Regulations"
    assert "- Sec. 10-69 Adult education." in lines
    assert "- Sec. 10-73b Grants for adult education services or programs conforming to state plan." in lines
    assert "II. Additional CGS Sections:" in lines


def test_the_sites_menus_search_the_tab_menu_the_breadcrumbs_and_the_footer_are_not_read():
    text = page(REGISTER)
    for furniture in ("Search Bar for CT.gov", "Provided by", "CT.gov Home", "For State Employees", "Connecticut's Official State Website"):
        assert furniture not in text
    assert text.splitlines()[0] == "Connecticut GED® Eligibility and Testing Information: Registration and Testing"


def test_a_paragraph_and_a_list_item_of_a_tab_are_kept_whole():
    lines = page(REGISTER).splitlines()
    assert any(l.startswith("All test-takers who are 21 years of age and older and a non-veteran must pay a $13 registration fee") for l in lines)
    assert "- Passport" in lines


SRC = {"id": "ct-csde-state-grants-regulations", "jurisdiction": "connecticut", "doc_type": "procedure", "format": "html",
       "citation": "Connecticut State Department of Education, Adult Education State Grants: Laws/Regulations",
       "title": "Adult Education State Grants: Laws/Regulations"}


def test_a_page_is_the_cited_page_when_it_opens_on_the_seed_title():
    states.check_identity(SRC, page(LAWS), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "Adult Education State Grants"}, page(LAWS), "html")


def test_a_page_prints_no_version_and_no_effective_date():
    assert states.source_version(page(LAWS), "procedure", "connecticut", "html") == ""
    assert states.effective_date(page(LAWS), "procedure", "connecticut") is None


def test_a_page_that_is_not_one_of_the_sections_task_pages_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="not a Department page"):
        page(b"<html><body><main><p>Not a task page.</p></main></body></html>")


def test_the_notes_say_how_a_page_was_read():
    notes = ingest.conversion_notes(SRC, "html", page(LAWS))
    assert "tab" in notes and "page title" in notes


# ---- the reader defect of corpus 1 issue #145: text set directly inside a list --------------------------------

def _loose_text_in_lists(raw: bytes) -> list[str]:
    def walk(n):
        yield n
        for c in n.children:
            if not isinstance(c, str):
                yield from walk(c)
    bad = []
    for n in walk(hr.parse(raw)):
        if n.tag in ("ul", "ol"):
            for c in n.children:
                if isinstance(c, str):
                    if c.strip():
                        bad.append(c.strip()[:50])
                elif c.tag not in ("li", "script", "template") and c.text().strip():
                    bad.append(c.text().strip()[:50])
    return bad


def test_the_scan_for_text_set_directly_inside_a_list_finds_it():
    assert _loose_text_in_lists(b"<html><body><ul><li>One.</li><b>Note:</b> loose text here.<li>Two.</li></ul></body></html>")
    assert not _loose_text_in_lists(b"<html><body><ul><li>One.</li><li>Two.</li></ul></body></html>")


def test_no_held_connecticut_page_sets_text_directly_inside_a_list():
    snaps = sorted((Path(__file__).resolve().parent.parent.parent / "_meta" / "snapshots").glob("ct-*.html"))
    assert snaps
    for snap in snaps:
        if snap.name.startswith("ct-title-ii-plan"):
            continue
        assert _loose_text_in_lists(snap.read_bytes()) == [], snap.name

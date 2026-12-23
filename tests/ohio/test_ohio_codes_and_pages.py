"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Ohio's sources outside the plan: the pages of
codes.ohio.gov (a Revised Code section, an Administrative Code rule) and the Department of Education and Workforce's own pages
(education.ohio.gov). PDFs and Word files are read by the shared readers. Fixtures in tests/fixtures/ohio/ are real bytes fetched on
2026-12-15 through the corpus Fetcher (the section 3313.902 page is the current version, whose address the page of the 7-1-2026
version prints as "View Current Version")."""
from pathlib import Path

import pytest

from corpus_toolkit import html_reader as hr
from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "ohio"
SECTION = (FIX / "codes-section-3301-80.html").read_bytes()
RULE = (FIX / "codes-rule-3301-41-01.html").read_bytes()
CURRENT = (FIX / "codes-section-3313-902.html").read_bytes()
GED = (FIX / "ode-applying-for-the-ged.html").read_bytes()
AWDP = (FIX / "ode-adult-workforce-diploma-program.html").read_bytes()


def codes(raw, doc_type):
    return states.to_text(raw, "html", doc_type, jurisdiction="ohio", host="codes.ohio.gov")


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="ohio", host="education.ohio.gov")


def test_a_section_is_its_heading_its_info_block_and_its_body_one_line_a_paragraph():
    lines = codes(SECTION, "statute").splitlines()
    assert lines[0] == "Section 3301.80 | Certificate of high school equivalence."
    assert "Effective: October 3, 2023" in lines
    assert "Latest Legislation: House Bill 33 - 135th General Assembly" in lines
    assert ("(D) The department, in consultation with the chancellor of higher education, shall adopt rules to administer "
            "this section and section 3301.81 of the Revised Code.") in lines


def test_the_sites_menus_search_forms_and_pdf_link_are_not_read():
    text = codes(SECTION, "statute")
    for furniture in ("Download Authenticated PDF", "Revised Code Keywords", "Available Versions of this Section", "Skip to main content"):
        assert furniture not in text


def test_a_rule_keeps_its_supplemental_information_after_its_text():
    lines = codes(RULE, "rule").splitlines()
    assert lines[0] == "Rule 3301-41-01 | Ohio certificate of high school equivalence."
    assert "Promulgated Under: 119.03" in lines
    assert "Authorized By: 3301.07, 3301.81, 3301.80" in lines
    assert "Five Year Review Date: 11/3/2027" in lines


def test_the_current_version_of_a_section_is_read_as_the_section_and_prints_its_effective_date_and_act():
    lines = codes(CURRENT, "statute").splitlines()
    assert lines[0] == "Section 3313.902 | Competency-based educational program."
    assert "Effective: October 9, 2026" in lines
    assert "Latest Legislation: House Bill 455 - 136th General Assembly" in lines


SEC_SRC = {"id": "oh-orc-3301-80", "jurisdiction": "ohio", "doc_type": "statute", "citation": "Ohio Revised Code section 3301.80",
           "title": "Certificate of high school equivalence."}


def test_a_section_page_is_the_cited_section_when_its_heading_has_the_number_and_the_title():
    states.check_identity(SEC_SRC, codes(SECTION, "statute"), "html")


def test_a_section_page_of_another_number_or_title_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="is not"):
        states.check_identity({**SEC_SRC, "citation": "Ohio Revised Code section 3301.81"}, codes(SECTION, "statute"), "html")
    with pytest.raises(ValueError, match="is not"):
        states.check_identity({**SEC_SRC, "title": "Another title."}, codes(SECTION, "statute"), "html")
    with pytest.raises(ValueError, match="is not"):
        states.check_identity({**SEC_SRC, "citation": "Ohio Revised Code section 3301.8"}, codes(SECTION, "statute"), "html")


def test_a_rule_page_is_the_cited_rule():
    src = {"id": "oh-oac-3301-41-01", "jurisdiction": "ohio", "doc_type": "rule",
           "citation": "Ohio Administrative Code rule 3301-41-01", "title": "Ohio certificate of high school equivalence."}
    states.check_identity(src, codes(RULE, "rule"), "html")
    with pytest.raises(ValueError, match="is not"):
        states.check_identity({**src, "citation": "Ohio Administrative Code rule 3301-41-02"}, codes(RULE, "rule"), "html")


def test_dates_are_not_taken_from_a_statute_and_a_rule_prints_none_the_shared_reader_would_take():
    assert states.effective_date(codes(SECTION, "statute"), "statute", "ohio") is None
    assert states.source_version(codes(SECTION, "statute"), "statute", "ohio", "html") == ""


# ---- the Department's pages ------------------------------------------------------------------------

def test_a_department_page_is_its_title_its_content_and_the_last_modified_line_and_nothing_around_them():
    lines = page(GED).splitlines()
    assert lines[0] == "Applying for the GED® Test"
    assert lines[-1] == "Last Modified: 12/10/2026 10:28:58 AM"
    assert "4. Once the Department receives the required forms, the test taker can log back into their GED® account to schedule their test, enter their voucher code, and pay." in lines
    text = "\n".join(lines)
    for furniture in ("Quick Links", "Latest News", "Skip to content", "Sign-up for Alerts"):
        assert furniture not in text


def test_text_set_between_blocks_of_a_department_page_is_kept():
    lines = page(AWDP).splitlines()
    assert lines[0] == "Adult Workforce Diploma Program"
    assert "AWDP Provider list by county" in lines
    assert any(l.startswith("Use the Adult Workforce Diploma Program Provider List to find a provider in your county.") for l in lines)


PAGE_SRC = {"id": "oh-ode-hse-applying-ged", "jurisdiction": "ohio", "doc_type": "procedure", "format": "html",
            "citation": "Ohio Department of Education and Workforce, Applying for the GED Test",
            "title": "Applying for the GED® Test"}


def test_a_department_page_is_the_cited_page_when_it_opens_on_the_seed_title():
    states.check_identity(PAGE_SRC, page(GED), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**PAGE_SRC, "title": "Adult Workforce Diploma Program"}, page(GED), "html")


def test_a_department_pages_version_is_its_last_modified_line_as_printed():
    assert states.source_version(page(GED), "procedure", "ohio", "html") == "Last Modified: 12/10/2026 10:28:58 AM"
    assert states.effective_date(page(GED), "procedure", "ohio") is None


def test_a_page_that_is_not_a_department_page_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="not a Department page"):
        page(SECTION)


def test_the_notes_say_how_each_kind_of_page_was_read():
    sec = ingest.conversion_notes({**SEC_SRC, "format": "html"}, "html", codes(SECTION, "statute"))
    assert "codes.ohio.gov" in sec and "Supplemental Information" in sec
    pg = ingest.conversion_notes(PAGE_SRC, "html", page(GED))
    assert "content block" in pg and "Last Modified" in pg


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


def test_no_held_ohio_page_sets_text_directly_inside_a_list():
    snaps = sorted((Path(__file__).resolve().parent.parent.parent / "_meta" / "snapshots").glob("oh-*.html"))
    assert snaps
    for snap in snaps:
        if snap.name.startswith("oh-title-ii-plan"):
            continue
        assert _loose_text_in_lists(snap.read_bytes()) == [], snap.name


# ---- a Department page whose content block has no heading and no Last Modified line (the adult diploma hub) --------------

HUB = (FIX / "ode-adult-options-hub.html").read_bytes()


def test_a_hub_page_with_no_heading_in_its_content_block_opens_on_the_title_the_page_gives_its_browser_tab():
    lines = page(HUB).splitlines()
    assert lines[0] == "Ohio Options for Adult Diploma and Ohio High School Equivalence"
    assert any(l.startswith("As of August 19, 2026, the latest census data shows that about 579,000 adults") for l in lines)
    assert "Aspire Transition to the Ohio Department of Education and Workforce" in lines
    assert "Quick Links" not in "\n".join(lines)


def test_the_hub_page_is_the_cited_page_and_prints_no_version():
    src = {**PAGE_SRC, "id": "oh-ode-adult-options-page", "title": "Ohio Options for Adult Diploma and Ohio High School Equivalence"}
    states.check_identity(src, page(HUB), "html")
    assert states.source_version(page(HUB), "procedure", "ohio", "html") == ""


def test_the_hubs_notes_say_the_title_is_the_pages_own_title_element():
    src = {**PAGE_SRC, "id": "oh-ode-adult-options-page", "title": "Ohio Options for Adult Diploma and Ohio High School Equivalence"}
    assert "title element" in ingest.conversion_notes(src, "html", page(HUB))


def test_a_page_with_neither_a_heading_nor_a_title_element_is_still_refused():
    with pytest.raises(ValueError, match="not a Department page"):
        page(b"<html><body><div id='main-content'><p>x</p></div></body></html>")

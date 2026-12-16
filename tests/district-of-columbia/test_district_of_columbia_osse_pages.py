"""Seam: src.states (to_text, check_identity, effective_date, notes) for a page of the Office of the State Superintendent of Education on osse.dc.gov. The
fixtures tests/fixtures/district-of-columbia/osse-*.html are the real pages fetched on 2026-12-16 UTC through the corpus Fetcher. A page prints the District's
menus, the agency's navigation and its footer around the page's own text, which is the page's `article`; its title is the `h1` with the id `page-title`."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "district-of-columbia"
WAIVER = (FIX / "osse-ged-age-waiver.html").read_bytes()
TESTS = (FIX / "osse-ged-tests.html").read_bytes()
CHECKLIST = (FIX / "osse-ged-registration-checklist.html").read_bytes()
HOST = "osse.dc.gov"
SRC = {"id": "dc-osse-ged-age-waiver", "jurisdiction": "district-of-columbia", "doc_type": "policy", "format": "html",
       "url": "https://osse.dc.gov/node/1164794", "title": "Updated GED Age Waiver Policy",
       "citation": "DC Office of the State Superintendent of Education, GED Program Office: Updated GED Age Waiver Policy (web page)"}


def page(raw, doc_type="policy"):
    return states.to_text(raw, "html", doc_type, jurisdiction="district-of-columbia", host=HOST)


def test_a_page_is_its_title_then_the_articles_paragraphs_lists_and_headings_in_the_order_printed():
    lines = page(WAIVER).splitlines()
    assert lines[0] == "Updated GED Age Waiver Policy"
    assert lines[1].startswith("Located in the Office of the State Superintendent of Education (OSSE), the District of Columbia General Education Development Program Office")
    assert "Effective Date" in lines
    assert "- A letter from the DC ReEngagement Center affirming the candidates’ eligibility to sit for the GED® tests;" in lines
    assert lines[-1].startswith("If you have questions, please contact OSSE’s GED® Program Office at (202) 274-7173")


def test_the_pages_related_links_and_attachment_list_are_not_the_pages_text():
    for raw in (WAIVER, TESTS, CHECKLIST):
        text = page(raw)
        for tail in ("Related Content:", "Related Services:", "Attachment(s):", "Contact TTY"):
            assert tail not in text


def test_the_districts_menus_and_footer_are_not_read():
    text = page(WAIVER)
    for chrome in ("DC Agency Top Menu", "Mayor Muriel Bowser", "Skip to main content", "Privacy and Security", "Terms and Conditions"):
        assert chrome not in text


def test_a_service_page_and_a_publication_page_are_read_the_same_way():
    assert page(TESTS, "procedure").splitlines()[:2] == ["The GED Tests", "Overview of GED Program Office"]
    lines = page(CHECKLIST, "procedure").splitlines()
    assert lines[:2] == ["GED Testing Registration Checklist", "(Last Updated April 3, 2024)"]
    assert "- Passport" in lines


def test_the_host_obscures_email_addresses_and_the_mirror_holds_what_the_bytes_print():
    assert "[email protected]" in page(WAIVER)


def test_no_effective_date_is_invented_the_shared_label_reader_reads_none_from_a_month_written_oct_with_a_full_stop():
    assert states.effective_date(page(WAIVER), "policy", "district-of-columbia") is None
    assert states.effective_date(page(TESTS, "procedure"), "procedure", "district-of-columbia") is None


def test_the_page_is_the_cited_instrument_when_its_title_is_the_seed_title_and_not_when_it_only_mentions_it():
    states.check_identity(SRC, page(WAIVER), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "GED Scoring Changes"}, page(WAIVER), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "title": "GED Age Waiver"}, page(WAIVER), "html")


def test_a_page_with_no_article_or_no_title_is_refused_not_read_as_empty():
    with pytest.raises(ValueError, match="article"):
        page(b"<html><body><h1 id='page-title'>A title</h1><p>Just a paragraph.</p></body></html>")
    with pytest.raises(ValueError, match="title"):
        page(b"<html><body><article><p>Just a paragraph.</p></article></body></html>")


def test_the_notes_say_what_was_read_and_what_was_not_and_name_the_districts_licence():
    notes = states.hook("district-of-columbia", "notes")(SRC, "html", page(WAIVER))
    assert "article" in notes and "Related" in notes and "Creative Commons Attribution 3.0" in notes


def test_a_pdf_served_from_osse_names_the_districts_licence_and_a_plan_node_does_not():
    extra = states.hook("district-of-columbia", "extra_notes")
    pdf = {**SRC, "id": "dc-osse-ogl-afe-1-20", "format": "pdf", "url": "https://osse.dc.gov/sites/default/files/dc/sites/osse/page_content/attachments/x.pdf"}
    assert "Creative Commons Attribution 3.0" in extra(pdf, "pdf", "text", None, None)
    assert "https://dc.gov/page/terms-and-conditions-use" in extra(pdf, "pdf", "text", None, None)
    plan = {**SRC, "doc_type": "title_ii_plan", "format": "html", "url": "https://wioaplans.dol.gov/node/585216"}
    assert "Creative Commons" not in extra(plan, "html", "text", None, None)

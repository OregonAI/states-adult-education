"""Seam: src.states (to_text, check_identity, notes) for the Adult Education Division's pages on hed.nm.gov (the Higher Education
Department's site). Fixtures in tests/fixtures/new-mexico/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "new-mexico"
HSE = (FIX / "hed-high-school-equivalency.html").read_bytes()
IET = (FIX / "hed-iet-career-pathways.html").read_bytes()


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="new-mexico", host="hed.nm.gov")


def test_a_division_page_is_its_heading_then_its_main_content_without_the_departments_menus_or_footer():
    lines = page(HSE).splitlines()
    assert lines[0] == "High School Equivalency (HSE)"
    assert "If you are 16 or 17 years old, your parent or legal guardian must complete an Underage Permission Form (UPF) and submit it to adult.education@hed.nm.gov." in lines
    assert "- You are 16 years of age or older." in lines
    joined = "\n".join(lines)
    assert "Loan Repayment" not in joined and "Privacy Policy" not in joined and "Website Design" not in joined


def test_every_paragraph_of_the_pathway_sections_is_kept_in_the_pages_own_order():
    joined = page(HSE)
    order = [joined.index(s) for s in ("About the GED® Test", "About the HiSET® Test", "About NEDP®", "What is Total Transcript?")]
    assert order == sorted(order)
    assert "You must pass all four subject tests with a score of 145 or higher to earn your HSE credential through the GED® pathway." in joined


def test_a_second_page_reads_the_same_way_and_prints_its_images_as_their_alt_text():
    lines = page(IET).splitlines()
    assert lines[0] == "Workforce Preparation & Career Pathways"
    assert "[Image: NM IET Logo]" in lines
    assert "For more information, contact Dené Shelton, Program Specialist, at (505) 538-5990 or dene.shelton@hed.nm.gov." in lines


def test_staff_names_the_page_prints_are_kept_as_published():
    assert "Dené Shelton" in page(IET)


def test_a_page_is_the_cited_one_when_its_heading_is_the_seed_entrys_identity_text():
    src = {"id": "nm-x", "jurisdiction": "new-mexico", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html",
           "identity_text": "High School Equivalency (HSE)"}
    states.check_identity(src, page(HSE), "html")
    with pytest.raises(ValueError, match="not the cited page"):
        states.check_identity({**src, "identity_text": "Workforce Preparation & Career Pathways"}, page(HSE), "html")


def test_a_page_with_no_main_content_is_refused_rather_than_read_as_the_whole_site():
    with pytest.raises(ValueError, match="no main content"):
        page(b"<html><body><h1>x</h1><p>menu</p></body></html>")


def test_the_notes_of_a_page_name_what_its_text_has_and_claim_no_link_targets():
    src = {"id": "nm-x", "jurisdiction": "new-mexico", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html"}
    notes = ingest.conversion_notes(src, "html", page(HSE))
    assert "link's target" not in notes and "[Image:" in notes and "Higher Education Department" in notes

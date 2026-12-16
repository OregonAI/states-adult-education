"""Seam: src.states (to_text, check_identity, notes) for Idaho's Idaho Code section pages (legislature.idaho.gov, one section a page)
and for the Division of Career Technical Education's adult education page (cte.idaho.gov, WordPress). Fixtures in
tests/fixtures/idaho/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "idaho"
S123 = (FIX / "idc-33-123.html").read_bytes()
S2202 = (FIX / "idc-33-2202.html").read_bytes()
GED = (FIX / "cte-ged.html").read_bytes()


def statute(raw):
    return states.to_text(raw, "html", "statute", jurisdiction="idaho", host="legislature.idaho.gov")


def sec_src(number, title):
    return {"id": "id-x", "jurisdiction": "idaho", "doc_type": "statute", "citation": f"Idaho Code section {number}",
            "title": f"{number}: {title}"}


def test_a_section_is_its_title_and_chapter_headings_then_the_section_then_its_history():
    lines = statute(S123).splitlines()
    assert lines[:3] == ["TITLE 33", "EDUCATION", "CHAPTER 1"]
    assert lines[3] == "STATE BOARD OF EDUCATION"
    assert lines[4].startswith("33-123. Education for inmates under jurisdiction of department of correction.")
    assert lines[-1].startswith("[33-123, added 1963")
    assert "Search" not in "\n".join(lines) and "Legislator" not in "\n".join(lines)


def test_a_section_is_the_cited_one_when_it_prints_the_number_and_the_title():
    states.check_identity(sec_src("33-123", "Education for inmates under jurisdiction of department of correction"), statute(S123), "html")
    states.check_identity(sec_src("33-2202", "State board for career technical education — powers and duties"), statute(S2202), "html")


def test_another_section_is_not_the_cited_one():
    with pytest.raises(ValueError, match="not Idaho Code section 33-123"):
        states.check_identity(sec_src("33-123", "Education for inmates under jurisdiction of department of correction"), statute(S2202), "html")


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="idaho", host="cte.idaho.gov")


def test_the_adult_education_page_is_its_heading_then_the_main_content_without_menus_or_footer():
    lines = page(GED).splitlines()
    assert lines[0] == "Earn Your High School Equivalency/GED"
    assert lines[1] == "What is the GED® test?"
    assert "Total cost: $120" in lines
    assert "- Qualify for jobs that require a high school diploma" in lines
    joined = "\n".join(lines)
    assert "Renew my Secondary Certification" not in joined and "Public Records Request" not in joined


def test_the_staff_names_the_page_prints_are_kept_as_published():
    assert "Christine Hagedorn Reilly" in page(GED).splitlines()


def test_a_page_is_the_cited_one_when_its_heading_is_the_seed_entrys_identity_text():
    src = {"id": "id-x", "jurisdiction": "idaho", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html",
           "identity_text": "Earn Your High School Equivalency/GED"}
    states.check_identity(src, page(GED), "html")
    with pytest.raises(ValueError, match="not the cited page"):
        states.check_identity({**src, "identity_text": "Manage an Adult Education Program"}, page(GED), "html")


def test_the_notes_of_a_page_name_what_its_text_has_and_claim_no_link_targets():
    from src import ingest
    src = {"id": "id-x", "jurisdiction": "idaho", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html"}
    notes = ingest.conversion_notes(src, "html", page(GED))
    assert "link's target" not in notes and "[Image:" in notes

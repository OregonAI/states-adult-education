"""Seam: src.states (to_text, check_identity, notes, extra_notes) for the Legislature's Online Sunshine section pages of the Florida
Statutes. Fixtures in tests/fixtures/florida/ are real bytes fetched on 2026-12-15 through the corpus Fetcher: s. 1004.93 (adult general
education, a whole section) and s. 1011.80 (funds for operation of workforce education programs, of which only the adult general
education subsections are held, as two cuts)."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "florida"
SEC_1004_93 = (FIX / "fs-1004-93.html").read_bytes()
SEC_1011_80 = (FIX / "fs-1011-80.html").read_bytes()
HOST = "www.leg.state.fl.us"


def text(raw, slice_=None):
    return states.to_text(raw, "html", "statute", jurisdiction="florida", slice_=slice_, host=HOST)


def test_a_section_is_its_heading_one_line_per_paragraph_and_the_history_note():
    lines = text(SEC_1004_93).splitlines()
    assert lines[0] == "1004.93 Adult general education.—"
    assert lines[1] == "(1)(a) The intent of this section is to encourage the provision of educational services that will enable adults to acquire:"
    assert lines[2] == "1. The basic skills necessary to attain basic and functional literacy."
    assert lines[-1].startswith("History.—")
    assert not any("Florida Senate" in l or "Select Year" in l for l in lines)


def test_a_section_cut_is_the_lines_from_the_first_marker_to_the_line_before_the_second():
    cut = text(SEC_1011_80, {"section_start": "(1) As used", "section_end_before": "(2) Any workforce"}).splitlines()
    assert cut[0].startswith("(1) As used in this section, the terms “workforce education”")
    assert cut[1] == "(a) Adult general education programs designed to improve the employability skills of the state’s workforce as defined in s. 1004.02(3)."
    assert cut[-1].startswith("(f) Apprenticeship and preapprenticeship programs")
    assert len(cut) == 7
    rest = text(SEC_1011_80, {"section_start": "(4) If a program for disabled adults", "section_end_before": "(6) State funding"}).splitlines()
    assert rest[0].startswith("(4) If a program for disabled adults pursuant to s. 1004.93")
    assert any(l.startswith("(b) The performance output measure for an adult general education course of study") for l in rest)
    assert not any(l.startswith("(6)") for l in rest)


def test_a_cut_whose_marker_is_not_printed_is_refused_not_guessed():
    with pytest.raises(ValueError, match="is not printed"):
        text(SEC_1011_80, {"section_start": "(99) Nothing", "section_end_before": "(2) Any workforce"})


SRC = {"id": "fl-fs-1004-93", "jurisdiction": "florida", "doc_type": "statute", "format": "html",
       "url": "https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&Search_String=&URL=1000-1099/1004/Sections/1004.93.html",
       "citation": "s. 1004.93, Florida Statutes (2026)", "title": "1004.93 Adult general education."}


def test_a_section_is_the_cited_one_when_it_prints_that_number_first_and_the_url_is_that_sections_page():
    states.check_identity(SRC, text(SEC_1004_93), "html")


def test_a_page_of_another_section_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="the url is not s. 1004.94"):
        states.check_identity({**SRC, "citation": "s. 1004.94, Florida Statutes (2026)"}, text(SEC_1004_93), "html")
    with pytest.raises(ValueError, match="is not s. 1004.94"):
        states.check_identity({**SRC, "citation": "s. 1004.94, Florida Statutes (2026)",
                               "url": SRC["url"].replace("1004.93", "1004.94")}, text(SEC_1004_93), "html")


def test_a_cut_is_the_cited_subsection_when_it_opens_on_it():
    cut_src = {**SRC, "id": "fl-fs-1011-80-1", "url": SRC["url"].replace("1004/Sections/1004.93", "1011/Sections/1011.80"),
               "citation": "s. 1011.80(1), Florida Statutes (2026)", "title": "1011.80(1)", "identity_text": "(1) As used in this section",
               "slice": {"section_start": "(1) As used", "section_end_before": "(2) Any workforce"}}
    states.check_identity(cut_src, text(SEC_1011_80, cut_src["slice"]), "html")
    with pytest.raises(ValueError, match="does not open on"):
        states.check_identity({**cut_src, "citation": "s. 1011.80(4), Florida Statutes (2026)"}, text(SEC_1011_80, cut_src["slice"]), "html")


def test_no_statute_gets_an_effective_date_and_the_notes_name_the_site_and_the_edition():
    assert states.effective_date("(1) text", "statute", "florida") is None
    assert "Online Sunshine" in states.hook("florida", "notes")(SRC, "html", "")
    sliced = {**SRC, "slice": {"section_start": "(1) As used", "section_end_before": "(2) Any workforce"}}
    assert "part of the section" in states.hook("florida", "extra_notes")(sliced, "html", "", None, "")


def test_a_part_of_a_section_does_not_claim_the_heading_or_the_history_note_it_does_not_hold():
    sliced = {**SRC, "slice": {"section_start": "(1) As used", "section_end_before": "(2) Any workforce"}}
    held = text(SEC_1011_80, sliced["slice"])
    assert not held.startswith("1011.80") and "History.—" not in held
    note = states.hook("florida", "notes")(sliced, "html", "")
    assert "the heading" not in note and "history note" not in note
    whole = states.hook("florida", "notes")(SRC, "html", "")
    assert "the heading" in whole and "history note" in whole

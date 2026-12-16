"""Seam: src.states (to_text, check_identity, effective_date, notes) for the Texas Workforce Commission's own PDFs of its rules and of the Labor Code.
The PDFs are the committed snapshots (the bytes fetched on 2026-12-16 UTC): rule chapter 800 (General Administration), of which only section 800.68
(Adult Education and Literacy) is in scope, and chapter 805 (Adult Education and Literacy)."""
from pathlib import Path

import pytest

from src import states

SNAP = Path(__file__).resolve().parent.parent.parent / "_meta" / "snapshots"
CH800 = (SNAP / "tx-twc-rule-800-68.pdf").read_bytes()
CH805 = (SNAP / "tx-twc-rule-805.pdf").read_bytes()
SLICE = {"section_start": "§800.68. Adult Education and Literacy.\n(a) AEL funds available to the Commission to provide services under the federal Adult",
         "section_end_before": "Return to Table of Contents\n§800.71. General Deobligation and Reallocation Provisions."}


def section(slice_=SLICE):
    return states.to_text(CH800, "pdf", "rule", jurisdiction="texas", slice_=slice_, host="www.twc.texas.gov")


def test_a_section_is_cut_from_the_chapter_pdf_at_its_heading_in_the_body_not_at_its_row_in_the_contents():
    lines = section().splitlines()
    assert lines[0].strip() == "§800.68. Adult Education and Literacy."
    assert lines[1].strip() == ""
    assert lines[2].lstrip().startswith("(a) AEL funds available to the Commission to provide services under the federal Adult")


def test_the_section_ends_with_its_history_and_nothing_of_the_next_section():
    text = section()
    assert text.rstrip().endswith("amended to be effective November 30, 2026, 51 TexReg 8356.")
    assert "§800.71" not in text and "Return to Table of Contents" not in text.splitlines()[-1]


def test_a_marker_the_pdf_does_not_print_refuses_the_cut():
    with pytest.raises(ValueError, match="not printed"):
        section({**SLICE, "section_start": "§800.99. Not a section."})


def test_the_cut_is_the_cited_section_and_a_neighbouring_section_is_not():
    src = {"id": "tx-twc-rule-800-68", "jurisdiction": "texas", "doc_type": "rule", "format": "pdf", "title": "40 TAC section 800.68, Adult Education and Literacy",
           "identity_text": "§800.68. Adult Education and Literacy.", "citation": "40 Tex. Admin. Code section 800.68"}
    states.check_identity(src, section(), "pdf")
    other = section({"section_start": "§800.79. Voluntary Deobligation of AEL Funds.\nTo request a voluntary deobligation of funds allocated to the workforce area, an AEL",
                     "section_end_before": "Return to Table of Contents\n§800.80. Reallocation of AEL Funds."})
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(src, other, "pdf")


def test_a_single_sections_date_is_the_newest_effective_date_its_history_prints_and_a_chapter_has_none():
    assert states.effective_date(section(), "rule", "texas") == "2026-11-30"
    chapter = states.to_text(CH805, "pdf", "rule", jurisdiction="texas", host="www.twc.texas.gov")
    assert chapter.lstrip().startswith("CHAPTER 805. ADULT EDUCATION AND LITERACY")
    assert states.effective_date(chapter, "rule", "texas") is None


def test_the_notes_for_a_cut_name_the_chapter_and_the_section():
    src = {"id": "tx-twc-rule-800-68", "doc_type": "rule", "jurisdiction": "texas", "slice": SLICE}
    note = states.hook("texas", "notes")(src, "pdf", section())
    assert "chapter 800" in note and "800.68" in note


def test_the_notes_for_each_cut_name_that_entrys_own_section_not_800_68():
    for sec, start in (("800.78", "§800.78. Deobligation of AEL Funds.\n(a) The Commission may deobligate"),
                       ("800.79", "§800.79. Voluntary Deobligation of AEL Funds.\nTo request"),
                       ("800.80", "§800.80. Reallocation of AEL Funds.\n(a) For an AEL")):
        src = {"id": "tx-twc-rule-" + sec.replace(".", "-"), "doc_type": "rule", "jurisdiction": "texas", "slice": {"section_start": start}}
        note = states.hook("texas", "notes")(src, "pdf", "")
        assert f"section {sec}" in note and "800.68" not in note


def test_the_ael_fund_sections_that_follow_the_general_deobligation_rules_are_each_cut_whole():
    for start, first, end, last in (
            ("§800.78. Deobligation of AEL Funds.\n(a) The Commission may deobligate funds from an AEL grant recipient during the",
             "§800.78. Deobligation of AEL Funds.", "Return to Table of Contents\n§800.79. Voluntary Deobligation of AEL Funds.", "47 TexReg 7747"),
            ("§800.80. Reallocation of AEL Funds.\n(a) For an AEL grant recipient to be eligible to receive deobligated AEL funds, the",
             "§800.80. Reallocation of AEL Funds.", "Return to Table of Contents\nSUBCHAPTER C. SAVINGS INCENTIVE PROGRAM FOR STATE AGENCIES", "47 TexReg 7747")):
        text = section({"section_start": start, "section_end_before": end})
        assert text.splitlines()[0].strip() == first
        assert text.rstrip().endswith(last)
        assert states.effective_date(text, "rule", "texas") == "2022-11-24"

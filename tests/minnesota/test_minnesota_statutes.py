"""Seam: src.states (to_text, check_identity, source_version, notes) for sections of Minnesota Statutes chapter 124D, which the Revisor
of Statutes serves as one page for the whole chapter (`/statutes/cite/124D/full`, 745 KB): each seed entry is one section cut from it.
The snapshots are the committed ones (_meta/snapshots/mn-stat-124d-*.html), the Revisor's bytes fetched on 2026-12-15 through the
corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

SNAP = Path(__file__).resolve().parent.parent.parent / "_meta" / "snapshots"
ABE = (SNAP / "mn-stat-124d-52.html").read_bytes()
HSE = (SNAP / "mn-stat-124d-549.html").read_bytes()
S52 = {"section_start": "124D.52 ADULT BASIC EDUCATION.", "section_end_before": "124D.521 "}
S549 = {"section_start": "124D.549 COMMISSIONER-SELECTED HIGH SCHOOL EQUIVALENCY TEST.", "section_end_before": "124D.55 "}


def section(raw, sl):
    return states.to_text(raw, "html", "statute", jurisdiction="minnesota", slice_=sl, host="www.revisor.mn.gov")


def src(number, title, sl):
    return {"id": "mn-x", "jurisdiction": "minnesota", "doc_type": "statute", "citation": f"Minn. Stat. {number}",
            "title": f"{number} {title}", "identity_text": f"{number} {title}", "slice": sl}


def test_a_section_is_the_editions_heading_the_chapters_heading_then_the_section_one_line_a_paragraph():
    lines = section(HSE, S549).splitlines()
    assert lines[:3] == ["2026 Minnesota Statutes", "CHAPTER 124D. EDUCATION PROGRAMS",
                         "124D.549 COMMISSIONER-SELECTED HIGH SCHOOL EQUIVALENCY TEST."]
    assert lines[3].startswith("The commissioner, in consultation with adult basic education stakeholders, must select a high school equivalency test.")
    assert lines[-1].startswith("History: Ex1959 c 71 art 2 s 16;")


def test_the_next_section_does_not_follow_the_cut_and_the_chapters_table_of_sections_is_not_read():
    text = section(HSE, S549)
    assert "124D.55 COMMISSIONER" not in text and "Table of Sections" not in text


def test_a_long_section_keeps_its_subdivisions_as_the_page_prints_them():
    lines = section(ABE, S52).splitlines()
    assert lines[2] == "124D.52 ADULT BASIC EDUCATION."
    assert any(l.startswith("Subdivision 1. Program requirements. (a) An adult basic education program is a day or evening program") for l in lines)
    assert "124D.521" not in "\n".join(lines[3:])


def test_a_section_is_the_cited_one_when_its_heading_is_the_entrys_identity_text_and_begins_with_the_number():
    states.check_identity(src("124D.549", "COMMISSIONER-SELECTED HIGH SCHOOL EQUIVALENCY TEST.", S549), section(HSE, S549), "html")


def test_another_section_is_not_the_cited_one():
    with pytest.raises(ValueError, match="not the cited instrument"):
        states.check_identity(src("124D.52", "ADULT BASIC EDUCATION.", S52), section(HSE, S549), "html")


def test_the_version_is_the_edition_as_the_page_prints_it_and_no_effective_date_is_invented():
    text = section(HSE, S549)
    assert states.source_version(text, "statute", "minnesota", "html") == "2026 Minnesota Statutes"
    assert states.effective_date(text, "statute", "minnesota") is None


def test_a_slice_that_is_not_printed_once_at_the_start_of_a_line_is_refused():
    with pytest.raises(ValueError, match="begins 0 lines"):
        section(HSE, {**S549, "section_start": "124D.999 NO SUCH SECTION."})
    with pytest.raises(ValueError, match="does not begin a line"):
        section(HSE, {**S549, "section_end_before": "124D.9999 "})


def test_the_notes_say_the_revisors_section_permalink_is_not_read():
    from src import ingest
    src = {"id": "mn-x", "jurisdiction": "minnesota", "doc_type": "statute", "citation": "Minn. Stat. 124D.51", "title": "t", "format": "html"}
    assert "permalink" in ingest.conversion_notes(src, "html", "x")

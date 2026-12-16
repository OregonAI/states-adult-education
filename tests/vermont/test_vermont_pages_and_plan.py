"""Seam: the Vermont state module's hooks (src/states/vermont.py), through the dispatch the ingester uses (src.states.to_text, check_identity, source_version): a section of the
Legislature's Vermont Statutes Online read from its main block, the version of the Agency's manual, and the Title II nodes of the plan through the shared reader."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "vermont"
LEG = "legislature.vermont.gov"


def statute():
    return states.to_text((FIX / "statute-16-vsa-945.html").read_bytes(), "html", "statute", jurisdiction="vermont", host=LEG)


def test_a_statute_section_is_its_headings_its_cite_and_its_subsections():
    lines = statute().splitlines()
    assert lines[:5] == ["The Vermont Statutes Online", "Title 16 : Education", "Chapter 023 : Courses of Study",
                         "Subchapter 002 : Flexible Pathways to Secondary School Completion", "(Cite as: 16 V.S.A. § 945)"]
    assert lines[5] == "- § 945. Adult education and secondary credential program"
    assert lines[6].startswith("(a) The Secretary shall maintain an Adult Diploma Program (ADP)")
    assert lines[-1].startswith("(d) The diagnostic portion of the Program") and lines[-1].endswith("eff. July 1, 2024.)")


def test_the_pages_chrome_is_not_read_the_breadcrumb_the_print_button_the_sidebar_and_the_footer():
    text = statute()
    for chrome in ("Print", "Statutes ›", "Vermont Statutes at Lexis/Nexis", "Copyright 2026", "Skip to content", "Acts Affecting VSA Sections"):
        assert chrome not in text


def test_the_unofficial_copy_note_the_site_prints_is_not_part_of_the_statute():
    assert "unofficial copy" not in statute()


def test_a_page_with_no_main_block_is_refused():
    with pytest.raises(ValueError, match="main-content"):
        states.to_text(b"<html><body><p>not a statute page</p></body></html>", "html", "statute", jurisdiction="vermont", host=LEG)


def test_the_manual_names_its_revision_in_the_footer_of_each_page():
    text = "AEL ADP Pilot Policy Manual                              Page 2 of 42\n (Revised: March 13, 2026)\n"
    assert states.source_version(text, "procedure", "vermont", "pdf") == "Revised March 13, 2026"
    assert states.source_version("a PDF that prints no revision", "procedure", "vermont", "pdf") == ""


def test_the_manual_gets_no_effective_date_from_its_issue_date_or_change_log():
    assert states.effective_date("Issued by the Vermont Agency of Education\nMarch 13, 2026\nEffective: July 1, 2025", "procedure", "vermont") is None


def test_a_title_ii_node_of_a_modified_plan_is_read_by_the_shared_reader():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="vermont", host="wioaplans.dol.gov")
    first, label, heading = text.splitlines()[:3]
    assert first.startswith("Vermont PYs 2026-2027 (Mod) - ") and heading.startswith("c. Corrections Education")
    assert states.source_version(text, "title_ii_plan", "vermont", "html") == "PYs 2026-2027 (Mod)"


def test_the_identity_check_wants_the_plan_name_and_the_items_heading():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="vermont", host="wioaplans.dol.gov")
    src = {"id": "vt-title-ii-plan-c", "doc_type": "title_ii_plan", "jurisdiction": "vermont", "format": "html",
           "identity_text": "Vermont PYs 2026-2027 (Mod)", "title": text.splitlines()[2]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "identity_text": "Maine PYs 2026-2027 (Mod)"}, text, "html")


def test_a_merged_forms_document_checks_one_title_line_per_node():
    nodes = [(FIX / f"portal-title-ii-{n}.html").read_bytes() for n in ("certifications", "representative", "section-427-pointer")]
    raw = b"".join(f"<!-- vt-node: https://wioaplans.dol.gov/node/{i} -->\n".encode() + b + b"\n" for i, b in enumerate(nodes))
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="vermont", host="wioaplans.dol.gov")
    src = {"id": "vt-title-ii-plan-forms", "doc_type": "title_ii_plan", "jurisdiction": "vermont", "format": "html",
           "identity_text": "Vermont PYs 2026-2027 (Mod)", "title": "forms", "bundle_urls": ["a", "b"]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "bundle_urls": ["a"]}, text, "html")

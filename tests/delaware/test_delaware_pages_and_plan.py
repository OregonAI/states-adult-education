"""Seam: the Delaware state module's hooks (src/states/delaware.py), through the dispatch the ingester uses (src.states.to_text, check_identity, source_version): a chapter of the Delaware
Code Online read from its title block and its code body, and the Title II nodes of the plan through the shared reader."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "delaware"
HOST = "delcode.delaware.gov"


def chapter():
    return states.to_text((FIX / "code-title-14-chapter-24.html").read_bytes(), "html", "statute", jurisdiction="delaware", host=HOST)


def test_a_chapter_is_its_title_block_then_each_section_with_its_history():
    lines = chapter().splitlines()
    assert lines[:4] == ["TITLE 14", "Education", "Free Public Schools", "CHAPTER 24. Prison Educational Unit"]
    assert lines[4] == "§ 2400. Purpose."
    assert lines[5] == "The Secretary of Education will maintain a Prison Education Program which will provide educational services for the Department of Correction."
    assert "§ 2411. Trained correctional officers." in lines
    assert lines[-1] == "79 Del. Laws, c. 251, § 1;"      # the last section's history: the session law that enacted it


def test_the_chapters_navigation_the_section_list_and_the_site_chrome_are_not_read():
    text = chapter()
    for chrome in ("Authenticated PDF", "Toggle navigation", "Municipal Charters", "Delaware General Assembly", "Twitter", "srch-term"):
        assert chrome not in text
    assert text.count("§ 2400") == 1       # the list of section links above the title block is not read


def test_a_page_with_no_code_body_is_refused():
    with pytest.raises(ValueError, match="CodeBody"):
        states.to_text(b"<html><body><p>not a code page</p></body></html>", "html", "statute", jurisdiction="delaware", host=HOST)


def test_a_chapter_gets_no_effective_date_and_no_version():
    assert states.effective_date(chapter(), "statute", "delaware") is None
    assert states.source_version(chapter(), "statute", "delaware", "html") == ""


def test_a_title_ii_node_of_a_modified_plan_is_read_by_the_shared_reader():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="delaware", host="wioaplans.dol.gov")
    first, label, heading = text.splitlines()[:3]
    assert first.startswith("Delaware PYs 2026-2027 (Mod) - ") and heading.startswith("c. Corrections Education")
    assert states.source_version(text, "title_ii_plan", "delaware", "html") == "PYs 2026-2027 (Mod)"


def test_the_identity_check_wants_the_plan_name_and_the_items_heading():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="delaware", host="wioaplans.dol.gov")
    src = {"id": "de-title-ii-plan-c", "doc_type": "title_ii_plan", "jurisdiction": "delaware", "format": "html",
           "identity_text": "Delaware PYs 2026-2027 (Mod)", "title": text.splitlines()[2]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "identity_text": "Maine PYs 2026-2027 (Mod)"}, text, "html")


def test_a_merged_forms_document_checks_one_title_line_per_node():
    nodes = [(FIX / f"portal-title-ii-{n}.html").read_bytes() for n in ("certifications", "representative", "section-427-pointer")]
    raw = b"".join(f"<!-- de-node: https://wioaplans.dol.gov/node/{i} -->\n".encode() + b + b"\n" for i, b in enumerate(nodes))
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="delaware", host="wioaplans.dol.gov")
    src = {"id": "de-title-ii-plan-forms", "doc_type": "title_ii_plan", "jurisdiction": "delaware", "format": "html",
           "identity_text": "Delaware PYs 2026-2027 (Mod)", "title": "forms", "bundle_urls": ["a", "b"]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "bundle_urls": ["a"]}, text, "html")

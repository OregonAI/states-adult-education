"""Seam: the New Hampshire state module's hooks (src/states/new-hampshire.py), through the dispatch the ingester uses (src.states.to_text, check_identity): the General Court's
statute pages and its Word-exported rule chapter read from their body, and the Title II nodes of the plan through the shared reader."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "new-hampshire"
GC = "gc.nh.gov"


def read(name, doc_type, host=GC):
    return states.to_text((FIX / name).read_bytes(), "html", doc_type, jurisdiction="new-hampshire", host=host)


def test_a_statute_page_is_its_headings_its_section_and_its_source_note():
    lines = read("rsa-186-62.html", "statute").splitlines()
    assert lines[:6] == ["TITLE XV", "EDUCATION", "CHAPTER 186", "THE STATE SCHOOL ORGANIZATION", "Adult Education", "Section 186:62"]
    assert lines[6] == "186:62 Establishment of Other Adult Education Programs. –"
    assert lines[-1].startswith("Source. 1975, 363:1.") and lines[-1].endswith("eff. Aug. 24, 2018.")
    assert any(l.startswith("I. The state board of education shall promote and encourage other programs of adult and continuing education.") for l in lines)


def test_the_www_host_of_the_same_site_reads_the_same_way():
    assert read("rsa-186-62.html", "statute", "www.gc.nh.gov") == read("rsa-186-62.html", "statute")


def test_a_rule_chapter_is_read_from_the_word_export_without_its_document_properties():
    text = read("rule-ed-700.html", "rule")
    lines = text.splitlines()
    assert lines[0] == "CHAPTER Ed 700 ADULT HIGH SCHOOL, BASIC EDUCATION PROGRAM AND HIGH SCHOOL EQUIVALENCY PROGRAM"
    assert "PART Ed 704 HIGH SCHOOL EQUIVALENCY PROGRAM" in lines or any(l.startswith("PART Ed 704") for l in lines)
    assert "Danielle" not in text and "camera ready" not in text           # the document properties Word writes into the head
    assert "RULE NUMBER | STATUTE IMPLEMENTED" in lines and "Ed 704 | RSA 186:61" in lines


def test_a_page_with_no_body_is_refused():
    with pytest.raises(ValueError, match="body"):
        states.to_text(b"<html><head><title>x</title></head></html>", "html", "statute", jurisdiction="new-hampshire", host=GC)


def test_a_title_ii_node_of_a_modified_plan_is_read_by_the_shared_reader():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="new-hampshire", host="wioaplans.dol.gov")
    first, label, heading = text.splitlines()[:3]
    assert first.startswith("New Hampshire PYs 2026-2027 (Mod) - ") and heading.startswith("c. Corrections Education")
    assert states.source_version(text, "title_ii_plan", "new-hampshire", "html") == "PYs 2026-2027 (Mod)"


def test_the_identity_check_wants_the_plan_name_and_the_items_heading():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="new-hampshire", host="wioaplans.dol.gov")
    heading = text.splitlines()[2]
    src = {"id": "nh-title-ii-plan-c", "doc_type": "title_ii_plan", "jurisdiction": "new-hampshire", "format": "html",
           "identity_text": "New Hampshire PYs 2026-2027 (Mod)", "title": heading}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "identity_text": "Maine PYs 2026-2027 (Mod)"}, text, "html")


def test_a_merged_forms_document_checks_one_title_line_per_node():
    nodes = [(FIX / f"portal-title-ii-{n}.html").read_bytes() for n in ("certifications", "representative", "section-427-pointer")]
    raw = b"".join(f"<!-- nh-node: https://wioaplans.dol.gov/node/{i} -->\n".encode() + b + b"\n" for i, b in enumerate(nodes))
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="new-hampshire", host="wioaplans.dol.gov")
    src = {"id": "nh-title-ii-plan-forms", "doc_type": "title_ii_plan", "jurisdiction": "new-hampshire", "format": "html",
           "identity_text": "New Hampshire PYs 2026-2027 (Mod)", "title": "forms", "bundle_urls": ["a", "b"]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "bundle_urls": ["a"]}, text, "html")


def test_a_statute_or_rule_page_gets_no_effective_date_from_its_history_notes():
    text = read("rule-ed-700.html", "rule")
    assert states.effective_date(text, "rule", "new-hampshire") is None

"""Seam: the Rhode Island state module's hooks (src/states/rhode-island.py), through the dispatch the ingester uses (src.states.to_text, check_identity, source_version): a section of the
General Laws on the General Assembly's server read from its body, and the Title II nodes of the plan through the shared reader."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "rhode-island"
HOST = "webserver.rilegislature.gov"


def section(name):
    return states.to_text((FIX / name).read_bytes(), "html", "statute", jurisdiction="rhode-island", host=HOST)


def test_a_section_is_its_headings_its_cite_its_text_and_its_history():
    lines = section("gen-laws-16-63-18.html").splitlines()
    assert lines[:6] == ["Title 16", "Education", "Chapter 63", "Adult Education [See Title 16 Chapter 97 — The Rhode Island Board of Education Act]",
                         "R.I. Gen. Laws § 16-63-18", "§ 16-63-18. High school equivalency testing."]
    assert lines[-2:] == ["History of Section.", "P.L. 2014, ch. 412, § 1; P.L. 2014, ch. 441, § 1."]
    assert "(3) Such other criteria that meet the needs of the test takers." in lines


def test_the_sections_xml_namespace_attributes_and_empty_head_are_not_text():
    text = section("gen-laws-16-63-6.html")
    assert "lexisnexis" not in text and "xmlns" not in text


def test_a_page_with_no_body_is_refused():
    with pytest.raises(ValueError, match="body"):
        states.to_text(b"<html><head></head></html>", "html", "statute", jurisdiction="rhode-island", host=HOST)


def test_a_section_gets_no_effective_date_and_no_version():
    text = section("gen-laws-16-63-6.html")
    assert states.effective_date(text, "statute", "rhode-island") is None
    assert states.source_version(text, "statute", "rhode-island", "html") == ""


def test_a_title_ii_node_of_a_2024_plan_is_read_by_the_shared_reader():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="rhode-island", host="wioaplans.dol.gov")
    first, heading = text.splitlines()[:2]
    assert first.startswith("Rhode Island PYs 2024-2027 - ") and heading.startswith("c. Corrections Education")
    assert states.source_version(text, "title_ii_plan", "rhode-island", "html") == "PYs 2024-2027"


def test_the_identity_check_wants_the_plan_name_and_the_items_heading():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="rhode-island", host="wioaplans.dol.gov")
    src = {"id": "ri-title-ii-plan-c", "doc_type": "title_ii_plan", "jurisdiction": "rhode-island", "format": "html",
           "identity_text": "Rhode Island PYs 2024-2027", "title": text.splitlines()[1]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "identity_text": "Maine PYs 2024-2027"}, text, "html")


def test_a_merged_forms_document_checks_one_title_line_per_node():
    nodes = [(FIX / f"portal-title-ii-{n}.html").read_bytes() for n in ("certifications", "representative", "section-427-q4")]
    raw = b"".join(f"<!-- ri-node: https://wioaplans.dol.gov/node/{i} -->\n".encode() + b + b"\n" for i, b in enumerate(nodes))
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="rhode-island", host="wioaplans.dol.gov")
    src = {"id": "ri-title-ii-plan-forms", "doc_type": "title_ii_plan", "jurisdiction": "rhode-island", "format": "html",
           "identity_text": "Rhode Island PYs 2024-2027", "title": "forms", "bundle_urls": ["a", "b"]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "bundle_urls": ["a"]}, text, "html")

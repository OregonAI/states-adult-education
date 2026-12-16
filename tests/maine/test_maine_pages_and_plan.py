"""Seam: the Maine state module's hooks (src/states/maine.py), through the dispatch the ingester uses (src.states.to_text, check_identity): the Department of Education's
adult education pages read from their `maincontent2` block, and the Title II nodes of the plan through the shared reader."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "maine"
PAGE_HOST = "www.maine.gov"


def page(name):
    return states.to_text((FIX / name).read_bytes(), "html", "policy", jurisdiction="maine", host=PAGE_HOST)


def test_a_page_is_its_heading_its_kicker_and_the_blocks_of_the_body():
    lines = page("hse-page.html").splitlines()
    assert lines[:2] == ["High School Completion/HiSET™", "Adult Education"]
    assert any(l.endswith("HiSET™ replaces the GED in Maine.") for l in lines)
    assert "- Social Studies" in lines


def test_the_site_chrome_the_section_menu_and_the_back_to_top_link_are_not_read():
    text = page("hse-page.html")
    for chrome in ("Back to top", "Maine Jobs & Recovery", "Contact Maine Department of Education", "A-Z Site Index", "Site Policies"):
        assert chrome not in text


def test_an_image_prints_as_its_alternative_text():
    assert "[Image: HiSET]" in page("hse-page.html").splitlines()


def test_a_page_without_the_main_block_is_refused():
    with pytest.raises(ValueError, match="maincontent2"):
        states.to_text(b"<html><body><p>not a page of the site</p></body></html>", "html", "policy", jurisdiction="maine", host=PAGE_HOST)


def test_a_second_page_reads_the_same_way():
    lines = page("grants-page.html").splitlines()
    assert lines[0] == "Grants & Subsidy"
    assert "State-Funded Grants and Programs" in lines


def test_a_title_ii_node_is_read_by_the_shared_reader():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="maine", host="wioaplans.dol.gov")
    first, heading = text.splitlines()[:2]
    assert first.startswith("Maine PYs 2024-2027 - ") and heading == "c. Corrections Education and other Education of Institutionalized Individuals"
    assert states.source_version(text, "title_ii_plan", "maine", "html") == "PYs 2024-2027"


def test_the_identity_check_wants_the_plan_name_and_the_items_heading():
    raw = (FIX / "portal-title-ii-corrections.html").read_bytes()
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="maine", host="wioaplans.dol.gov")
    src = {"id": "me-title-ii-plan-c", "doc_type": "title_ii_plan", "jurisdiction": "maine", "format": "html", "identity_text": "Maine PYs 2024-2027",
           "title": "c. Corrections Education and other Education of Institutionalized Individuals"}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "identity_text": "Vermont PYs 2024-2027"}, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "title": "d. Integrated English Literacy and Civics Education Program"}, text, "html")


def test_a_merged_forms_document_checks_one_title_line_per_node():
    nodes = [(FIX / f"portal-title-ii-{n}.html").read_bytes() for n in ("certifications", "representative", "section-427-q4")]
    marker = "me-node"
    raw = b"".join(f"<!-- {marker}: https://wioaplans.dol.gov/node/{i} -->\n".encode() + b + b"\n" for i, b in enumerate(nodes))
    text = states.to_text(raw, "html", "title_ii_plan", jurisdiction="maine", host="wioaplans.dol.gov")
    src = {"id": "me-title-ii-plan-forms", "doc_type": "title_ii_plan", "jurisdiction": "maine", "format": "html", "identity_text": "Maine PYs 2024-2027",
           "title": "forms", "bundle_urls": ["a", "b"]}
    states.check_identity(src, text, "html")
    with pytest.raises(ValueError, match="not the cited block"):
        states.check_identity({**src, "bundle_urls": ["a"]}, text, "html")


def test_a_rule_prints_its_history_so_no_single_effective_date_is_taken():
    text = "Chapter 230: X\n\nEFFECTIVE DATE:\n\nJune 21, 1979 (EMERGENCY)\n\nAMENDED:\n\nApril 5, 2017 – filing 2017-056\n"
    assert states.effective_date(text, "rule", "maine") is None

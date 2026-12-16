"""Seam: src.states (to_text, check_identity, effective_date, notes) for a regulation of Title 13, Chapter 3 (adult education and literacy) of the
Kentucky Administrative Regulations as the Legislative Research Commission prints it. The fixtures tests/fixtures/kentucky/kar-13-3-*.html are the real
pages fetched on 2026-12-15 through the corpus Fetcher. A page prints the current text and, hidden, the text as it appeared before it was
engrossed, with the changes marked; only the current text is the regulation."""
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "kentucky"
ELIGIBILITY = (FIX / "kar-13-3-050.html").read_bytes()
INSTRUCTION = (FIX / "kar-13-3-020.html").read_bytes()
HOST = "apps.legislature.ky.gov"
SRC = {"id": "ky-kar-13-3-050", "jurisdiction": "kentucky", "doc_type": "rule", "format": "html", "citation": "13 KAR 3:050",
       "url": "https://apps.legislature.ky.gov/law/kar/titles/013/003/050/", "title": "13 KAR 3:050 GED® eligibility requirements.",
       "identity_text": "GED\u00ae eligibility requirements."}


def rule(raw):
    return states.to_text(raw, "html", "rule", jurisdiction="kentucky", host=HOST)


def test_a_regulation_is_its_heading_its_text_its_history_and_the_filing_lines_in_the_order_printed():
    lines = rule(ELIGIBILITY).splitlines()
    assert lines[0] == "13 KAR 3:050.GED® eligibility requirements."
    assert "Has reached his or her 17th birthday;" in lines
    assert any(l.startswith("HISTORY: (28 Ky.R. 1276;") for l in lines)
    assert lines[-2] == "FILED WITH LRC: December 13, 2022"
    assert lines[-1].startswith("CONTACT PERSON:")


def test_the_hidden_text_before_engrossment_is_not_the_regulation():
    text = rule(ELIGIBILITY)
    assert text.count("Eligibility Requirements.") == 1
    inst = rule(INSTRUCTION)
    assert "Skills U" not in inst
    assert "Kentucky Adult Education instructional program" in inst


def test_the_pages_menus_download_links_and_expiration_line_are_not_read():
    text = rule(ELIGIBILITY)
    for furniture in ("Public Bill Room", "Download PDF", "ALTERNATE VIEW", "7-Year Expiration"):
        assert furniture not in text


def test_a_regulation_page_is_the_cited_regulation_by_its_first_line():
    states.check_identity(SRC, rule(ELIGIBILITY), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "citation": "13 KAR 3:05"}, rule(ELIGIBILITY), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(SRC, rule(INSTRUCTION), "html")


def test_the_effective_date_is_the_newest_date_the_history_prints_after_eff_or_a_technical_amendment():
    assert states.effective_date(rule(ELIGIBILITY), "rule", "kentucky") == "2023-04-04"
    assert states.effective_date(rule(INSTRUCTION), "rule", "kentucky") == "2022-11-10"


def test_a_page_that_prints_no_current_regulation_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="no current regulation"):
        rule(b"<html><body><main><p>Title 013 Chapter 003</p></main></body></html>")


def test_the_notes_say_how_the_page_was_read():
    notes = ingest.conversion_notes({**SRC}, "html", rule(ELIGIBILITY))
    assert "Legislative Research Commission" in notes and "before it was engrossed" in notes


def test_a_technically_amended_regulation_opens_on_its_amendment_line_and_is_still_the_cited_regulation():
    src = {**SRC, "id": "ky-kar-13-3-020", "citation": "13 KAR 3:020", "url": "https://apps.legislature.ky.gov/law/kar/titles/013/003/020/",
           "identity_text": "Provision of instruction for individuals sentenced by a court to participate in educational programs."}
    lines = rule(INSTRUCTION).splitlines()
    assert lines[0] == "Technical Amendment: 11/10/2022"
    assert lines[1].startswith("13 KAR 3:020.")
    states.check_identity(src, rule(INSTRUCTION), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**src, "citation": "13 KAR 3:050"}, rule(INSTRUCTION), "html")

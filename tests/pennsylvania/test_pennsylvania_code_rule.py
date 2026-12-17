"""Seam: src.states (to_text, check_identity) and src.ingest.conversion_notes for 22 Pa. Code section 4.72 on the Pennsylvania Code and Bulletin
(www.pacodeandbulletin.gov), held under the owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15): a rule is held although the site prints
"No part of the information on this site may be reproduced for profit or sold for profit.", and the document's curator notes print that notice.
The fixture is the committed snapshot's bytes, fetched on 2026-12-16 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest, states

ROOT = Path(__file__).resolve().parent.parent.parent
FIXTURE = ROOT / "tests" / "fixtures" / "pennsylvania" / "pacode-4-72.html"
RAW = FIXTURE.read_bytes()
HOST = "www.pacodeandbulletin.gov"
NOTICE = "No part of the information on this site may be reproduced for profit or sold for profit."
SRC = {"id": "pa-code-22-4-72", "jurisdiction": "pennsylvania", "doc_type": "rule", "format": "html",
       "citation": "22 Pa. Code section 4.72, Credentials other than the high school diploma",
       "title": "22 Pa. Code section 4.72 (Credentials other than the high school diploma)",
       "identity_text": "4.72. Credentials other than the high school diploma.",
       "url": "https://www.pacodeandbulletin.gov/Display/pacode?file=/secure/pacode/data/022/chapter4/s4.72.html&d=reduce"}


def section(raw=RAW):
    return states.to_text(raw, "html", "rule", jurisdiction="pennsylvania", host=HOST)


def test_the_fixture_is_the_committed_snapshot():
    assert RAW == (ROOT / "_meta" / "snapshots" / "pa-code-22-4-72.html").read_bytes()


def test_a_section_is_its_heading_its_subsections_and_its_cross_references_and_nothing_of_the_pages_furniture():
    lines = section().splitlines()
    assert lines[0] == "§ 4.72. Credentials other than the high school diploma."
    assert lines[1] == "The requirements for a Commonwealth secondary school diploma are as follows:"
    assert lines[2].startswith("(1) The Commonwealth secondary school diploma may be issued to an applicant who is a resident of this Commonwealth")
    assert "Cross References" in lines
    assert lines[-1] == "This section cited in 22 Pa. Code § 4.74 (relating to students in special situations)."
    text = "\n".join(lines)
    assert "reproduced for profit" not in text and "official printed version" not in text and "Bottom" not in text and "Keyoti" not in text


def test_a_page_that_is_not_a_section_page_is_refused():
    with pytest.raises(ValueError, match="text window"):
        section(b"<html><body><p>Access denied</p></body></html>")


def test_the_cited_section_is_the_only_one_the_page_prints():
    states.check_identity(SRC, section(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity({**SRC, "citation": "22 Pa. Code section 4.73, x"}, section(), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(SRC, section().replace("§ 4.72.", "§ 4.99."), "html")


def test_the_curator_notes_print_the_sites_notice_as_the_page_prints_it_and_say_it_is_left_out_of_the_text():
    n = ingest.conversion_notes(SRC, "html", section())
    assert f"The page prints this reproduction notice, left out of the text above: '{NOTICE}'" in n
    assert f"<div class=\"disclaimer-hide\">{NOTICE}</div>" in RAW.decode("utf-8")      # the claim is true of the snapshot


def test_another_pennsylvania_rule_source_off_the_code_host_gets_no_such_sentence():
    n = ingest.conversion_notes({**SRC, "url": "https://www.pa.gov/x"}, "html", section())
    assert "reproduced for profit" not in n

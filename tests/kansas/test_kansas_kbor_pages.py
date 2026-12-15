"""Seam: src.states (to_text, check_identity, source_version, notes) for the pages of kansasregents.gov (Joomla): the Board's rule
pages (the GED rules, whose one page holds two rules, and the AO-K to Work rules, one rule a page with a pager) and its high school
equivalency pages (an article, an article whose h1 is the category and whose h2 is the title, and a category page whose text is the
category description). Fixtures in tests/fixtures/kansas/ are real bytes fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "kansas"
RULE4 = (FIX / "kar-88-25-4.html").read_bytes()
RULE1 = (FIX / "kar-88-25-1.html").read_bytes()
GED_RULES = (FIX / "kar-88-24.html").read_bytes()
PATHWAY = (FIX / "kbor-pathway.html").read_bytes()
GED_INFO = (FIX / "kbor-ged-information.html").read_bytes()
GED_OPTIONS = (FIX / "kbor-ged-options.html").read_bytes()
GED_RECORDS = (FIX / "kbor-ged-records.html").read_bytes()


def page(raw, doc_type):
    return states.to_text(raw, "html", doc_type, jurisdiction="kansas", host="kansasregents.gov")


def rule_src(cite, title):
    return {"id": "ks-x", "jurisdiction": "kansas", "doc_type": "rule", "citation": cite, "title": title}


def proc_src(identity):
    return {"id": "ks-x", "jurisdiction": "kansas", "doc_type": "procedure", "citation": "KBOR page", "title": "x",
            "identity_text": identity, "format": "html"}


def test_a_rule_page_is_the_pages_heading_then_the_rule_one_line_per_subsection():
    lines = page(RULE4, "rule").splitlines()
    assert lines[0] == "AO-K TO WORK PROGRAM Rules & Regulations - 88-25-4 High School equivalency requirements"
    assert lines[1].startswith("88-25-4. High school equivalency requirements. In addition to the requirements specified in K.S.A. 2019 Supp. 74-32,267")
    assert lines[-1].startswith("(c) High school equivalency in civics shall be demonstrated by scoring at least 70 percent")


def test_the_pages_counter_and_previous_next_pager_are_not_the_rule():
    text = page(RULE4, "rule")
    assert "Page 5 of 6" not in text and "Prev" not in text and "Next" not in text


def test_a_rule_page_is_the_cited_rule_when_it_prints_that_number_and_caption():
    states.check_identity(rule_src("K.A.R. 88-25-1", "K.A.R. 88-25-1. Program title"), page(RULE1, "rule"), "html")
    states.check_identity(rule_src("K.A.R. 88-25-4", "K.A.R. 88-25-4. High school equivalency requirements"), page(RULE4, "rule"), "html")


def test_a_page_that_is_another_rule_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not K.A.R. 88-25-1"):
        states.check_identity(rule_src("K.A.R. 88-25-1", "K.A.R. 88-25-1. Program title"), page(RULE4, "rule"), "html")
    with pytest.raises(ValueError, match="caption"):
        states.check_identity(rule_src("K.A.R. 88-25-4", "K.A.R. 88-25-4. Program title"), page(RULE4, "rule"), "html")


def test_the_version_is_the_authority_and_history_as_the_rule_prints_them():
    assert states.source_version(page(RULE1, "rule"), "rule", "kansas", "html") == "effective June 19, 2020"
    assert states.effective_date(page(RULE1, "rule"), "rule", "kansas") is None


def test_the_ged_rules_page_holds_two_rules_and_is_cited_as_both():
    text = page(GED_RULES, "rule")
    assert text.splitlines()[0] == "GED Rules & Regulations"
    assert any(l.startswith("88-24-1 Eligibility to take GED test.") for l in text.splitlines())
    assert any(l.startswith("88-24-2. Test score requirements.") for l in text.splitlines())
    states.check_identity(rule_src("K.A.R. 88-24-1 and 88-24-2", "K.A.R. 88-24-1 and 88-24-2. GED rules and regulations"),
                          text, "html")


def test_the_ged_rules_page_is_not_cited_as_a_rule_it_does_not_print():
    with pytest.raises(ValueError, match="88-24-3"):
        states.check_identity(rule_src("K.A.R. 88-24-1 and 88-24-3", "K.A.R. 88-24-1 and 88-24-3. GED rules"), page(GED_RULES, "rule"), "html")
    with pytest.raises(ValueError, match="88-24-1"):
        states.check_identity(rule_src("K.A.R. 88-24-1 and 88-24-2", "x"), page(RULE4, "rule"), "html")


def test_an_article_whose_h1_is_the_category_keeps_the_h2_title_as_its_second_line():
    lines = page(PATHWAY, "procedure").splitlines()
    assert lines[:2] == ["Kansas GED Information", "Kansas Pathway to Career High School Equivalency"]
    assert lines[2] == "EXPLANATION OF PROGRAM"
    assert "- Currently 21 or older" in lines


def test_a_category_page_is_read_as_its_description_under_the_h1():
    lines = page(GED_INFO, "procedure").splitlines()
    assert lines[0] == "Kansas GED Information"
    assert lines[1].startswith("The Kansas Board of Regents provides statutory administration for high school equivalency")
    assert "Fee | Description" in lines and "6. GED® Testing Fees" in lines


def test_an_article_is_its_h1_then_its_body_with_each_links_target_in_brackets():
    lines = page(GED_OPTIONS, "procedure").splitlines()
    assert lines[0] == "Kansas Pathway to Career High School Equivalency"
    assert any("Learn more about the Kansas GED. [/students/kansas-high-school-diploma/kansas-ged-information]" in l for l in lines)


def test_a_page_is_the_cited_one_when_its_heading_or_title_line_is_the_identity_text():
    states.check_identity(proc_src("Kansas Pathway to Career High School Equivalency"), page(PATHWAY, "procedure"), "html")
    states.check_identity(proc_src("Obtaining Official GED Records"), page(GED_RECORDS, "procedure"), "html")
    states.check_identity(proc_src("Kansas GED Information"), page(GED_INFO, "procedure"), "html")


def test_a_page_that_prints_another_heading_is_not_the_cited_instrument():
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(proc_src("Obtaining Official GED Records"), page(GED_OPTIONS, "procedure"), "html")


def test_a_page_with_no_article_body_is_refused():
    with pytest.raises(ValueError, match="no article body"):
        page(b"<html><body><main><h1>Nothing</h1></main></body></html>", "procedure")


def test_the_notes_of_a_page_say_how_an_image_is_written():
    from src import ingest
    src = {"id": "ks-x", "jurisdiction": "kansas", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html"}
    assert "[Image:" in ingest.conversion_notes(src, "html", "x")

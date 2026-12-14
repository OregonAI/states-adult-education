"""Seam: src.states (to_text, check_identity, effective_date, source_version, notes) for Oregon's ORS chapter pages and the
Secretary of State's OAR pages, as this corpus's seed list uses them.
Fixtures in tests/fixtures/oregon/ are real bytes fetched on 2026-12-14 through the corpus Fetcher: the Legislature's page for
ORS chapter 344 (2025 Edition) and the Secretary of State's page for OAR 589-007-0400, at its permalink."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "oregon"
CHAPTER_344 = (FIX / "ors-344.html").read_bytes()
RULE_0400 = (FIX / "oar-589-007-0400.html").read_bytes()

LITERACY_ACT = {"id": "or-ors-344-760-770", "jurisdiction": "oregon", "doc_type": "statute",
                "citation": "ORS 344.760 to 344.770", "title": "ORS 344.760 to 344.770: Adult Literacy Act",
                "slice": {"section_start": "344.760", "section_end_before": "344.810"}}
RULE_SRC = {"id": "or-oar-589-007-0400", "jurisdiction": "oregon", "doc_type": "rule", "citation": "OAR 589-007-0400",
            "title": "OAR 589-007-0400: Oregon GED® Program and Certificates of High School Equivalency"}


def statute(slice_):
    return states.to_text(CHAPTER_344, "html", "statute", jurisdiction="oregon", slice_=slice_,
                          host="www.oregonlegislature.gov")


def rule(raw=RULE_0400):
    return states.to_text(raw, "html", "rule", jurisdiction="oregon", host="secure.sos.state.or.us")


def test_the_adult_literacy_act_is_the_three_sections_from_344_760_to_the_heading_of_344_810():
    lines = statute(LITERACY_ACT["slice"]).splitlines()
    assert [l.split(" ")[0] for l in lines if l[:3] == "344"] == ["344.760", "344.765", "344.770"]
    assert lines[0].startswith("344.760 Legislative findings on adult literacy. The Legislative Assembly finds that:")
    assert lines[-1] == ("344.770 Short title. ORS 344.760 to 344.770 may be cited as the “Adult Literacy Act.” [1987 c.190 §1]")


def test_the_slice_is_the_cited_sections_when_it_opens_on_the_first_and_ends_on_the_last():
    states.check_identity(LITERACY_ACT, statute(LITERACY_ACT["slice"]), "html")


def test_a_slice_that_stops_at_the_wrong_section_is_not_the_cited_provision():
    wrong = {"section_start": "344.760", "section_end_before": "344.770"}
    with pytest.raises(ValueError, match="not ORS 344.760 to 344.770"):
        states.check_identity({**LITERACY_ACT, "slice": wrong}, statute(wrong), "html")


def test_a_slice_whose_end_heading_is_not_printed_after_it_is_refused_not_guessed():
    with pytest.raises(ValueError, match="does not follow section 344.760"):
        statute({"section_start": "344.760", "section_end_before": "344.001"})


def test_a_single_rule_page_is_its_rule_region_from_the_agency_header_to_the_history():
    lines = rule().splitlines()
    assert lines[:6] == ["Higher Education Coordinating Commission",
                         "Office of Community Colleges and Workforce Development - Chapter 589", "Division 7", "PROGRAMS",
                         "589-007-0400", "Oregon GED® Program and Certificates of High School Equivalency"]
    assert "Please use this link to bookmark or link to this rule." not in lines
    assert lines[-1] == "1EB 49, f. 4-19-60, cert. ef. 5-10-60"


def test_the_rule_is_the_cited_rule_and_a_page_for_another_number_is_not():
    states.check_identity(RULE_SRC, rule(), "html")
    with pytest.raises(ValueError, match="not OAR 589-007-0500"):
        states.check_identity({**RULE_SRC, "citation": "OAR 589-007-0500", "title": "OAR 589-007-0500: State GED Fees"},
                              rule(), "html")


def test_a_rules_effective_date_is_the_first_history_entry_as_the_page_prints_it():
    assert states.effective_date(rule(), "rule", "oregon") == "2024-04-11"      # "CCWD 2-2024, amend filed 04/11/2024, effective 04/11/2024"


def test_a_chapter_pages_edition_is_not_the_version_of_a_slice():
    assert states.source_version(statute(LITERACY_ACT["slice"]), "statute", "oregon", "html") == ""


def test_a_slice_of_a_chapter_that_corpus_1_holds_whole_says_so_in_its_notes_with_that_documents_id():
    from src import ingest
    src = {**LITERACY_ACT, "format": "html", "held_whole_in": {"corpus": "states-career-technical-education", "id": "or-ors-344"}}
    extra = states.hook("oregon", "extra_notes")(src, "html", statute(src["slice"]), None, "")
    assert "or-ors-344" in extra and "states-career-technical-education" in extra
    assert "or-ors-344" in ingest.conversion_notes(src, "html", statute(src["slice"]))


def test_the_note_about_the_other_corpus_claims_nothing_about_the_two_texts_being_equal():
    # Nothing in the ingest compares the two corpora's text or edition, and a re-fetch of either can change one.
    src = {**LITERACY_ACT, "format": "html", "held_whole_in": {"corpus": "states-career-technical-education", "id": "or-ors-344"}}
    extra = states.hook("oregon", "extra_notes")(src, "html", statute(src["slice"]), None, "")
    assert "same text" not in extra and "same edition" not in extra


def test_a_statute_with_no_such_key_gets_no_such_sentence():
    assert states.hook("oregon", "extra_notes")({**LITERACY_ACT, "format": "html"}, "html", "x", None, "") == ""

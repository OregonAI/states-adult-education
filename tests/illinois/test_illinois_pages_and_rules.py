"""Seam: src.states (to_text, check_identity, source_version, notes) for the Illinois Community College Board's site pages (iccb.org,
WordPress) and for the two Parts of the Board's compilation of administrative rules (a 181-page PDF, cut into one document a Part).
Fixtures in tests/fixtures/illinois/ are real bytes fetched on 2026-12-15 through the corpus Fetcher; the compilation is the committed
snapshot of the seed entries (_meta/snapshots/il-rule-23-1506.pdf)."""
from pathlib import Path

import pytest

from src import states

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "illinois"
HSE = (FIX / "iccb-hse.html").read_bytes()
CONSTITUTION = (FIX / "iccb-constitution.html").read_bytes()
DIPLOMA = (FIX / "iccb-diploma-program.html").read_bytes()
COMPILATION = (ROOT / "_meta" / "snapshots" / "il-rule-23-1506.pdf").read_bytes()
S1506 = {"section_start": "PART 1506 HIGH SCHOOL DIPLOMA FOR ADULT LEARNERS", "section_end_before": "TITLE 23: EDUCATION AND CULTURAL RESOURCES"}
S1507 = {"section_start": "PART 1507 HIGH SCHOOL EQUIVALENCY TESTING PROGRAM", "section_end_before": "TITLE 2: GOVERNMENTAL ORGANIZATION"}


def page(raw):
    return states.to_text(raw, "html", "procedure", jurisdiction="illinois", host="www.iccb.org")


def rule(sl):
    return states.to_text(COMPILATION, "pdf", "rule", jurisdiction="illinois", slice_=sl, host="www.iccb.org")


def test_a_page_is_its_heading_then_the_main_content_without_menus_or_footer():
    lines = page(HSE).splitlines()
    assert lines[0] == "State of Illinois High School Diploma"
    assert "- Completing HSE testing through GED or HiSET." in lines
    joined = "\n".join(lines)
    assert "Staff Directory" not in joined and "Employment Opportunities" not in joined


def test_a_short_page_is_still_its_heading_and_every_line_of_its_body():
    lines = page(CONSTITUTION).splitlines()
    assert lines[0] == "The Illinois State Constitution Requirement"
    assert any("ilconstitution.org" in l for l in lines)
    assert lines[-1].endswith("iccb.hse@illinois.gov")


def test_a_page_is_the_cited_one_when_its_heading_is_the_seed_entrys_identity_text():
    src = {"id": "il-x", "jurisdiction": "illinois", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html",
           "identity_text": "State of Illinois High School Diploma"}
    states.check_identity(src, page(HSE), "html")
    with pytest.raises(ValueError, match="not the cited page"):
        states.check_identity({**src, "identity_text": "Students and Test-Takers"}, page(HSE), "html")


def test_a_part_is_cut_from_its_heading_to_the_line_before_the_next_part():
    text = rule(S1506)
    lines = text.splitlines()
    assert lines[0].strip() == "PART 1506 HIGH SCHOOL DIPLOMA FOR ADULT LEARNERS"
    assert "Section 1506.100 Purpose" in [l.strip() for l in lines]
    assert "PART 1507" not in text
    assert rule(S1507).splitlines()[0].strip() == "PART 1507 HIGH SCHOOL EQUIVALENCY TESTING PROGRAM"


def test_the_next_parts_heading_block_and_running_head_do_not_trail_the_part():
    for sl, other in ((S1506, "TITLE 23: EDUCATION"), (S1507, "TITLE 2: GOVERNMENTAL")):
        lines = [l.strip() for l in rule(sl).splitlines() if l.strip()]
        assert other not in "\n".join(lines)
        assert lines[-1].isdigit(), lines[-3:]


def test_a_part_that_is_not_printed_once_at_the_start_of_a_line_is_refused():
    with pytest.raises(ValueError, match="printed 0 times"):
        rule({**S1506, "section_start": "PART 1599 NO SUCH PART"})
    with pytest.raises(ValueError, match="does not follow"):
        rule({**S1506, "section_end_before": "PART 9999 NOT THERE"})


def rule_src(part, title):
    return {"id": "il-x", "jurisdiction": "illinois", "doc_type": "rule", "citation": f"23 Ill. Adm. Code {part}", "title": title,
            "slice": S1506}


def test_a_part_is_the_cited_one_when_it_opens_on_its_number_and_title():
    states.check_identity(rule_src("1506", "23 Ill. Adm. Code 1506: High School Diploma for Adult Learners"), rule(S1506), "pdf")
    with pytest.raises(ValueError, match="not 23 Ill. Adm. Code 1507"):
        states.check_identity(rule_src("1507", "23 Ill. Adm. Code 1507: High School Equivalency Testing Program"), rule(S1506), "pdf")


def test_the_version_is_the_compilations_month_as_its_page_headers_print_it():
    assert states.source_version(rule(S1506), "rule", "illinois", "pdf") == "ICCB compilation of December 2026"


def test_a_part_heading_printed_twice_is_refused():
    from src.ingest_common import pdf_to_text
    from src.states import illinois
    twice = pdf_to_text(COMPILATION) + "\n" + S1506["section_start"] + "\n"
    with pytest.raises(ValueError, match="printed 2 times"):
        illinois.slice_text(twice, S1506)


def test_a_compilation_that_prints_two_months_has_no_version():
    text = rule(S1506)
    head = next(l for l in text.splitlines() if "DECEMBER 2026" in l)
    mixed = text.replace(head, head.replace("DECEMBER 2026", "NOVEMBER 2026"), 1)
    assert states.source_version(mixed, "rule", "illinois", "pdf") == ""


def test_the_notes_of_a_page_name_what_its_text_has_and_claim_no_link_targets():
    from src import ingest
    src = {"id": "il-x", "jurisdiction": "illinois", "doc_type": "procedure", "citation": "c", "title": "t", "format": "html"}
    notes = ingest.conversion_notes(src, "html", page(HSE))
    assert "link's target" not in notes and "[Image:" in notes

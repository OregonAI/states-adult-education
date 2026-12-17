"""Seam: src.states.to_text, check_identity, effective_date and ingest.conversion_notes for Maryland's COMAR 09.37 regulations, read from
the Division of State Documents' bulk XML (github.com/maryland-dsd/law-xml-codified, the files at commit
24036759808448b5626880d37ff6ab49d16b06e8) by the shared reader `src/open_law_xml.py`. By the owner's ruling of 2026-12-16 no page of
regs.maryland.gov is requested. The fixtures are the unchanged bytes the corpus Fetcher got from raw.githubusercontent.com, and the
repository's license.md at the same commit. Expected lines are written out from the files by hand, not derived by the code under test."""
import re
from pathlib import Path

import pytest

from src import ingest, states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "maryland"
COMMIT = "24036759808448b5626880d37ff6ab49d16b06e8"
BASE = f"https://raw.githubusercontent.com/maryland-dsd/law-xml-codified/{COMMIT}/us/md/exec/comar"
HOST = "raw.githubusercontent.com"
CH1, CH2 = "comar-09-37-01.xml", "comar-09-37-02.xml"


def fx(name):
    return (FIX / name).read_bytes()


def src(cite, title, num, nxt, file="09/37/01", **more):
    return {"id": "md-x", "jurisdiction": "maryland", "doc_type": "rule", "citation": cite, "title": title,
            "format": "xml", "url": f"{BASE}/{file}.xml", "slice": {"section_start": num, "section_end_before": nxt}, **more}


REG01 = src("COMAR 09.37.01.01", "Alternate Ways to Earn a High School Diploma: .01 Definitions.", ".01", ".02",
            identity_text=".01 Definitions.")
REG12 = src("COMAR 09.37.01.12", "Alternate Ways to Earn a High School Diploma: .12 Retention of Scores.", ".12", ".13",
            identity_text=".12 Retention of Scores.")
REG20 = src("COMAR 09.37.01.20", "Alternate Ways to Earn a High School Diploma: .20 Maryland Adult External High School Program.",
            ".20", "<end of file>", identity_text=".20 Maryland Adult External High School Program.")
REG2_04 = src("COMAR 09.37.02.04", "Correctional Institutions: .04 Required Participation.", ".04", ".05", file="09/37/02",
              identity_text=".04 Required Participation.")


def read(entry, name):
    return states.to_text(fx(name), "xml", entry["doc_type"], jurisdiction="maryland", slice_=entry["slice"], host=HOST)


def test_a_regulation_is_its_chapter_heading_its_own_heading_and_its_paragraphs_one_per_line():
    lines = read(REG01, CH1).splitlines()
    assert lines[:5] == [
        "Chapter 01 Alternate Ways to Earn a High School Diploma",
        ".01 Definitions.",
        "A. In this chapter, the following terms have the meanings indicated.",
        "B. Terms Defined.",
        "(1) “Applicant” means the individual who is seeking to earn a high school diploma by examination."]
    assert lines[-1] == "(11) “Testing Service” means a contractor awarded to provide a high school equivalency test."
    assert not any(l.startswith(".02") for l in lines)


def test_a_regulation_whose_text_sits_straight_in_the_section_is_one_line_after_its_heading():
    assert read(REG12, CH1) == ("Chapter 01 Alternate Ways to Earn a High School Diploma\n.12 Retention of Scores.\n"
                                "All scores shall be retained in perpetuity by the Department\n")


def test_text_before_sub_paragraphs_and_a_cite_inside_a_text_are_read_in_order():
    lines = read(REG2_04, CH2).splitlines()
    assert lines == [
        "Chapter 02 Correctional Institutions Mandatory Educational and Workforce Skills Training Program",
        ".04 Required Participation.",
        "An inmate is required to participate in a mandatory educational and workforce skills training program if the inmate:",
        "A. Does not possess a verified high school diploma or a GED® diploma;",
        "B. Was received by the DPSCS after July 1, 1987;",
        "C. Has 18 months or more remaining to be served on the inmate’s sentence before a mandatory supervision release date; and",
        "D. Is not exempted due to a medical, developmental, or learning disability under Regulation .03 of this chapter."]


def test_the_last_regulation_of_a_chapter_is_cut_with_the_end_of_the_file_as_its_end():
    lines = read(REG20, CH1).splitlines()
    assert lines[1] == ".20 Maryland Adult External High School Program."
    assert lines[2] == "A. Program Description."
    assert lines[-1] == ("(7) A Maryland high school diploma shall be awarded to each graduate upon certification by the External Diploma "
                         "Regional Center Director that the program requirements have been satisfactorily met. Diplomas shall be awarded "
                         "monthly. The diplomas shall be awarded by the State Board and the Department and shall bear the signatures of "
                         "the Board President and the Secretary.")


def test_the_notes_that_belong_to_the_whole_chapter_are_not_in_a_regulations_document():
    text = read(REG01, CH1)
    assert "Effective date" not in text and "Md. R." not in text and "Annotated Code" not in text


def test_a_slice_whose_end_is_not_the_next_section_of_the_file_is_refused():
    with pytest.raises(ValueError, match="section_end_before"):
        read({**REG01, "slice": {"section_start": ".01", "section_end_before": ".03"}}, CH1)
    with pytest.raises(ValueError, match="section_end_before"):
        read({**REG20, "slice": {"section_start": ".20", "section_end_before": ".21"}}, CH1)


def test_a_regulation_entry_with_no_slice_is_refused_because_a_chapter_file_holds_many():
    with pytest.raises(ValueError, match="slice"):
        states.to_text(fx(CH1), "xml", "rule", jurisdiction="maryland", slice_=None, host=HOST)


def test_a_regulation_the_file_does_not_hold_is_refused():
    with pytest.raises(ValueError):
        read({**REG01, "slice": {"section_start": ".21", "section_end_before": "<end of file>"}}, CH1)


def test_a_page_that_is_not_the_xml_of_a_chapter_is_refused():
    with pytest.raises(ValueError):
        states.to_text(b"<html><body>Request Rejected</body></html>", "xml", "rule", jurisdiction="maryland",
                       slice_=REG01["slice"], host=HOST)


def test_the_file_is_the_cited_regulation():
    states.check_identity(REG01, read(REG01, CH1), "xml")
    states.check_identity(REG2_04, read(REG2_04, CH2), "xml")


@pytest.mark.parametrize("change", [{"citation": "COMAR 09.37.01.02"},      # another regulation of the chapter
                                    {"citation": "COMAR 09.37.03.01"},      # another chapter
                                    {"citation": "COMAR 09.38.01.01"},      # another subtitle
                                    {"citation": "COMAR 10.37.01.01"},      # another title
                                    {"citation": "09.37.01.01"},            # not a COMAR citation
                                    {"url": f"{BASE}/09/37/02.xml"}])       # a file of another chapter
def test_another_regulation_is_refused(change):
    with pytest.raises(ValueError, match="is not the cited"):
        states.check_identity({**REG01, **change}, read(REG01, CH1), "xml")


def test_a_regulation_prints_no_effective_date():
    assert states.effective_date(read(REG01, CH1), "rule", "maryland") is None


# ---- the curator note: the source, its licence in the repository's own words, the official page as text ---------

LICENCE = ("The content in this commit is licensed under the CC-BY-SA 4.0 license with copyright held by the State of "
           "Maryland. The content in this commit will be dedicated to the public domain under the CC0 1.0 license 180 days "
           "after publication.")


def note(entry, name):
    return ingest.conversion_notes(entry, "xml", read(entry, name))


def test_the_licence_words_in_the_note_are_the_words_of_license_md_at_the_commit():
    plain = " ".join(re.sub(r"<[^>]*>", "", fx("law-xml-codified-license.md").decode()).split())
    assert plain == LICENCE
    assert LICENCE in note(REG01, CH1)


def test_a_regulation_note_names_the_repository_the_commit_the_publication_date_and_the_official_page_as_text():
    n = note(REG01, CH1)
    assert "github.com/maryland-dsd/law-xml-codified" in n and COMMIT in n and "2026-06-19" in n
    assert "2026-12-16" in n and "180 days" in n
    assert "https://regs.maryland.gov/us/md/exec/comar/09.37.01.01" in n and "not requested" in n
    assert "publication/2026-12-10" in n and "byte-identical" in n
    assert "cross references" in n                       # said to be computed by the site, not in the file
    assert "title and subtitle names" in n and "not in the chapter file" in n
    assert "Authority and administrative history" in n and "are not read" in n


def test_the_official_page_address_of_a_regulation_of_chapter_02_names_chapter_02():
    assert "https://regs.maryland.gov/us/md/exec/comar/09.37.02.04" in note(REG2_04, CH2)


def test_the_note_is_refused_for_a_file_that_is_not_pinned_to_a_full_commit():
    bad = {**REG01, "url": "https://raw.githubusercontent.com/maryland-dsd/law-xml-codified/main/us/md/exec/comar/09/37/01.xml"}
    with pytest.raises(ValueError, match="commit"):
        ingest.conversion_notes(bad, "xml", read(REG01, CH1))


def test_the_note_is_refused_for_a_commit_whose_licence_the_note_does_not_know():
    other = {**REG01, "url": REG01["url"].replace(COMMIT, "0" * 40)}
    with pytest.raises(ValueError, match="commit"):
        ingest.conversion_notes(other, "xml", read(REG01, CH1))


def test_the_note_quotes_the_promise_and_does_not_say_the_text_is_already_dedicated():
    n = note(REG01, CH1)
    assert "will be dedicated to the public domain" in n
    assert "is dedicated to the public domain" not in n
    assert "2026-12-16" in n and "180 days after 2026-06-19" in n


def test_the_byte_identical_sentence_is_only_printed_for_the_two_files_that_were_compared():
    other = src("COMAR 09.37.03.01", "X: .01 Y.", ".01", ".02", file="09/37/03", identity_text=".01 Y.")
    n = ingest.conversion_notes(other, "xml", read(REG01, CH1))
    assert "byte-identical" not in n and "publication/2026-12-10" not in n
    assert "byte-identical" in note(REG2_04, CH2)

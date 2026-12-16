"""Seam: src.states (to_text, check_identity) and src.ingest.conversion_notes for South Carolina's Code of Laws chapter and State Board Regulations on
www.scstatehouse.gov, held under the owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15): the Legislative Services Agency's disclaimer page
says "This information is intended for personal, not commercial, uses.", and each document's curator notes print that sentence and name the page.
Fixtures are the committed snapshots' bytes, fetched on 2026-12-16 through the corpus Fetcher (the chapter file is read from the snapshots: 502,164 bytes)."""
import hashlib
from pathlib import Path

import pytest

from src import ingest, states

ROOT = Path(__file__).resolve().parent.parent.parent
SNAP = ROOT / "_meta" / "snapshots"
PAGE = (ROOT / "tests" / "fixtures" / "south-carolina" / "t59c043-chapter.html").read_bytes()
CHAPTER_PDF = (SNAP / "sc-reg-43-259.pdf").read_bytes()
J = "south-carolina"
HOST = "www.scstatehouse.gov"
NOTICE = "This information is intended for personal, not commercial, uses."
DISCLAIMER_PAGE = "https://www.scstatehouse.gov/disclaimer.php"

STATUTE = {"id": "sc-code-59-43", "jurisdiction": J, "doc_type": "statute", "format": "html", "title": "S.C. Code Title 59 Chapter 43, Adult Education Generally",
           "citation": "S.C. Code Ann. Title 59, Chapter 43 (Adult Education Generally)", "url": "https://www.scstatehouse.gov/code/t59c043.php"}
R237 = {"id": "sc-reg-43-237-1", "jurisdiction": J, "doc_type": "rule", "format": "pdf", "title": "S.C. Code Regs. 43-237.1 Adult Education Program",
        "citation": "S.C. Code Regs. 43-237.1 (Adult Education Program)", "url": "https://www.scstatehouse.gov/coderegs/Chapter%2043.pdf#page=102",
        "slice": {"section_start": "43–237.1. Adult Education Program.", "section_end_before": "43–238. Health Education Requirements."}}
R259 = {"id": "sc-reg-43-259", "jurisdiction": J, "doc_type": "rule", "format": "pdf", "title": "S.C. Code Regs. 43-259 Adult Education",
        "citation": "S.C. Code Regs. 43-259 (Adult Education)", "url": "https://www.scstatehouse.gov/coderegs/Chapter%2043.pdf#page=132",
        "slice": {"section_start": "43–259. Adult Education.",
                  "section_end_before": "43–260. Repealed by State Register Volume 39, Issue No. 6, Doc. No. 4532, eff June"}}


def chapter(raw=PAGE):
    return states.to_text(raw, "html", "statute", jurisdiction=J, host=HOST)


def regulation(src, raw=CHAPTER_PDF):
    return states.to_text(raw, "pdf", "rule", jurisdiction=J, slice_=src["slice"], host=HOST)


def test_the_two_regulation_snapshots_are_the_one_chapter_file_the_fetch_log_records_and_the_page_fixture_is_its_snapshot():
    assert hashlib.sha256(CHAPTER_PDF).hexdigest() == "a6b10efbae9783829f16375fdfabcc149071bb0021f244f537a87f41243dddcc" and len(CHAPTER_PDF) == 502164
    assert (SNAP / "sc-reg-43-237-1.pdf").read_bytes() == CHAPTER_PDF
    assert PAGE == (SNAP / "sc-code-59-43.html").read_bytes()


# ---- the Code of Laws chapter ------------------------------------------------------------------------------------------------

def test_a_chapter_is_its_title_and_chapter_headings_and_its_four_sections_and_not_the_pages_menus_or_footer():
    lines = chapter().splitlines()
    assert lines[:3] == ["Title 59 - EDUCATION", "CHAPTER 43", "Adult Education Generally"]
    assert [l.split(".")[0] for l in lines if l.startswith("SECTION ")] == ["SECTION 59-43-10", "SECTION 59-43-20", "SECTION 59-43-25", "SECTION 59-43-30"]
    assert "(D) The requirements of this section apply to alternate high school equivalency testing required in Section 59-43-25." in lines
    assert lines[-1].startswith("HISTORY: 1962 Code SECTION 21-683")
    assert "Disclaimer" not in "\n".join(lines) and "Photo Credits" not in "\n".join(lines)


def test_a_page_that_is_not_a_code_chapter_is_refused():
    with pytest.raises(ValueError, match="content block"):
        chapter(b"<html><body><p>Access denied</p></body></html>")
    with pytest.raises(ValueError, match="no section heading"):
        chapter(b'<html><body><div id="contentsection"><p>Title 59 - EDUCATION</p></div></body></html>')


def test_the_chapter_is_the_cited_one_only_when_it_prints_that_chapter_and_only_its_sections():
    states.check_identity(STATUTE, chapter(), "html")
    with pytest.raises(ValueError, match="not S.C. Code Ann. Title 59, Chapter 44"):
        states.check_identity({**STATUTE, "citation": "S.C. Code Ann. Title 59, Chapter 44 (x)"}, chapter(), "html")
    with pytest.raises(ValueError, match="not S.C. Code Ann. Title 59, Chapter 43"):
        states.check_identity(STATUTE, chapter().replace("SECTION 59-43-30.", "SECTION 59-44-30."), "html")


# ---- the State Board's regulations, cut from the chapter file ------------------------------------------------------------

def test_regulation_43_237_1_runs_from_its_heading_to_the_line_before_43_238_and_includes_its_history():
    lines = regulation(R237).splitlines()
    assert lines[0] == "43–237.1.          Adult Education Program."
    assert lines[1] == "A.     Adult Education Program"
    assert "L. Non-fundable Classes" in lines and "U. Local Program Income" in lines
    assert lines[-1] == "   Issue No. 6, eff June 22, 2012; State Register Volume 38, Issue No. 6, Doc. No. 4420, eff June 27, 2014."
    assert not any(l.lstrip().startswith(("43–236", "43–238", "43-238")) for l in lines)


def test_regulation_43_259_runs_from_its_heading_to_the_line_before_the_repealed_43_260_and_includes_its_history():
    lines = regulation(R259).splitlines()
    assert lines[0] == "43–259.                  Adult Education."
    assert "I.    The State High School Equivalency Diploma" in lines and "II.    Adult Education: High School Diploma Program" in lines
    assert lines[-1] == "   6, Doc. No. 4419, eff June 27, 2014; State Register Volume 39, Issue No. 6, Doc. No. 4491, eff June 26, 2015."
    assert not any(l.lstrip().startswith("43–260") for l in lines) and not any("Former R. 43–260" in l for l in lines)


def test_a_cut_whose_marker_the_file_does_not_print_is_refused_not_guessed():
    bad = {**R237, "slice": {"section_start": "43–237.9. Adult Education Program.", "section_end_before": "43–238. Health Education Requirements."}}
    with pytest.raises(ValueError, match="not printed"):
        regulation(bad)


def test_a_pdf_that_is_not_the_chapter_file_is_refused():
    other = (ROOT / "tests" / "fixtures" / "pennsylvania" / "policy-h400.pdf").read_bytes()
    with pytest.raises(ValueError, match="is not the State Board of Education regulations"):
        regulation(R237, other)


def test_a_regulation_is_the_cited_one_only_when_the_cut_prints_that_one_heading():
    states.check_identity(R237, regulation(R237), "pdf")
    states.check_identity(R259, regulation(R259), "pdf")
    with pytest.raises(ValueError, match="not S.C. Code Regs. 43-259"):
        states.check_identity(R259, regulation(R237), "pdf")
    twice = {**R237, "slice": {"section_start": R237["slice"]["section_start"], "section_end_before": "43–259. Adult Education."}}
    with pytest.raises(ValueError, match="not S.C. Code Regs. 43-237.1"):
        states.check_identity(R237, regulation(twice), "pdf")


def test_a_regulation_takes_its_effective_date_from_the_last_history_note_and_a_chapter_gets_none():
    assert states.effective_date(regulation(R237), "rule", J) == "2014-06-27"
    assert states.effective_date(regulation(R259), "rule", J) == "2015-06-26"
    assert states.effective_date(chapter(), "statute", J) is None


# ---- the Legislature's notice, printed on each document ---------------------------------------------------------------------

def sentence(extra):
    return f"The Legislature's disclaimer page ({DISCLAIMER_PAGE}, read 2026-12-15) prints: '{NOTICE}' In this document's source, {extra}"


def test_the_chapters_notes_print_the_disclaimer_pages_sentence_and_say_the_page_only_links_the_disclaimer():
    n = ingest.conversion_notes(STATUTE, "html", chapter())
    assert sentence("its footer links the disclaimer page and the page does not print the sentence.") in n
    assert 'href="/disclaimer.php">Disclaimer</a>' in PAGE.decode("utf-8") and "personal, not commercial" not in PAGE.decode("utf-8")


def test_a_regulations_notes_say_where_it_was_cut_and_print_the_sentence_and_say_the_pdf_does_not():
    n = ingest.conversion_notes(R259, "pdf", regulation(R259))
    assert "Cut from the first line that begins '43–259. Adult Education.'" in n and "the rest of the file at the source url is not part of this document" in n
    assert sentence("the PDF does not print the sentence.") in n
    assert "personal, not commercial" not in states.to_text(CHAPTER_PDF, "pdf", "rule", jurisdiction=J, slice_=R259["slice"], host=HOST)
    assert b"personal, not commercial" not in CHAPTER_PDF


def test_a_south_carolina_document_from_another_host_gets_no_such_sentence():
    n = ingest.conversion_notes({**R259, "url": "https://ed.sc.gov/x.pdf"}, "pdf", regulation(R259))
    assert "personal, not commercial" not in n and "disclaimer" not in n.lower()

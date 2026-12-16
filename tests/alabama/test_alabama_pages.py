"""Seam: src.states (to_text, check_identity, notes) for the Alabama Community College System's web pages (www.accs.edu, a WordPress theme)
and for the one Program Memorandum PDF the shared PDF reader refuses. Fixtures in tests/fixtures/alabama/ are real bytes fetched on 2026-12-16 UTC
through the corpus Fetcher: the main-site GED page, the main-site High School Diploma Option page and Program Memorandum 26-1."""
from pathlib import Path

import pytest

from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "alabama"
GED = (FIX / "accs-ged.html").read_bytes()
HSDO = (FIX / "accs-hsdo.html").read_bytes()
MEMO_26_1 = (FIX / "program-memo-26-1.pdf").read_bytes()
HOST = "www.accs.edu"


def page(raw):
    return states.to_text(raw, "html", "policy", jurisdiction="alabama", host=HOST)


def test_a_page_is_the_content_of_the_post_one_line_per_paragraph_and_nothing_of_the_menus():
    lines = page(GED).splitlines()
    assert lines[0] == "Free GED Prep"
    assert "If you are at least 16 years old and have not earned a high school diploma from a public or private high school, you may be eligible to take the GED. You can take the GED if you earned the Alabama Occupational Diploma (AOD). If you are under the age of 18, there are specific requirements:" in lines
    assert "1. Science" in lines
    for chrome in ("Toggle Navigation", "Find A College Near You", "Skip to content", "Page load link"):
        assert not any(chrome in l for l in lines)


def test_the_hidden_title_author_and_updated_stamp_the_theme_prints_for_search_engines_are_not_read():
    for raw in (GED, HSDO):
        text = page(raw)
        assert "Christy Sparks" not in text and "T09:12:52-06:00" not in text and "2025-06-04T09:03:23-05:00" not in text


def test_the_high_school_diploma_option_page_keeps_its_questions_and_answers_and_the_obfuscated_mail_addresses_as_printed():
    lines = page(HSDO).splitlines()
    assert lines[0] == "High School Diploma Option Program"
    assert "How do I qualify?" in lines
    assert any(l.startswith("The Nontraditional High School Diploma Option (HSDO) is for residents ages 18 and older.") for l in lines)
    assert "[email protected]" in lines


def test_a_page_with_no_post_content_is_refused_not_guessed_at():
    with pytest.raises(ValueError, match="post-content"):
        page(b"<html><body><main><p>Nothing here</p></main></body></html>")


GED_SRC = {"id": "al-accs-ae-ged", "jurisdiction": "alabama", "doc_type": "policy", "title": "Get Your GED",
           "identity_text": "Free GED Prep", "citation": "Alabama Community College System, Adult Education web page: Get Your GED"}


def test_a_page_is_the_cited_one_when_it_prints_the_identity_text_and_not_another_page():
    states.check_identity(GED_SRC, page(GED), "html")
    with pytest.raises(ValueError, match="not the cited"):
        states.check_identity(GED_SRC, page(HSDO), "html")


def test_the_notes_say_what_was_read_and_what_was_not_for_an_accs_page():
    note = states.hook("alabama", "notes")({"doc_type": "policy"}, "html", page(GED))
    assert "post-content" in note and "rich-snippet" in note and "[email protected]" in note


def test_the_shared_pdf_reader_refuses_program_memorandum_26_1_for_an_unmapped_ligature_glyph_so_the_entry_is_a_stub():
    """If this starts to fail, the reader has been fixed: lift the stub of al-accs-ae-memo-26-1 (its stub_reason names this test)."""
    with pytest.raises(ValueError, match="U\\+FFFD"):
        states.to_text(MEMO_26_1, "pdf", "policy", jurisdiction="alabama", host=HOST)

"""Seam: the header of src/states/maryland.py. The file is adapted from corpus 1's (it gains the Title II reader's hooks and the Department
page reader, and drops the Perkins plan reader); it is not a row of src/COPIED.md. Its first line names the corpus 1 commits it came from and
the note that lists what changed. The Library of Maryland Regulations page reader it once carried is gone: no page of regs.maryland.gov is
read (owner ruling of 2026-12-16), so there is no function left to hash against corpus 1's."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def test_the_file_names_the_corpus_1_commits_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = (ROOT / "src" / "states" / "maryland.py").read_text().splitlines()[0]
    assert "a4bc969" in first and "e71e4d0" in first and "docs/research/maryland-adult-education-and-sources.md" in first


def test_no_reader_of_the_regulations_site_pages_is_left_in_the_module():
    text = (ROOT / "src" / "states" / "maryland.py").read_text()
    assert "comar_html_to_text" not in text and "_is_toc" not in text

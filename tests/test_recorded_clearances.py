"""Seam: this corpus's PDF readers and the ligature clearances they pass to the toolkit, which reads no clearance record by itself:
`ingest_common.pdf_to_text`, and `missouri._rows`, the one reader here of the toolkit's running-text columns rule. This corpus records none
today (`_meta/ligature-clearances.yml` is not carried); without the pass a clearance recorded later would be ignored.
`perkins_pdf.layout_pages` is covered by `tests/test_pdf_clearances.py`. The page is page 3 of Missouri's Code, chapter 200, whose footer
draws a wide small-capital t and f."""
from pathlib import Path

import pytest

from src import states
from src.ingest_common import pdf_to_text

PAGE_3 = (Path(__file__).resolve().parent / "fixtures" / "pdf-pages" / "mo-csr-200-page-3.pdf").read_bytes()


def rows():
    return states.modules()["missouri"]._rows(PAGE_3)


def test_the_page_is_refused_while_no_clearance_is_recorded():
    for read in (rows, lambda: pdf_to_text(PAGE_3)):
        with pytest.raises(ValueError, match="ligature"):
            read()


def test_the_columns_reader_reads_the_page_once_a_clearance_is_recorded(chapter_page_fixtures_cleared):
    assert {r.seg for r in rows()} == {"header", "left", "right", "footer"}


def test_the_whole_pdf_reader_reads_the_page_once_a_clearance_is_recorded(chapter_page_fixtures_cleared):
    assert "Ashcroft" in pdf_to_text(PAGE_3)

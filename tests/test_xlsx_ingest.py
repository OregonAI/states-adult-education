"""Seam: `src.states.to_text` and the ingest flow for an .xlsx source, over the toolkit's shared reader
(`corpus_toolkit.xlsx_to_text`, whose own behaviour the toolkit tests). Copied from corpus 1 without the four tests that read
its committed workbooks (docs/research/12-framework-adaptations.md)."""
import io
import shutil
from pathlib import Path

import openpyxl
import pytest
from corpus_toolkit import xlsx_to_text as xlsx_reader
from corpus_toolkit.repo import parse_frontmatter

from seedutil import make_corpus, make_fetcher
from src import ingest as ing
from src.states import to_text


def book(build) -> bytes:
    wb = openpyxl.Workbook()
    build(wb)
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def test_the_corpus_reads_workbooks_with_the_toolkits_reader_and_keeps_no_copy_of_its_own():
    import corpus_toolkit.xlsx_to_text as shared
    from src import states
    assert states.xlsx_to_text is shared.xlsx_to_text
    assert not (Path(__file__).resolve().parent.parent / "src" / "xlsx_reader.py").exists()


def test_a_workbook_the_reader_refuses_raises_the_toolkits_error_which_is_still_a_value_error():
    from corpus_toolkit.xlsx_to_text import XlsxReaderError
    with pytest.raises(XlsxReaderError, match="not an .xlsx workbook") as e:
        to_text(b"<html>not a workbook</html>", "xlsx", "procedure", jurisdiction="texas")
    assert isinstance(e.value, ValueError)


def test_to_text_reads_an_xlsx_source_whole_and_refuses_a_slice_it_cannot_cut():
    def build(wb):
        wb.active.title = "One"
        wb.active.append(["a"])
        wb.create_sheet("Two").append(["b"])
    raw = book(build)
    assert to_text(raw, "xlsx", "procedure", jurisdiction="texas") == "One\na\n\nTwo\nb\n"
    with pytest.raises(ValueError, match="no slice for an Excel workbook"):
        to_text(raw, "xlsx", "procedure", jurisdiction="texas", slice_={"section_start": "a", "section_end_before": "b"})


# ---- the ingest flow for a workbook ------------------------------------------------------------------

URL = "https://example.gov/files/credentials.xlsx"
SRC = {"id": "tx-credential-list", "format": "xlsx", "doc_type": "procedure", "jurisdiction": "texas", "url": URL,
       "citation": "Agency, Credential list", "title": "Credential list", "issuing_body": "Agency",
       "tags": ["program-approval", "level-secondary"], "why_relevant": "The approved credential list."}


def credentials() -> bytes:
    def build(wb):
        ws = wb.active
        ws.title = "Credential list"
        ws.append(["Credential list"])
        ws.append(["Code", "Credential"])
        ws.append(["A1", "Welder"])
    return book(build)


def test_derive_reads_a_workbook_and_checks_its_text_names_the_instrument():
    fmt, text = ing.derive(SRC, credentials())
    assert (fmt, text) == ("xlsx", "Credential list\nCredential list\nCode | Credential\nA1 | Welder\n")
    with pytest.raises(ValueError, match="Excel workbook is not the cited instrument"):
        ing.derive(dict(SRC, title="Course codes"), credentials())


def test_a_workbook_is_ingested_into_a_document_whose_notes_say_how_it_was_read(tmp_path):
    cfg = make_corpus(tmp_path, [SRC])
    with make_fetcher(cfg, {URL: (200, credentials())}) as f:
        out = ing.ingest(SRC, f, False, cfg)
    fm, body = parse_frontmatter(out)
    assert fm["source_format"] == "xlsx"
    assert "A1 | Welder" in body
    assert "src/xlsx_reader" not in fm["conversion_notes"] and "corpus_toolkit.xlsx_to_text" in fm["conversion_notes"]
    for want in ("Excel workbook", "visible sheet", "hidden", "' | '", "cached", "ISO", "merged"):
        assert want in fm["conversion_notes"]
    assert ing.check([SRC], cfg) == []


def test_check_reports_a_workbook_text_that_was_edited_by_hand(tmp_path):
    cfg = make_corpus(tmp_path, [SRC])
    with make_fetcher(cfg, {URL: (200, credentials())}) as f:
        ing.ingest(SRC, f, False, cfg)
    txt = cfg.snapshot_dir / f"{SRC['id']}.txt"
    txt.write_text(txt.read_text().replace("Welder", "Welding"))
    assert any("differs from to_text" in p for p in ing.check([SRC], cfg))


# Corpus 1's four tests that read its own committed workbooks (NJDOE's credential list and CIP chart, ODE's IRC list, Kentucky's
# certification list; _meta/snapshots/*.xlsx) are not carried: this corpus holds none of those files, and the toolkit tests its own
# reader (docs/research/12-framework-adaptations.md).


def test_the_notes_say_how_hidden_sheets_rows_and_columns_were_handled_and_how_many_held_text():
    def build(wb):
        ws = wb.active
        ws.title = "Credential list"
        ws.append(["Credential list"])
        ws.append(["x", "SECRET-COL"])
        ws.append(["SECRET-ROW"])
        ws.column_dimensions["B"].hidden = True
        ws.row_dimensions[3].hidden = True
        wb.create_sheet("Tracker").append(["t"])
        wb["Tracker"].sheet_state = "hidden"
    notes = ing.conversion_notes(SRC, "xlsx", xlsx_reader.xlsx_to_text(book(build)))
    assert "Sheet (hidden in the workbook): <name>" in notes
    assert "1 hidden row and 1 hidden column held text and were not mirrored" in notes
    plain = ing.conversion_notes(SRC, "xlsx", xlsx_reader.xlsx_to_text(credentials()))
    assert "No hidden row or column held text" in plain

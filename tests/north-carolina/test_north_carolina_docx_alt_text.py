"""Seam: the notes of the North Carolina Word file whose tables carry alt text (the toolkit's reader prints the caption and description, corpus-toolkit #266)."""
import html
import re
import zipfile
from pathlib import Path

from src import states

ROOT = Path(__file__).resolve().parent.parent.parent
ALT = re.compile(r'<w:tbl(?:Caption|Description) w:val="([^"]*)"')


def printing():
    out = set()
    for snap in sorted((ROOT / "_meta" / "snapshots").glob("nc-*.docx")):
        body = next(ROOT.glob(f"*/north-carolina/{snap.stem}.md")).read_text(encoding="utf-8")
        xml = zipfile.ZipFile(snap).read("word/document.xml").decode("utf-8")
        if any(c.strip() and c.strip() in body for c in map(html.unescape, ALT.findall(xml))):
            out.add(snap.stem)
    return out


def test_the_state_names_exactly_the_documents_that_print_alt_text():
    assert printing() == {"nc-mphse-operating-guidelines"}
    assert set(states.modules()["north-carolina"].DOCX_ALT_TEXT) == printing()


def test_each_such_document_says_so_in_its_notes():
    for doc_id in printing():
        head = next(ROOT.glob(f"*/north-carolina/{doc_id}.md")).read_text(encoding="utf-8").split("\n## ", 1)[0]
        assert "alt text" in head and "no space" in head, doc_id

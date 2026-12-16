"""Seam: the documents' conversion notes, for Louisiana's Word files whose tables carry alt text. The toolkit's `docx_to_text` prints a table's hidden alt text
(`w:tblCaption` and `w:tblDescription`, which Word does not show on the page), the caption and the description run together with no space (corpus-toolkit
#266). The text is the file's own, so it stays, and the notes of every document that prints it say so. The expected set is read from the snapshots (the .docx
XML) and the documents, not from the code under test (the shared test of the same shape names only the pilot states)."""
import html
import re
import zipfile
from pathlib import Path

from src import states

ROOT = Path(__file__).resolve().parent.parent.parent
STATE = "louisiana"
ALT = re.compile(r'<w:tbl(?:Caption|Description) w:val="([^"]*)"')


def docs_printing_alt_text():
    out = set()
    for snap in sorted((ROOT / "_meta" / "snapshots").glob("*.docx")):
        doc = next(ROOT.glob(f"*/{STATE}/{snap.stem}.md"), None)
        if doc is None:
            continue
        xml = zipfile.ZipFile(snap).read("word/document.xml").decode("utf-8")
        body = doc.read_text(encoding="utf-8")
        if any(c.strip() and c.strip() in body for c in map(html.unescape, ALT.findall(xml))):
            out.add(snap.stem)
    return out


def test_every_document_that_prints_alt_text_says_so_in_its_notes():
    for doc_id in sorted(docs_printing_alt_text()):
        doc = next(ROOT.glob(f"*/{STATE}/{doc_id}.md"))
        head = doc.read_text(encoding="utf-8").split("\n## ", 1)[0]
        assert "alt text" in head and "no space" in head, doc_id


def test_the_state_names_exactly_those_documents():
    assert set(states.modules()[STATE].DOCX_ALT_TEXT) == docs_printing_alt_text()

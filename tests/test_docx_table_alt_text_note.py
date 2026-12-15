"""Seam: the documents' conversion notes, for Word files whose tables carry alt text.

The toolkit's `docx_to_text` prints a table's hidden alt text (`w:tblCaption` and `w:tblDescription`, which Word does not show on
the page), the caption and the description run together with no space. The text is the file's own, so it stays, and the notes of
every document that prints it say so. The expected set is read from the snapshots (the .docx XML) and the documents, not from
the code under test."""
import html
import re
import zipfile
from pathlib import Path

import pytest

from src import states

ROOT = Path(__file__).resolve().parent.parent
STATES = ("washington", "massachusetts")
ALT = re.compile(r'<w:tbl(?:Caption|Description) w:val="([^"]*)"')


def docs_printing_alt_text(state):
    out = set()
    for snap in sorted((ROOT / "_meta" / "snapshots").glob("*.docx")):
        doc = next(ROOT.glob(f"*/{state}/{snap.stem}.md"), None)
        if doc is None:
            continue
        xml = zipfile.ZipFile(snap).read("word/document.xml").decode("utf-8")
        body = doc.read_text(encoding="utf-8")
        if any(c.strip() and c.strip() in body for c in map(html.unescape, ALT.findall(xml))):
            out.add(snap.stem)
    return out


@pytest.mark.parametrize("state", STATES)
def test_every_document_that_prints_alt_text_says_so_in_its_notes(state):
    printing = docs_printing_alt_text(state)
    assert printing, "the check would pass for nothing"
    for doc_id in sorted(printing):
        doc = next(ROOT.glob(f"*/{state}/{doc_id}.md"))
        head = doc.read_text(encoding="utf-8").split("\n## ", 1)[0]
        assert "alt text" in head and "no space" in head, doc_id


@pytest.mark.parametrize("state", STATES)
def test_the_state_names_exactly_those_documents(state):
    assert set(states.modules()[state].DOCX_ALT_TEXT) == docs_printing_alt_text(state)


def test_a_washington_chapter_document_says_its_first_line_joins_two_headings():
    """The reader joins a chapter page's two headings (number, then title) with ' — '; the page prints no such dash."""
    found = []
    for doc in sorted(ROOT.glob("*/washington/wa-*.md")):
        head, _, body = doc.read_text(encoding="utf-8").partition("\n## Full text\n")
        first = next((ln for ln in body.splitlines() if ln.strip()), "")
        if " — " in first:
            found.append(doc.name)
            assert "the page prints no dash" in " ".join(head.split()), doc.name
    assert found, "the check would pass for nothing"

"""Seam: the held document `policies/massachusetts/ma-acls-policy-memo-01-2020.md` and its seed entry.

The memo's page sets text directly inside a list (`<ul><li>..</li><b>Note:</b> text <li>..</li></ul>`, and once a malformed
`</b>Note:</b>`). The reader once dropped it, so the memo was a stub (about 150 words missing). With corpus 1's fix
(`html_reader.py` at e860b22) the memo is a document again, and its `## Full text` must carry each of those passages, in the
order the page prints them. Expected passages are literals read from the page (the fixture
`tests/fixtures/shared/ma-acls-policy-memo-01-2020-loose-list-text.html` is a cut of it), never derived from the reader."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
ENTRY = "ma-acls-policy-memo-01-2020"

# In the order the page prints them: the three loose notes of the lists, then the three passages of the testing list.
PASSAGES = [
    "Note: ACLS recommends entering attendance every day during class.",
    "Note: ACLS recommends enrolling students before they start classes to ensure that teachers can enter students' "
    "attendance in up-to-date rosters on their first day of class.",
    "Note: In FY21 and going forward, programs will submit all sheets in the workbook.",
    "Program specialists will log desk review submissions, review them for accuracy, identify areas of concern "
    "(e.g., low enrollment), and contact programs if necessary.)",
    "Note: What HAS changed: ABE students at levels 3 (GLE 4-5.9), 4 (GLE 6-8.9), and 5 (GLE 9-10.9) must be pre- and "
    "post-tested tested with either the MAPT-CCR for Reading or MAPT-CCR for Math.",
    "However, programs are encouraged to pre- and post-test students at these levels in both reading and math to "
    "increase the likelihood of measurable skill gains (MSG) outcomes.",
    "Note: What HAS NOT changed: Students enrolled in STAR classes must be pre- and post-tested in reading.",
]


def entry():
    seed = yaml.safe_load((ROOT / "_meta" / "sources" / "massachusetts.yml").read_text(encoding="utf-8"))
    return next(s for s in seed["sources"] if s["id"] == ENTRY)


def full_text() -> str:
    doc = (ROOT / "policies" / "massachusetts" / f"{ENTRY}.md").read_text(encoding="utf-8")
    return doc.split("## Full text", 1)[1].split("## Curator notes", 1)[0]


def test_memo_is_a_document_entry_not_a_stub():
    src = entry()
    assert not src.get("stub") and "stub_reason" not in src


def test_full_text_has_every_passage_the_reader_once_dropped_in_page_order():
    text = " ".join(full_text().split())
    at = -1
    for passage in PASSAGES:
        found = text.find(passage)
        assert found >= 0, f"missing from Full text: {passage}"
        assert found > at, f"out of page order: {passage}"
        at = found


def test_the_pages_own_split_word_is_kept_as_the_page_prints_it():
    # The page closes the item inside the word ("policy man</li>ual."), so the reader writes the rest on the next line.
    assert "policy man\nual.\n" in full_text()


def test_text_around_the_malformed_closing_tag_reads_as_the_page_does():
    text = " ".join(full_text().split())
    assert "Note: What HAS NOT changed: Students enrolled in STAR classes must be pre- and post-tested in reading." in text
    assert "</b>" not in text and "<b>" not in text


def test_the_two_notes_around_the_malformed_closing_tag_stay_joined_on_one_line():
    lines = [" ".join(l.split()) for l in full_text().splitlines()]
    assert any("increase the likelihood of measurable skill gains (MSG) outcomes. Note: What HAS NOT changed: Students" in l for l in lines)

"""Seam: the seed list (`_meta/sources/massachusetts.yml`) and the content folders.

ACLS Policy Memo #01-2020 is a stub because the copied `html_reader` drops text set directly inside a list (`<ul><li>..</li>
<b>Note:</b> text <li>..</li></ul>`): about 150 words of the memo went missing. A mirror holds the whole text or no text, so the
entry is a stub whose reason names the defect and its lift, and it has no document, snapshot or text file."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
ENTRY = "ma-acls-policy-memo-01-2020"


def entry():
    seed = yaml.safe_load((ROOT / "_meta" / "sources" / "massachusetts.yml").read_text(encoding="utf-8"))
    return next(s for s in seed["sources"] if s["id"] == ENTRY)


def test_memo_is_a_stub_that_names_the_reader_defect_and_its_lift():
    src = entry()
    reason = " ".join(src["stub_reason"].split())
    assert src["stub"] is True
    assert "html_reader" in reason and "directly inside a list" in reason
    assert "Lift:" in reason and "corpus 1" in reason


def test_memo_has_no_document_and_no_snapshot():
    assert not (ROOT / "policies" / "massachusetts" / f"{ENTRY}.md").exists()
    assert not list((ROOT / "_meta" / "snapshots").glob(f"{ENTRY}.*"))

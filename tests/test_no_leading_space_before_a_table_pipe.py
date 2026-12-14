"""Seam: the committed snapshot texts and documents. A table row whose first cell is empty starts at its pipe
(`| b`), as the shared HTML reader and the toolkit's Word and Excel readers write it (corpus-toolkit#251, v1.40.2).
A line of spaces then a pipe is a stale text. `ingest --check` accepts a Word text that differs only in
whitespace, so this test is what catches one.

Adapted from corpus 1 (docs/research/12-framework-adaptations.md): the six folders of this corpus, no named exceptions (corpus 1's
were four of its own documents), and no requirement that any file exists, because the scaffold holds none."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("statutes", "rules", "policies", "procedures", "title-ii-plans", "grant-competitions")
INDENTED = re.compile(r"^ +\|", re.M)

# Not a stale row; each is named so a new one cannot hide here. None yet. A new entry names the document and says why.
KEPT: set = set()


def stale(paths, kept=frozenset(KEPT)):
    return sorted(p.stem for p in paths if INDENTED.search(p.read_text(encoding="utf-8")) and p.stem not in kept)


def test_no_snapshot_text_has_a_row_that_starts_with_spaces_before_its_pipe():
    assert stale((ROOT / "_meta" / "snapshots").glob("*.txt")) == []


def test_no_document_has_a_row_that_starts_with_spaces_before_its_pipe():
    assert stale([p for f in FOLDERS for p in (ROOT / f).rglob("*.md")]) == []


def test_the_check_finds_an_indented_row_and_lets_a_named_exception_through(tmp_path):
    (tmp_path / "or-a.txt").write_text("a | b\n   | b\n", encoding="utf-8")
    (tmp_path / "or-b.txt").write_text("a | b\n| b\n", encoding="utf-8")
    paths = sorted(tmp_path.glob("*.txt"))
    assert stale(paths) == ["or-a"]
    assert stale(paths, kept={"or-a"}) == []

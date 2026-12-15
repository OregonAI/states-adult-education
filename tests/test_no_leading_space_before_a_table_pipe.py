"""Seam: the committed snapshot texts and documents. A table row whose first cell is empty starts at its pipe
(`| b`), as the shared HTML reader and the toolkit's Word and Excel readers write it (corpus-toolkit#251, v1.40.2).
A line of spaces then a pipe is a stale text. `ingest --check` accepts a Word text that differs only in
whitespace, so this test is what catches one.

Adapted from corpus 1 (docs/research/12-framework-adaptations.md): the six folders of this corpus, no named exceptions (corpus 1's
were four of its own documents), and no requirement that any file exists, because the scaffold holds none."""
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("statutes", "rules", "policies", "procedures", "title-ii-plans", "grant-competitions")
INDENTED = re.compile(r"^ +\|", re.M)

# Not a stale row; each is named so a new one cannot hide here. A new entry names the document and says why.
# il-ael-content-standards-mathematics: a line of a PDF's text that begins with the vector norm `||cv||` (page 150 of the Board's PDF), not a table.
KEPT: set = {"il-ael-content-standards-mathematics"}


def stale(paths, kept=frozenset(KEPT)):
    return sorted(p.stem for p in paths if INDENTED.search(p.read_text(encoding="utf-8")) and p.stem not in kept)


def snapshots(root: Path) -> list[Path]:
    return _nonempty_once_a_state_exists(root, list((root / "_meta" / "snapshots").glob("*.txt")), "snapshot text")


def documents(root: Path) -> list[Path]:
    return _nonempty_once_a_state_exists(root, [p for f in FOLDERS for p in (root / f).rglob("*.md")], "document")


def _nonempty_once_a_state_exists(root: Path, files: list[Path], what: str) -> list[Path]:
    """Corpus 1 asserted the scan found files. Here the scaffold holds none, so the assertion starts when the first state file does:
    after that an empty scan means a folder name is wrong and the check reads nothing."""
    if list((root / "_meta" / "sources").glob("*.yml")):
        assert files, f"a state file exists but the scan found no {what}: a folder name is wrong"
    return files


def test_no_snapshot_text_has_a_row_that_starts_with_spaces_before_its_pipe():
    assert stale(snapshots(ROOT)) == []


def test_no_document_has_a_row_that_starts_with_spaces_before_its_pipe():
    assert stale(documents(ROOT)) == []


def test_a_state_with_no_file_found_is_an_error_not_a_pass(tmp_path):
    (tmp_path / "_meta" / "sources").mkdir(parents=True)
    (tmp_path / "_meta" / "sources" / "oregon.yml").write_text("sources: []\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        snapshots(tmp_path)
    with pytest.raises(AssertionError):
        documents(tmp_path)
    assert snapshots(tmp_path / "nowhere") == [] and documents(tmp_path / "nowhere") == []


def test_the_check_finds_an_indented_row_and_lets_a_named_exception_through(tmp_path):
    (tmp_path / "or-a.txt").write_text("a | b\n   | b\n", encoding="utf-8")
    (tmp_path / "or-b.txt").write_text("a | b\n| b\n", encoding="utf-8")
    paths = sorted(tmp_path.glob("*.txt"))
    assert stale(paths) == ["or-a"]
    assert stale(paths, kept={"or-a"}) == []

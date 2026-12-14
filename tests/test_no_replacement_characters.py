"""No committed document or snapshot text holds U+FFFD (#103 review S3, corpus 1).

The corpus mirrors verbatim; a replacement character is a glyph the reader could not map, not a word of the instrument. The HTML
reader refuses undecodable bytes and the shared PDF reader refuses a text layer with U+FFFD unless the caller proved what it
stands for (`ingest_common.restore_ligature_holes`), so none reaches a file.

Adapted from corpus 1 (docs/research/12-framework-adaptations.md): the six folders of this corpus, and no requirement that any file
exists, because the scaffold holds none; `holding` is what a test of the check itself calls with a temporary tree."""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("statutes", "rules", "policies", "procedures", "title-ii-plans", "grant-competitions")


def scanned(root: Path) -> list[Path]:
    """The documents and snapshot texts the check reads. Once a state file exists under `_meta/sources`, an empty scan means a
    folder is misnamed and the check reads nothing, so it is an error; corpus 1 asserted this always."""
    files = [p for f in FOLDERS for p in (root / f).rglob("*.md")] + list((root / "_meta" / "snapshots").glob("*.txt"))
    if list((root / "_meta" / "sources").glob("*.yml")):
        assert files, "a state file exists but the scan found no document and no snapshot text: a folder name is wrong"
    return files


def holding(root: Path) -> list[str]:
    """The documents and snapshot texts under `root` that hold a replacement character."""
    files = scanned(root)
    return [str(p.relative_to(root)) for p in files if "�" in p.read_text(encoding="utf-8")]


def test_no_document_and_no_snapshot_text_holds_a_replacement_character():
    assert holding(ROOT) == []


def test_the_check_finds_a_replacement_character_in_a_document_and_in_a_snapshot_text(tmp_path):
    (tmp_path / "policies" / "oregon").mkdir(parents=True)
    (tmp_path / "_meta" / "snapshots").mkdir(parents=True)
    (tmp_path / "policies" / "oregon" / "or-a.md").write_text("an allocation of 5 �ons\n", encoding="utf-8")
    (tmp_path / "_meta" / "snapshots" / "or-a.txt").write_text("alloca�ons\n", encoding="utf-8")
    (tmp_path / "_meta" / "snapshots" / "or-b.txt").write_text("clean\n", encoding="utf-8")
    assert holding(tmp_path) == ["policies/oregon/or-a.md", "_meta/snapshots/or-a.txt"]


def test_it_looks_in_all_six_folders_of_this_corpus(tmp_path):
    for f in FOLDERS:
        (tmp_path / f / "oregon").mkdir(parents=True)
        (tmp_path / f / "oregon" / "or-x.md").write_text("bad �\n", encoding="utf-8")
    assert len(holding(tmp_path)) == 6


def test_a_state_with_no_file_found_is_an_error_not_a_pass(tmp_path):
    (tmp_path / "_meta" / "sources").mkdir(parents=True)
    (tmp_path / "_meta" / "sources" / "oregon.yml").write_text("sources: []\n", encoding="utf-8")
    (tmp_path / "policy" / "oregon").mkdir(parents=True)          # a wrong folder name
    (tmp_path / "policy" / "oregon" / "or-a.md").write_text("bad \ufffd\n", encoding="utf-8")
    with pytest.raises(AssertionError):
        holding(tmp_path)
    assert holding(tmp_path / "nowhere") == []                      # no state, nothing held: the scaffold's case

"""No committed document or snapshot text holds U+FFFD (#103 review S3, corpus 1).

The corpus mirrors verbatim; a replacement character is a glyph the reader could not map, not a word of the instrument. The HTML
reader refuses undecodable bytes and the shared PDF reader refuses a text layer with U+FFFD unless the caller proved what it
stands for (`ingest_common.restore_ligature_holes`), so none reaches a file.

Adapted from corpus 1 (docs/research/12-framework-adaptations.md): the six folders of this corpus, and no requirement that any file
exists, because the scaffold holds none; `holding` is what a test of the check itself calls with a temporary tree."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("statutes", "rules", "policies", "procedures", "title-ii-plans", "grant-competitions")


def holding(root: Path) -> list[str]:
    """The documents and snapshot texts under `root` that hold a replacement character."""
    files = [p for f in FOLDERS for p in (root / f).rglob("*.md")] + list((root / "_meta" / "snapshots").glob("*.txt"))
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

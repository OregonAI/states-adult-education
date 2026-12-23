"""Seam: the files copied from corpus 1 (OregonAI/states-career-technical-education) and left as they were (spec,
"Shared code": the readers, `ingest_common.py`, and `src/states/__init__.py`). `src/COPIED.md` records, for each, the
corpus 1 commit and the sha256 of corpus 1's file. The only line added here is the header naming that commit, on line 1;
every byte after it must hash to the recorded value. A fix to a copied file is an issue on corpus 1, not an edit here.

Expected values are literals (the file list of the spec, corpus 1's commit), never read back from the files under test."""
import hashlib
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

# docs/spec.md, "Shared code": the source readers, ingest_common.py (accepted ruling) and states/__init__.py. The PDF and HTML format
# readers were copies too (html_reader.py, pdf_pages.py, pdf_ligatures.py) until the toolkit released them (corpus-toolkit#267).
SPEC_FILES = {"dol_portal.py", "perkins_pdf.py", "ingest_common.py", "states/__init__.py", "open_law_xml.py"}
# First copied at a4bc969 (the spec's commit); refreshed at the commit of corpus 1 that reads with the toolkit's format readers (its #155).
SPEC_COMMIT = "a693ccf"
REFRESHED = {}
# The reader of the Open Law XML of the official bulk downloads (Maryland's regulations, the D.C. Code) is corpus 1's file at the commit of its
# branch feat/official-bulk-copies that last changed it (owner ruling of 2026-12-16; docs/spec.md, Corpus rules 15).
REFRESHED["open_law_xml.py"] = "e71e4d0"
ROW = re.compile(r"^\| `(?P<file>[\w/]+\.py)` \| (?P<commit>[0-9a-f]{7,40}) \| (?P<sha>[0-9a-f]{64}) \|$", re.M)
HEADER = re.compile(r"^# Copied unchanged from OregonAI/states-career-technical-education src/(?P<file>[\w/]+\.py) at "
                    r"(?P<commit>[0-9a-f]{7,40}); the rest of the file is that commit's, see src/COPIED\.md$")


def recorded(text: str) -> dict:
    return {m["file"]: (m["commit"], m["sha"]) for m in ROW.finditer(text)}


def problems(src: Path, rows: dict) -> list[str]:
    """What is wrong with the copied files under `src`: a missing file, a first line that is not the header naming
    this file and its recorded commit, or any later byte that is not corpus 1's."""
    out = []
    for name, (commit, sha) in sorted(rows.items()):
        path = src / name
        if not path.is_file():
            out.append(f"{name}: missing")
            continue
        raw = path.read_bytes()
        first, _, rest = raw.partition(b"\n")
        m = HEADER.match(first.decode("utf-8", "replace"))
        if not m or m["file"] != name or m["commit"] != commit:
            out.append(f"{name}: line 1 is not the header naming {name} at {commit}")
        if hashlib.sha256(rest).hexdigest() != sha:
            out.append(f"{name}: not the bytes of corpus 1's file (sha256 differs from src/COPIED.md)")
    return out


ROWS = recorded((SRC / "COPIED.md").read_text(encoding="utf-8"))


def test_the_record_lists_exactly_the_files_the_spec_says_are_copied_unchanged():
    assert set(ROWS) == SPEC_FILES


def test_every_copied_file_names_the_corpus_1_commit_of_the_spec_except_the_refreshed_one():
    assert {name: commit for name, (commit, _) in ROWS.items()} == {n: REFRESHED.get(n, SPEC_COMMIT) for n in SPEC_FILES}


def test_every_copied_file_is_corpus_1s_bytes_after_its_one_header_line():
    assert problems(SRC, ROWS) == []


@pytest.mark.parametrize("name", sorted(SPEC_FILES))
def test_a_changed_byte_in_a_copied_file_is_reported(tmp_path, name):
    (tmp_path / "states").mkdir()
    for n in SPEC_FILES:
        (tmp_path / n).write_bytes((SRC / n).read_bytes())
    target = tmp_path / name
    target.write_bytes(target.read_bytes() + b"# edited here\n")
    assert [p for p in problems(tmp_path, ROWS) if p.startswith(name)] == [
        f"{name}: not the bytes of corpus 1's file (sha256 differs from src/COPIED.md)"]


def test_a_copied_file_without_its_header_or_with_another_files_header_is_reported(tmp_path):
    (tmp_path / "states").mkdir()
    for n in SPEC_FILES:
        (tmp_path / n).write_bytes((SRC / n).read_bytes())
    raw = (tmp_path / "perkins_pdf.py").read_bytes()
    (tmp_path / "perkins_pdf.py").write_bytes(raw.partition(b"\n")[2])           # header removed
    other = (tmp_path / "dol_portal.py").read_bytes().replace(b"src/dol_portal.py", b"src/ingest_common.py", 1)
    (tmp_path / "dol_portal.py").write_bytes(other)                              # header names another file
    found = problems(tmp_path, ROWS)
    assert any(p.startswith("perkins_pdf.py: line 1") for p in found)
    assert any(p.startswith("dol_portal.py: line 1") for p in found)


def test_a_file_missing_from_the_tree_is_reported(tmp_path):
    assert "perkins_pdf.py: missing" in problems(tmp_path, ROWS)


# ---- the tests and fixtures that came with the readers: corpus 1's bytes, with no header line ------------------------

TEST_ROW = re.compile(r"^\| `(?P<file>tests/[\w./-]+)` \| (?P<sha>[0-9a-f]{64}) \|$", re.M)
# docs/spec.md "Shared code": the tests and fixtures the copied files need.
COPIED_TEST_FILES = {
    "tests/conftest.py", "tests/test_dol_portal.py", "tests/test_perkins_pdf.py", "tests/test_pdf_clearances.py",
    "tests/test_pdf_tool_output.py", "tests/test_open_law_xml.py",
}
# Corpus 1's real bulk-download files the reader's test reads (this corpus's own fixtures of the two states sit in the same folders).
COPIED_FIXTURE_FILES = {
    "tests/fixtures/maryland/comar-13a-04-02.xml", "tests/fixtures/maryland/comar-13a-04-10.xml", "tests/fixtures/maryland/comar-13a-12-03.xml",
    "tests/fixtures/maryland/comar-eo-2023.xml",
    "tests/fixtures/district-of-columbia/dc-code-38-1011.05.xml", "tests/fixtures/district-of-columbia/dc-code-38-2602.xml",
    "tests/fixtures/district-of-columbia/dc-code-38-2612.xml", "tests/fixtures/district-of-columbia/dc-code-38-2612.01.xml",
    "tests/fixtures/district-of-columbia/dc-code-38-2612.02.xml",
}
COPIED_FIXTURE_DIRS = ("tests/fixtures/pdf-pages", "tests/fixtures/shared", "tests/fixtures/alaska", "tests/fixtures/new-york")


def recorded_tests(text: str) -> dict:
    return {m["file"]: m["sha"] for m in TEST_ROW.finditer(text)}


def test_problems(root: Path, rows: dict) -> list[str]:
    out = []
    for name, sha in sorted(rows.items()):
        path = root / name
        if not path.is_file():
            out.append(f"{name}: missing")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            out.append(f"{name}: not the bytes of corpus 1's file (sha256 differs from src/COPIED.md)")
    return out


TEST_ROWS = recorded_tests((SRC / "COPIED.md").read_text(encoding="utf-8"))
test_problems.__test__ = False       # a helper, not a test: the name only reads like one


def on_disk() -> set:
    files = set(COPIED_TEST_FILES) | COPIED_FIXTURE_FILES
    for d in COPIED_FIXTURE_DIRS:
        files |= {str(p.relative_to(ROOT)) for p in (ROOT / d).rglob("*") if p.is_file()}
    return files


def test_the_record_lists_every_copied_test_and_fixture_file_and_no_other():
    assert set(TEST_ROWS) == on_disk()


def test_every_copied_test_and_fixture_is_corpus_1s_bytes():
    assert test_problems(ROOT, TEST_ROWS) == []


def test_a_changed_test_or_fixture_is_reported(tmp_path):
    name = "tests/test_dol_portal.py"
    (tmp_path / "tests").mkdir()
    (tmp_path / name).write_bytes((ROOT / name).read_bytes() + b"\n")
    assert test_problems(tmp_path, {name: TEST_ROWS[name]}) == [
        f"{name}: not the bytes of corpus 1's file (sha256 differs from src/COPIED.md)"]
    assert test_problems(tmp_path, {"tests/conftest.py": TEST_ROWS["tests/conftest.py"]}) == ["tests/conftest.py: missing"]


# ---- the readers' contracts: corpus 1's paragraphs of src/CLAUDE.md, word for word ---------------------------------------

# sha256 of the text of corpus 1's `src/CLAUDE.md` at a693ccf from "- **Shared readers (#87)" up to (not including) the line
# "- **Fetch honestly", trailing newlines dropped: the paragraphs that are each copied reader's contract.
CONTRACTS_SHA256 = "df9c55ea791354826ea5271e99347c3f823f203bfeb69fcb580d5859cad2a382"


def contracts_block(text: str) -> str:
    a, b = text.index("- **Shared readers (#87)"), text.index("- **Fetch honestly")
    return text[a:b].rstrip("\n")


def test_the_contract_paragraphs_of_the_copied_readers_are_corpus_1s_words():
    block = contracts_block((SRC / "CLAUDE.md").read_text(encoding="utf-8"))
    assert hashlib.sha256(block.encode()).hexdigest() == CONTRACTS_SHA256
    for reader in ("ingest_common.py", "dol_portal.py", "perkins_pdf.py"):
        assert f"`{reader}`" in block, reader


def test_an_edited_contract_paragraph_is_reported():
    block = contracts_block((SRC / "CLAUDE.md").read_text(encoding="utf-8"))
    assert hashlib.sha256((block + " edited").encode()).hexdigest() != CONTRACTS_SHA256
    assert hashlib.sha256(block.replace("ligature_clearances", "clearances", 1).encode()).hexdigest() != CONTRACTS_SHA256

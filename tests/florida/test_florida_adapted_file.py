"""The part of src/states/florida.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II reader's hooks and drops the
Perkins plan reader, docs/research/florida-adult-education-and-sources.md), so it is not a row of src/COPIED.md; this test is its
integrity check. Each function and constant below is hashed as source text. The literal hashes were computed from
OregonAI/states-career-technical-education src/states/florida.py at a4bc969 (not from this repo's file), so a change to one of them fails
here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_sections": "8efe615bd33fa3587c34b700e6925da2b171f8f5befbc1c5ef02f46939a18bf2",
    "_begins": "b4fe97abce583b2a3f1051bf9362590f3a3cf629a936cf2414f4bb3c5b2e2aae",
    "fs_html_to_text": "f974a47ee1be49e8450ef87b714436b143856688f5ccb57f2c59ba7bbcf07913",
    "_check_statute": "8bfe58c0d1568a0ab523b53afcac7866c069db64d40d87aaee32d2632b739167",
    "_is_whole_cut": "0011030a26af3ec758c510f0c48aed9f0611e6e6812fd7ea407cd52c4a22360f",
}
UNCHANGED_CONSTANTS = {
    "_SECTION_NUMBER": "a13d3718493cf872c31b794ab9af4f92477e9d946789507325ef07e17bd58966",
    "_FS_CITE": "e86c6f077679327d34acfc2e6404c6bcbfe7fa96a8c5244648356b9280962bc8",
}


def _text():
    return (ROOT / "src" / "states" / "florida.py").read_text()


@pytest.mark.parametrize("name", sorted(UNCHANGED))
def test_a_function_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED[name], f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first"


@pytest.mark.parametrize("name", sorted(UNCHANGED_CONSTANTS))
def test_a_constant_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {ast.unparse(n.targets[0]): ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.Assign)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED_CONSTANTS[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def test_the_file_names_the_corpus_1_commit_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = _text().splitlines()[0]
    assert CORPUS_1_COMMIT in first and "docs/research/florida-adult-education-and-sources.md" in first

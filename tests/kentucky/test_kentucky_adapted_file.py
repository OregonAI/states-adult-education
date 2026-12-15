"""The part of src/states/kentucky.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks and does not carry the Administrative Regulation reader or the Perkins plan reader: docs/research/kentucky-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/kentucky.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_statute": "0dd9551664ecbf5300f706bf3c8568c5b1451d2362a6afd0e4f642c690fc0ec3",
}
UNCHANGED_CONSTANTS = {
    "_KRS_CITE": "b5a2dd75449cfae83e853a8ffedf285223fb459e41049b52f27b5516b3167808",
}


def _text():
    return (ROOT / "src" / "states" / "kentucky.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/kentucky-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "kentucky-adult-education-and-sources.md").is_file()

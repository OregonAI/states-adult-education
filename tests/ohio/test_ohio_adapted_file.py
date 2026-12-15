"""The part of src/states/ohio.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks and does not carry the Perkins plan reader or the restored-snapshot notes: docs/research/ohio-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/ohio.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_codes": "201d49116a1938d40920660ba0e8e9df7e38acfbee4b4080f79a0bb1f01f26c1",
    "_classes": "a308303dc84624ba9ffa4f7dad63d99ff0c339c15ab56958a1af4c87070cf382",
    "_info_lines": "9fe6e10aac509f0b9de09d4f9f8126f2e614552f7a9f98ebd68c67b35ff2e1cc",
    "_section_lines": "2605d77ed7ec1aaec3e27a24d732bbb3be3afc5d99fdd03b2d575892d88eca58",
    "_supplemental_lines": "b75db10515f240f01ad5dd4d2e2b3c2d4768e5de606fd54aee609f3e7ebad2be",
    "codes_html_to_text": "3cb533c926b1cbfd7b049e987b6152d2d729bb8b9ecf57b30d155cc24e1061d8",
    "edu_html_to_text": "8389e715726366d6627137f47b3d163e0e320968d46b209a6114b4d9420366fa",
}
UNCHANGED_CONSTANTS = {
    "_MODIFIED": "164fce9778f135137d17573d0f0504da7921b717e02dca837a22883b9ab7e268",
    "_OAC_RULE": "6176a572d6ee2473f3c7b14376f60256d821f677be523855287e2e41fe0b1dc9",
    "_ORC_CHAPTER": "7b94b10cee4fea0bb83d24977f677ecede8ef23f2c67921c246437fa23d8327f",
    "_ORC_SECTION": "da75cdd9d2159bb490ef1e3f140269ea6e6dfa5bf4d711728b902f93088eeae9",
}


def _text():
    return (ROOT / "src" / "states" / "ohio.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/ohio-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "ohio-adult-education-and-sources.md").is_file()

"""The part of src/states/arizona.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks, a notes hook and a Title II branch of check_identity; the Perkins plan, the section slice and the board pages are not carried: docs/research/arizona-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/arizona.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_starts_with_green_section_number": "fd06b63b56458c801c7e66f05e0d152d4d118956cbc11d38952d4a7bef2c54e5",
    "azleg_html_to_text": "1a7dee446fb42d90a7b26e4a302c6cf366e73a3cb71151cbd7f73e8c42a33cf5",
}
UNCHANGED_CONSTANTS = {
    "_CITE": "a3ce6158fdb5500ee3e7c997b4d9dfa18db0a0231c28da52ab08e028674df1cf",
    "_PRINTED": "011517b5361e56e8c10c6f32344ba2ed8c7a26fbba0b7690a2acc66fa4623f40",
    "_SECTION_NUMBER": "a9a1230d78d2f960925ff195adf3294a161e093f2efe27ba0f8e8207d0e36291",
}


def _text():
    return (ROOT / "src" / "states" / "arizona.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/arizona-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "arizona-adult-education-and-sources.md").is_file()

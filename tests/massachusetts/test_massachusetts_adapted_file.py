"""The part of src/states/massachusetts.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II reader's hooks, two older DESE page
templates and a wider reading of the regulation's amendment line: docs/research/massachusetts-adult-education-and-sources.md), so it is not a
row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/massachusetts.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_class_has": "fcedf957767646fd1d4f3a0837334d4f69e3d18623c9f611b3630dcc92e6f37b",
    "_hidden_from_view": "15f6ee814255b1f8a155fb3822812ed492e59fb377a6e6f4df33d814d8d79676",
    "_is_page_furniture": "4b8e822f66fcad525acd3d73573b1dfb101c4a80a298afa77a20d5e860723f8d",
    "_is_regulation_furniture": "2e778a758814c397ad414f262287c82fda20ad8c0b5d3ccc98ffb41ab9f0a999",
    "_law_heading": "17ad47e58fb1b0501210c7ad3953e61ff27fad5dc2e8ea6c91654e3208f285eb",
    "_plain_lists": "8f8ea61a9bebaa787cc0eface8cf072d7ffca9baa69d3757665bfff8816fa0c4",
    "cmr_html_to_text": "dcc8e85f7f980e189dbd785949978afb9cb89bb3d80e6e5967ecda94b3057162",
    "law_section_lines": "0f8121348566aff354c2c5007c80429de1a37be8a9b2451ffd8188eeb32f5032",
    "page_html_to_text": "ee042433d5902faab8389ba8ecda457633596fb8e76c12895b73290ff4e4413b",
}
UNCHANGED_CONSTANTS = {
    "_LAST_UPDATED": "f73acd430bf29358c74e0bc93c20c9ab87cf4a68efaf8bfb08c7f647a8efa32f",
    "_MGL": "c7fa35e9aa76bfd94fc2031822039aa5e25dcaea219fdfdaa3eadb3eebfb6c3b",
}


def _text():
    return (ROOT / "src" / "states" / "massachusetts.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/massachusetts-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "massachusetts-adult-education-and-sources.md").is_file()

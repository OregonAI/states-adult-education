"""The part of src/states/kansas.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks, a category-page and h2-title reading of the Board's pages, a multi-rule identity check and a rule version rule: docs/research/kansas-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/kansas.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_rule": "eb7709b28759da946cd6c2206b8217f4cd52862e16a5baf0ba8d22d0b9468362",
    "_check_statute": "231d15df9852f5ca9da4e7deeb362f2daf1b6bc7a36a6477d0349dfcfa806ebd",
    "_link_target": "912def3fa53453bc0411771fd997852a99e2567097ba267b9f4cca32ecb8c777",
    "ksa_html_to_text": "a45bde23f0fed3130b8d90392aa00ccd433fa4828a7ef85615c455ea7ef557dc",
}
UNCHANGED_CONSTANTS = {
    "_KAR_NUMBER": "10cb4a72ba79cd42bb5ead9669f2126f758bde765905c40491a757b09afcc8a7",
    "_SKIP_CLASSES": "2b7568d19c74c575192cc800caf0175bf0fdf4520a1c84678f01422c66f2419f",
    "_STAT_NUMBER": "1ec875d2695798cedc38fd9c5348d7806791a8b85d8516707695735324ecaa7e",
}


def _text():
    return (ROOT / "src" / "states" / "kansas.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/kansas-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "kansas-adult-education-and-sources.md").is_file()

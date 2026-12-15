"""The part of src/states/virginia.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks and does not carry the Perkins plan reader, the Board's guideline checks or the sliced statute notes: docs/research/virginia-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/virginia.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_first_line": "7e5af3802fb81bb50353aafe6e35af483c03e7febd776b0cb208b331ee707535",
    "_cut": "ff61825fa755daeac89e4d708deb29ba799ced194560cf430ac7d90827782ed7",
    "admincode_to_text": "4ca4e1b613f92a1e4e82a342334b3cd2d19ad65a395f8074c4367b536daeccbc",
    "code_to_text": "5ff963887c8f937350ecfaec67b11fe337dd17ca3e02899d80e61d1be9e85b87",
    "effective_date": "5c48d6247885ebe65a824cc6283e00b1b6496aab61d3a68cea247d94187b618c",
}
UNCHANGED_CONSTANTS = {
    "_EFF": "7a492e9e0fb758ffe812ffea60807575d55596ad8122d6c79f94654c31b0049b",
    "_RULE_HEAD": "4f4264769f16941c9eda94010478a4bb7221cf4cda6f3bff8c8aa73f0d5da3f4",
}


def _text():
    return (ROOT / "src" / "states" / "virginia.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/virginia-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "virginia-adult-education-and-sources.md").is_file()

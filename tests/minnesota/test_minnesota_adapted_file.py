"""The part of src/states/minnesota.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks and cuts one section from the Revisor's page for a whole chapter, with its own section identity check, and does not carry the rule, Minnesota State and Perkins readers: docs/research/minnesota-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/minnesota.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_not_yet_operative": "89b25bfd25ed5b77e9cca1015356f12fdf3a848a4d46eea9ad44b48a3be0c3b5",
    "_refuse": "dbb28c8689af32ebb0d5647f7b3cfeb4f1bfbe60ccdd3ac0fbc543946b6271c2",
    "_render": "0a8ae488d7c56813a139385165306c956e278d965040b281b3880c8712a46a68",
    "revisor_to_text": "e4fb98f115d12270020bbe075df2bc7469bd0eec13fc12670df17c234365b738",
    "slice_lines": "0657a3812ccdbf3e0319161643d3f1594ea0a90d2a5db742af2769b4a7e0ea80",
}
UNCHANGED_CONSTANTS = {
    "_EDITION": "10ca3d717ce55c53f96ae75303fa860ff336daf365af103060d9224d6927bc86",
    "_GLUE": "0f6224164f231871eaad95b3f68177595caf6ca91f6ba4d3c06c92f08990e3e7",
    "_MONTHS": "5b763e1dc203dbafb1ffa840e64655dc9ed8bedda05383175dde42f3ca76ce76",
    "_OPERATIVE": "f68a9c4a464c7e291338024e0a9d71aedcba021d6bd739a7e29fc60592f26e1f",
    "_STATUTE": "890ed2677eaf4748bcbf6cdfeadde826ade13145fae244875da92a2e5ad57479",
}


def _text():
    return (ROOT / "src" / "states" / "minnesota.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/minnesota-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "minnesota-adult-education-and-sources.md").is_file()

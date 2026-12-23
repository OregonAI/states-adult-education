"""The part of src/states/missouri.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II reader's hooks and drops the
Perkins plan reader, docs/research/missouri-adult-education-and-sources.md), so it is not a row of src/COPIED.md; this test is its
integrity check. Each function and constant below is hashed as source text. The literal hashes were computed from
OregonAI/states-career-technical-education src/states/missouri.py at a4bc969, and for `_rows` at a693ccf (its #155, which passes
the recorded clearances), not from this repo's file, so a change to one of them fails
here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
REFRESHED = {"_rows": "a693ccf"}
UNCHANGED = {
    "_check_rule": "82a48c090a64e64b35e5e30c0e4d662ad15efd6a8db14e699ae2057a61dd7344",
    "_check_statute": "c7e7e34ee569ec5b4191b3cbe84068d476b43f4787dbef6d2f0212971626e7a3",
    "_history": "30fee5b521c64d94dff48e18b2fc4dd180c456c648ea6d11022c8e449cfbfaf1",
    "_is_section_block": "3a1a9b1ecd3a1e8315306d0db940d3628f7c58549378fab9ae90171fe9d73ef7",
    "_paragraph_end": "4e7f099335e76a6a2360e62fc0a3f5650af0eb9ced955d194bb269e19712a194",
    "_paragraphs": "7c367119dfdf5a55f99d81703347300cebd564cb8e0280253b9f8f79ba00a154",
    "_rows": "82fcf74261e3f373f76383982dc284f13899cd773b4fefe2699f13cd6c310a6e",
    "rule_pdf_to_text": "d4fa763688d41656c86f4575fa122045d55186f1cf1675e0013b0e5c3f6ddeb1",
    "statute_html_to_text": "0ebcc667b430703fc719a29afcebae08960039c23ae53be578f9c6b54bd66c9c",
}
UNCHANGED_CONSTANTS = {
    "FRAME": "e3204213bcf9419880072851315b0f529bc70dec25dd017c36bb32342e032857",
    "_ANNOTATION": "dec41b00275e202f4d7d42f9998f0b0f6d037ef3e4fc49e75c25d5aaea3503bc",
    "_CITE": "1f28ce4ae9f52ffb2bdbaeea15b7d64df9d87c783d821773b3d6e789ef5769c2",
    "_EFFECTIVE": "d7589db85499af0f834cf76158380c7941f8ee5d379145bbaf00862269ddfc33",
    "_FURNITURE": "163ba4220ce0093d21325dc98fce5fe1ad0a257a30be07ddef57b3ff4db1900e",
    "_HISTORY_OPENS": "2af947c5b55d4746785198a3e6c44fd0daa636d9885d1df8105b3b91878b5080",
    "_MONTH": "ae096f6327da2d615eab625da8a8e277b7b891cfcf0dab7eab509767978d0bfd",
    "_ORIGINAL": "b9b49350e62ad38ac12eb6af1730bee23e786d24b2db65cb3bf80a13739d3d6c",
    "_PAGE_DATE": "1e45ccbb645064ee1490e5a2a5707091b8ccc601d50ad380f88b06f8c6c867f4",
}
UNCHANGED_CLASSES = {
    "_Row": "c3f733ffa17a5983354878826b50edecebaf2e6964cef30e57778e37b84c7074",
}


def _text():
    return (ROOT / "src" / "states" / "missouri.py").read_text()


@pytest.mark.parametrize("name", sorted(UNCHANGED))
def test_a_function_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED[name], (
        f"{name} differs from corpus 1 at {REFRESHED.get(name, CORPUS_1_COMMIT)}: fix it there first")


@pytest.mark.parametrize("name", sorted(UNCHANGED_CLASSES))
def test_a_class_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.ClassDef)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED_CLASSES[name], f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first"


@pytest.mark.parametrize("name", sorted(UNCHANGED_CONSTANTS))
def test_a_constant_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {ast.unparse(n.targets[0]): ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.Assign)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED_CONSTANTS[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def test_the_file_names_the_corpus_1_commit_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = _text().splitlines()[0]
    assert CORPUS_1_COMMIT in first and "docs/research/missouri-adult-education-and-sources.md" in first

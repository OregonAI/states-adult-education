"""The part of src/states/indiana.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II reader's hooks and a DWD page reader, and drops the Perkins plan reader: docs/research/indiana-adult-education-and-sources.md), so it is not a
row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/indiana.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_blocks": "22e47d39edac7a4f27a0ad09a12b3102a45596abeefc73ea2b875d38b6ad744c",
    "_check_statute": "52cf97d58c9b9ec182cc2b224fa09f4cdedf493ac2c146e0306dfe1977a7b6c8",
    "_section_headings": "5cd2b7ed8861918a0bbdc27e7120122325fcbe12b17425f0da0c4c3a9b7396a0",
    "statute_html_to_text": "b5b82c0d393018a4ace3d1c39006981299afc8a44312eee7412069ce6dba3d1e",
}
UNCHANGED_CONSTANTS = {
    "_BLOCK": "c7e8047ca6e541081cb1e8abece92959a0082e0a41d3632ed146e0784c8624a9",
    "_CHAPTER": "e1dc10069d06202accf88ee4e9c474fd75fa161daaccc52143864c1cfe8d8267",
    "_HEADING": "c39e76b5076e2f6e07af80e85c18db7a71da1b0ab6f6ef726d1a7a599f971cf9",
    "_NUM": "0731137e29af0d10f78ee192a52a3047a5b4ebd68741b0db972d3465dbf1494f",
    "_PARAGRAPH": "c1582ff009b92201c964ea5d5b55a4be107019f564f19898630e0207b1768f85",
    "_RANGE": "8f089cdd61e7cf15ab92cb443f25f7cce04f722ef4e7cadb2d1b1ee462b21474",
    "_SECTION": "4e55d8b44901bd1ceedd2863f5e1b1a9fad8cdfcf4d169fd8715102cc4a57575",
    "_SECTION_HEADING": "f6c4b151cbc6562b250179b7638d7cf3615dcc1fb79d4d908f576f905affe822",
    "_SPAN": "583d48e3032627f3962382768e7a21e1f7a4249e5600473dfed8a21bddce4a1b",
}


def _text():
    return (ROOT / "src" / "states" / "indiana.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/indiana-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "indiana-adult-education-and-sources.md").is_file()

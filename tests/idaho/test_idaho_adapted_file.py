"""The part of src/states/idaho.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II hooks and a reader of the Division's adult education page, and does not carry the Perkins plan, the Assignment Credential Manual or the PDF slice readers: docs/research/idaho-adult-education-and-sources.md),
so it is not a row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/idaho.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_section": "a89c8d7e69c65e101daab73a3ebdfc91b8f8bc2b8170934a6043cafcb4ef50b6",
    "_norm": "2227d6e742cfc925808dc6400b6c019e2891ec8d6b5b93643e40427c0302b92d",
    "_text_line": "b78e3569a47d612c5e6c388ddcd9928b34928e2fc10f50bdca1711e468a60596",
    "idc_html_to_text": "4feeeb5fe55f0a11ee935aceda5eca79fda7ede2d862cf10567c460f73c04c8f",
}
UNCHANGED_CONSTANTS = {
    "_PAGE_FURNITURE": "b2a8a722b53be3bab3a26763832ef7addd0abb4a95f2ed47760da6ef1d336591",
    "_SECTION_CITE": "e67def6a8ff6798581e2f42adc17724576571bd27304b9dd393a7d0841c1d06d",
}


def _text():
    return (ROOT / "src" / "states" / "idaho.py").read_text()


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
    assert CORPUS_1_COMMIT in first and "docs/research/idaho-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "idaho-adult-education-and-sources.md").is_file()

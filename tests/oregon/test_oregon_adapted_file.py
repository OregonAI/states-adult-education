"""The part of src/states/oregon.py that is corpus 1's, unchanged. The file is adapted (it gains Title II and agency-page
readers: docs/research/oregon-title-ii-and-sources.md), so it is not a row of src/COPIED.md; this test is its integrity check.
Each function below is hashed as source text. The literal hashes were computed from OregonAI/states-career-technical-education
src/states/oregon.py at a4bc969 (not from this repo's file), so a change to one of these functions fails here; the
change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3: fixes found here go back to corpus 1 as issues)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "ors_html_to_text": "fc59e646732f520d2f13dd3950b302215b6fbafe06955a69214b180347354799",
    "_body_headings": "e7258b72eb7b5a3b2e9e0751d75c66603ba816710d489c73a942ab1e54e071b9",
    "slice_chapter": "e7462475cc99eb3f6f491d077afd343f5f10037772ca46642e120ebcfc75db5a",
    "oar_html_to_text": "4b5b2d4fcf4b470628f959bc693b31f1070a1200d276e2ddbd4c99823dfab2fe",
    "_check_rule": "a3d97bb910538def6689f9686ffd8684d9052b46eddf047fd6c92bd657bb5214",
    "_rule_effective_date": "85145357ee6191b70e0a7adf791cb6455c5399f1247b1bff3e9e922f98ced246",
    "_not_yet_operative": "89b25bfd25ed5b77e9cca1015356f12fdf3a848a4d46eea9ad44b48a3be0c3b5",
    "_check_statute_slice": "8e6cf983fa266dde762ac3f86e3514e78278b8c1d69e351a712ae2e8d509d052",
    "_check_statute_chapter": "8860af3c940f88fd03e3f072f0ff33eb669a8559cf6c2c329fefe03b3beb545e",
}

# Corpus 1's module-level assignments, hashed the same way: a constant such as an edition date is as much corpus 1's text
# as a function is.
UNCHANGED_CONSTANTS = {
    "_HEADING": "d533c0dc22636fb4db438a406b9c20ca0dcecd55754987cce7de91878e437b3e",
    "_BOOKMARK": "f5405bd1791b241e2ec341ef9a7012e9795928286fc2b5ede501d6cfceb481cc",
    "_RULE_NUMBER": "34c8fd2525f5858ddda8c2c849abca2d5ce25f87ad2d3fa83891a2e568432d2e",
    "_DIVISION": "986f1252b023746718a62bda04e33e9d29114219beb9384442b64219253f19e4",
    "_ENTRY_DATE": "18b510918eea2677b483282bab8238eb22acedd5bcc030688d29f075c535abfe",
    "_ENTRY_DATE_LONG": "32f07a8e507154d22f499d7b428799a4826db26bd69547604be78505a3ccd543",
    "_EDITION": "93d1c1428aca0716621852fb825f20f6f9cb0664b69271e80de273ca14e1c48d",
    "_MONTHS": "5b763e1dc203dbafb1ffa840e64655dc9ed8bedda05383175dde42f3ca76ce76",
    "_OPERATIVE": "f68a9c4a464c7e291338024e0a9d71aedcba021d6bd739a7e29fc60592f26e1f",
    "_ORS_CITATION": "81718718e3aa175bf52f96558025448d961c11eeefb122d3237be2a615731d10",
    "_ORS_CHAPTER": "b67ce4c288fdb394cd68cae1a107cd4c79057ba60d2b3ba964616e93334ef17e",
}


def _functions():
    text = (ROOT / "src" / "states" / "oregon.py").read_text()
    return {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}


@pytest.mark.parametrize("name", sorted(UNCHANGED))
def test_a_function_taken_from_corpus_1_is_still_corpus_1s_text(name):
    assert hashlib.sha256(_functions()[name].encode()).hexdigest() == UNCHANGED[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def _assignments():
    text = (ROOT / "src" / "states" / "oregon.py").read_text()
    return {ast.unparse(n.targets[0]): ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.Assign)}


@pytest.mark.parametrize("name", sorted(UNCHANGED_CONSTANTS))
def test_a_constant_taken_from_corpus_1_is_still_corpus_1s_text(name):
    assert hashlib.sha256(_assignments()[name].encode()).hexdigest() == UNCHANGED_CONSTANTS[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def test_the_file_names_the_corpus_1_commit_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = (ROOT / "src" / "states" / "oregon.py").read_text().splitlines()[0]
    assert CORPUS_1_COMMIT in first and "docs/research/oregon-title-ii-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "oregon-title-ii-and-sources.md").is_file()

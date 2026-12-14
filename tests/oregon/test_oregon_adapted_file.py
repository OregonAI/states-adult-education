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


def _functions():
    text = (ROOT / "src" / "states" / "oregon.py").read_text()
    return {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}


@pytest.mark.parametrize("name", sorted(UNCHANGED))
def test_a_function_taken_from_corpus_1_is_still_corpus_1s_text(name):
    assert hashlib.sha256(_functions()[name].encode()).hexdigest() == UNCHANGED[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def test_the_file_names_the_corpus_1_commit_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = (ROOT / "src" / "states" / "oregon.py").read_text().splitlines()[0]
    assert CORPUS_1_COMMIT in first and "docs/research/oregon-title-ii-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "oregon-title-ii-and-sources.md").is_file()

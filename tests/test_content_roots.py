"""Seam: src.ingest.doc_path over this repo's real corpus.yml: each of the six types of docs/spec.md lands in its own folder,
one folder per state inside it, and a type this corpus does not hold (corpus 1's perkins_plan, executive_order) has no place."""
from pathlib import Path

import pytest

from src import ingest as ing

ROOT = Path(__file__).resolve().parent.parent
SIX = {"statute": "statutes", "rule": "rules", "policy": "policies", "procedure": "procedures",
       "title_ii_plan": "title-ii-plans", "grant_competition": "grant-competitions"}


@pytest.mark.parametrize("doc_type, folder", sorted(SIX.items()))
def test_a_document_lands_at_type_folder_state_id(doc_type, folder):
    src = {"id": "or-x", "doc_type": doc_type, "jurisdiction": "oregon"}
    assert ing.doc_path(src) == ROOT / folder / "oregon" / "or-x.md"


@pytest.mark.parametrize("doc_type", ["perkins_plan", "executive_order"])
def test_a_type_of_corpus_1_that_this_corpus_does_not_hold_has_no_content_root(doc_type):
    with pytest.raises(ValueError, match="no content root"):
        ing.doc_path({"id": "or-x", "doc_type": doc_type, "jurisdiction": "oregon"})


def test_the_six_folders_are_the_ones_the_rules_file_names():
    rules = (ROOT / ".claude" / "rules" / "documents.md").read_text(encoding="utf-8")
    for folder in SIX.values():
        assert f'"{folder}/**"' in rules, folder

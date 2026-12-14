"""Seam: the tests copied from corpus 1 that cannot run here, and the record of why (`tests/not_carried.py`, loaded by the
root `conftest.py`). The copied test files stay corpus 1's bytes (`src/COPIED.md`); a test that needs a document or a state
module this corpus does not hold is skipped by name, with its reason, never edited and never deleted. This test keeps that
list honest: every entry is a real test of a copied file, has a reason that names what is missing, is listed in
`docs/research/12-framework-adaptations.md`, and the skip actually happens."""
import re
import subprocess
import sys
from pathlib import Path

import pytest

from not_carried import NOT_CARRIED, reason_for

ROOT = Path(__file__).resolve().parent.parent


def collected() -> set:
    r = subprocess.run([sys.executable, "-m", "pytest", "tests", "--collect-only", "-q", "-p", "no:cacheprovider"],
                       cwd=ROOT, capture_output=True, text=True)
    return {l.strip() for l in r.stdout.splitlines() if l.startswith("tests/") and "::" in l}


def test_every_entry_is_a_test_that_exists_in_a_copied_test_file():
    assert set(NOT_CARRIED) <= collected()


def test_every_entry_says_what_is_missing_here():
    for node, why in NOT_CARRIED.items():
        assert re.search(r"corpus 1's [\w -]+ (snapshot|seed file|state module|module and snapshots)", why), node


def test_every_entry_is_listed_in_the_adaptations_record():
    text = (ROOT / "docs" / "research" / "12-framework-adaptations.md").read_text(encoding="utf-8")
    missing = [n for n in NOT_CARRIED if n.split("::", 1)[1] not in text]
    assert missing == []


def test_the_lookup_names_an_entry_and_nothing_else():
    node = next(iter(NOT_CARRIED))
    assert reason_for(node) == NOT_CARRIED[node]
    assert reason_for(node + "x") is None
    assert reason_for("tests/test_domain.py::test_every_tag_has_a_description[hse]") is None


def test_a_listed_test_is_skipped_with_its_reason_and_an_unlisted_one_still_runs():
    node = "tests/test_pdf_panels.py::test_no_line_joins_a_program_of_one_list_with_the_other"
    r = subprocess.run([sys.executable, "-m", "pytest", node, "tests/test_domain.py::test_every_tag_has_a_description",
                        "-q", "-rs", "-p", "no:cacheprovider"], cwd=ROOT, capture_output=True, text=True)
    assert "1 skipped" in r.stdout and "SKIPPED" in r.stdout and "corpus 1" in r.stdout, r.stdout[-600:]
    assert "14 passed" in r.stdout, r.stdout[-600:]

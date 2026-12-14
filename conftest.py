"""Skips, by name and with a stated reason, the tests copied from corpus 1 that need a document or a state module this
corpus does not hold (tests/not_carried.py). At the repo root so `pytest.ini` makes it load for every run of `tests/`."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent / "tests"))

from not_carried import reason_for  # noqa: E402


def pytest_collection_modifyitems(config, items):
    for item in items:
        why = reason_for(item.nodeid)
        if why:
            item.add_marker(pytest.mark.skip(reason=why))

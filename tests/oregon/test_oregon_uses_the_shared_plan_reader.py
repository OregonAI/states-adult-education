"""Seam: src.states.oregon hooks against src.title_ii_plan, the reader Washington, Massachusetts and Indiana share.
Oregon holds no second copy of it: its Title II hooks hand the node bytes, the marker `or-node` and the seed entry to the shared
module and return what it returns. (The documents themselves are held byte-equal by `src/ingest.py --check`.)"""
import ast
from pathlib import Path

import pytest

from src import title_ii_plan as t2
from src.states import oregon

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "oregon"
NODES = sorted(FIX.glob("portal-title-ii-*.html"))
COPY = {"_node_to_text", "title_ii_to_text", "_check_title_ii", "_PLAN_CYCLE", "_NOT_SAVED", "_NODE", "_TITLE_II_NOTES"}


def test_oregons_merged_snapshots_are_marked_or_node():
    assert oregon.MARKER == "or-node"


@pytest.mark.parametrize("path", NODES, ids=lambda p: p.name)
def test_a_node_reads_as_the_shared_reader_reads_it(path):
    raw = path.read_bytes()
    assert oregon.to_text(raw, "html", "title_ii_plan", None, "wioaplans.dol.gov") == t2.title_ii_to_text(raw, "or-node")


def test_oregons_notes_and_cycle_are_the_shared_ones():
    src = {"doc_type": "title_ii_plan"}
    assert oregon.notes(src, "html", "") is t2.NOTES
    text = t2.title_ii_to_text(NODES[0].read_bytes(), "or-node")
    assert oregon.source_version(text, "title_ii_plan", "html") == t2.source_version(text) == "PYs 2026-2027 (Mod)"


def test_the_oregon_module_defines_none_of_the_duplicated_reader():
    tree = ast.parse((ROOT / "src" / "states" / "oregon.py").read_text())
    names = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    names |= {ast.unparse(t) for n in tree.body if isinstance(n, ast.Assign) for t in n.targets}
    assert not names & COPY

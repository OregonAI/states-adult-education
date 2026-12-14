"""Seam: src.build_graph. `_meta/graph.json` is the node/edge file the toolkit reads (it never writes one), built from the
documents' frontmatter. `--check` must fail when the committed file is stale: without it a document is added and
`resolve_citation` silently stops finding it."""
import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

from src import build_graph as bg

ROOT = Path(__file__).resolve().parent.parent


def test_the_repos_own_graph_is_current():
    r = subprocess.run([sys.executable, "-m", "src.build_graph", "--check"], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_a_tree_with_no_document_builds_an_empty_graph_for_this_corpus():
    g = bg.build()
    assert g["corpus"] == "states-adult-education"
    assert (g["n_nodes"], g["n_edges"], g["n_edges_external"]) == (len(g["nodes"]), len(g["edges"]), 0)


def test_an_edge_to_a_citation_string_is_external_and_counted_apart():
    fm = {"id": "or-a", "relationships": {"references_external": ["34 CFR 463"], "related": ["or-b"]}}
    assert bg.edges_for(fm) == [{"from": "or-a", "type": "references_external", "to": "34 CFR 463"},
                                {"from": "or-a", "type": "related", "to": "or-b"}]


def test_check_fails_on_a_stale_graph_and_passes_on_a_current_one(tmp_path, monkeypatch, capsys):
    out = tmp_path / "graph.json"
    monkeypatch.setattr(bg, "CONFIG", SimpleNamespace(id="x", graph_path=out), raising=False)
    monkeypatch.setattr(bg, "content_files", lambda cfg: [])
    monkeypatch.setattr(bg, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["build_graph.py"])
    bg.main()                                                    # writes it
    assert json.loads(out.read_text())["n_nodes"] == 0
    monkeypatch.setattr(sys, "argv", ["build_graph.py", "--check"])
    bg.main()                                                    # current: returns
    out.write_text(out.read_text().replace('"n_nodes": 0', '"n_nodes": 7'))
    try:
        bg.main()
    except SystemExit as e:
        assert e.code == 1
    else:
        raise AssertionError("a stale graph must fail --check")

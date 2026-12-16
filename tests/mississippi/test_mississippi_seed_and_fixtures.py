"""The fixtures in tests/fixtures/mississippi-title-ii are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot holds):
a test that read a doctored fixture would prove nothing about the source. The seed list's own shape for mississippi (ids, plan titles, stubs)."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "mississippi-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "mississippi.yml").read_text(encoding="utf-8"))
ENTRIES = SEED["sources"]
FORMS_NAMES = ['certifications', 'assurances', 'representative', 'gepa-1', 'gepa-2', 'gepa-3', 'pointer']


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "ms-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "ms-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "ms-title-ii-plan-forms.html").read_bytes()
    for name in FORMS_NAMES:
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_every_id_starts_with_the_states_code_and_is_unique():
    ids = [e["id"] for e in ENTRIES]
    assert len(ids) == len(set(ids))
    assert all(i.startswith("ms-") or i.startswith("watch-ms-") for i in ids)
    assert all(e["jurisdiction"] == "mississippi" for e in ENTRIES)


PLAN_LABEL = {"b5b-i": r"III\. b\. 5\. B\. i\. ", "b5b-ii": r"III\. b\. 5\. B\. ii\. ", "a": r"a\. ", "b": r"b\. ", "c": r"c\. ", "d": r"d\. ",
              "e1": r"e\. 1\. ", "e2": r"e\. 2\. ", "f": r"f\. "}


def test_a_single_node_plan_entrys_title_is_the_items_heading_the_portal_prints_not_a_line_of_the_answer():
    plan = {e["id"].split("title-ii-plan-")[1]: e for e in ENTRIES if e["doc_type"] == "title_ii_plan"}
    assert set(plan) == set(PLAN_LABEL) | {"forms", "indicators"}
    for item, label in PLAN_LABEL.items():
        assert re.match(label, plan[item]["title"]), (item, plan[item]["title"])
        assert len(plan[item]["title"]) < 400


def test_every_stub_names_what_would_lift_it_and_has_an_issuing_body_and_no_document():
    for e in ENTRIES:
        if e.get("stub"):
            assert "Lift:" in e["stub_reason"] and e["issuing_body"], e["id"]
            assert not (ROOT / "_meta" / "snapshots" / f"{e['id']}.txt").exists(), e["id"]

"""The fixtures in tests/fixtures/south-carolina-title-ii are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot holds):
a test that read a doctored fixture would prove nothing about the source. The seed list's own shape for south-carolina (ids, plan titles, stubs)."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "south-carolina-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "south-carolina.yml").read_text(encoding="utf-8"))
ENTRIES = SEED["sources"]
FORMS_NAMES = ['certifications', 'assurances', 'representative', 'gepa-1', 'pointer']


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "sc-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "sc-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "sc-title-ii-plan-forms.html").read_bytes()
    for name in FORMS_NAMES:
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_every_id_starts_with_the_states_code_and_is_unique():
    ids = [e["id"] for e in ENTRIES]
    assert len(ids) == len(set(ids))
    assert all(i.startswith("sc-") or i.startswith("watch-sc-") for i in ids)
    assert all(e["jurisdiction"] == "south-carolina" for e in ENTRIES)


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


def test_the_plan_the_code_chapter_and_two_regulations_are_held_and_nothing_from_the_department_of_educations_hosts_has_a_snapshot_or_a_document():
    """The Department of Education's User Agreement forbids copying its materials: not decided, so ed.sc.gov is stubbed. The Legislature's disclaimer ("personal, not commercial, uses") is
    covered by the owner's ruling of 2026-12-15 for statutes and rules: the Code chapter and the regulations are held and the sentence is printed in their notes."""
    held = [e for e in ENTRIES if not e.get("stub") and not e.get("watch_only")]
    assert {e["doc_type"] for e in held} == {"title_ii_plan", "statute", "rule"}
    assert sorted(e["id"] for e in held if e["doc_type"] != "title_ii_plan") == ["sc-code-59-43", "sc-reg-43-237-1", "sc-reg-43-259"]
    assert all(e["url"].startswith(("https://wioaplans.dol.gov/", "https://www.scstatehouse.gov/")) for e in held)
    for e in ENTRIES:
        if "ed.sc.gov" in e["url"]:
            assert e.get("stub"), e["id"]
            assert not list(SNAP.glob(f"{e['id']}.*")), e["id"]
            assert not list(ROOT.glob(f"*/south-carolina/{e['id']}.md")), e["id"]
        if "scstatehouse.gov" in e["url"]:
            assert not e.get("stub") and "stub_reason" not in e, e["id"]
            assert (SNAP / f"{e['id']}.txt").is_file() and list(ROOT.glob(f"*/south-carolina/{e['id']}.md")), e["id"]


def test_the_two_regulations_are_slices_of_the_chapter_file_and_the_unsure_ones_are_left_out_with_the_reason():
    regs = {e["id"]: e for e in ENTRIES if e["id"].startswith("sc-reg-")}
    assert set(regs) == {"sc-reg-43-237-1", "sc-reg-43-259"}
    assert all(e["slice"]["section_start"].startswith(e["citation"].split()[3].replace("-", "–")) for e in regs.values())
    left_out = " ".join(" ".join(x["text"].split()) for x in SEED["left_out"])
    for number in ("43-229", "43-234", "43-265"):
        assert number in left_out
    assert "none is held, because its subject is not adult education or high school equivalency" in left_out


def test_every_stub_quotes_the_words_the_host_printed_and_names_the_lift():
    for e in ENTRIES:
        if not e.get("stub"):
            continue
        reason = e["stub_reason"]
        assert "ed.sc.gov" in e["url"], e["id"]
        assert "You may not modify, copy, reproduce, republish, upload, post, transmit or distribute" in reason, e["id"]
        assert "Lift:" in reason, e["id"]

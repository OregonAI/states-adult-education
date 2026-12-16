"""The fixtures in tests/fixtures/west-virginia-title-ii and tests/fixtures/west-virginia are unchanged bytes of the committed snapshots (or of the nodes the forms
snapshot holds): a test that read a doctored fixture would prove nothing about the source. The seed list's own shape for west-virginia (ids, plan titles, the plan cycle,
stubs), and the notices rule: nothing from wvde.us, whose Terms of Use limit its text to non-commercial use, has a snapshot or a document."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "west-virginia-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "west-virginia.yml").read_text(encoding="utf-8"))
ENTRIES = SEED["sources"]
FORMS_NAMES = ['certifications', 'assurances', 'representative', 'gepa-1', 'pointer']


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "wv-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "wv-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "wv-title-ii-plan-forms.html").read_bytes()
    for name in FORMS_NAMES:
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_code_section_fixture_is_the_committed_snapshot():
    assert (ROOT / "tests/fixtures/west-virginia/wv-code-18b-2b-2.html").read_bytes() == (SNAP / "wv-code-18b-2b-2.html").read_bytes()


def test_every_id_starts_with_the_states_code_and_is_unique():
    ids = [e["id"] for e in ENTRIES]
    assert len(ids) == len(set(ids))
    assert all(i.startswith("wv-") or i.startswith("watch-wv-") for i in ids)
    assert all(e["jurisdiction"] == "west-virginia" for e in ENTRIES)


PLAN_LABEL = {"b5b-i": r"III\. b\. 5\. B\. i\. ", "b5b-ii": r"III\. b\. 5\. B\. ii\. ", "a": r"a\. ", "b": r"b\. ", "c": r"c\. ", "d": r"d\. ",
              "e1": r"e\. 1\. ", "e2": r"e\. 2\. ", "f": r"f\. "}


def test_a_single_node_plan_entrys_title_is_the_items_heading_the_portal_prints_not_a_line_of_the_answer():
    plan = {e["id"].split("title-ii-plan-")[1]: e for e in ENTRIES if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")}
    assert set(plan) == set(PLAN_LABEL) | {"forms", "indicators"}
    for item, label in PLAN_LABEL.items():
        assert re.match(label, plan[item]["title"]), (item, plan[item]["title"])
        assert len(plan[item]["title"]) < 400


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle_and_that_it_is_combined():
    plan = [e for e in ENTRIES if e["doc_type"] == "title_ii_plan"]
    assert len(plan) == 11
    for e in plan:
        assert e["identity_text"] == "West Virginia PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]
    assert [e["url"] for e in ENTRIES if e.get("watch_only")] == ["https://wioaplans.dol.gov/node/585441"]


def test_the_seventeen_nodes_hold_fifteen_title_ii_nodes_and_the_forms_name_five():
    forms = next(e for e in ENTRIES if e["id"] == "wv-title-ii-plan-forms")
    assert len([forms["url"], *forms["bundle_urls"]]) == 5
    nodes = [e["url"] for e in ENTRIES if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")] + forms["bundle_urls"]
    assert len(nodes) == len(set(nodes)) == 15 and all(n.startswith("https://wioaplans.dol.gov/node/") for n in nodes)


def test_every_stub_names_what_would_lift_it_and_has_an_issuing_body_and_no_document():
    for e in ENTRIES:
        if e.get("stub"):
            assert "Lift:" in e["stub_reason"] and e["issuing_body"], e["id"]
            assert not list(SNAP.glob(f"{e['id']}.*")), e["id"]
            assert not list(ROOT.glob(f"*/west-virginia/{e['id']}.md")), e["id"]


def test_nothing_from_a_host_that_prints_a_noncommercial_notice_has_a_snapshot_or_a_document_and_each_stub_quotes_the_printed_words():
    """The notices rule: wvde.us (Terms of Use: 'You may download material displayed on this site for non-commercial purposes only')."""
    stubs = [e for e in ENTRIES if "wvde.us" in e["url"]]
    assert len(stubs) == 4
    for e in stubs:
        assert e.get("stub"), e["id"]
        assert "You may download material displayed on this site for non-commercial purposes only" in e["stub_reason"], e["id"]
        assert "Lift:" in e["stub_reason"]
    held = [e for e in ENTRIES if not e.get("stub") and not e.get("watch_only")]
    assert not any("wvde.us" in e["url"] for e in held)
    assert not list(SNAP.glob("wv-ae-*"))


def test_west_virginia_holds_no_word_file_so_no_table_alt_text_note_is_needed():
    assert not list(SNAP.glob("wv-*.docx"))

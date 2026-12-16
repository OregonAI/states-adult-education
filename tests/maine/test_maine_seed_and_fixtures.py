"""Maine's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, every title is the
heading its node prints, the statute is the whole chapter, the one rule the toolkit cannot read is a stub with its reason, and every fetched address is recorded."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "maine"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "maine.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "me-title-ii-plan-c.html", "portal-title-ii-indicators.html": "me-title-ii-plan-indicators.html",
             "hse-page.html": "me-doe-ae-hse.html", "grants-page.html": "me-doe-ae-grants.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "me-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-q4"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Maine PYs 2024-2027" and "combined-plan" not in e["tags"]


def test_each_single_node_title_is_the_heading_line_its_node_prints_not_the_first_line_of_the_answer():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        heading = t2.node_to_text((SNAP / f"{e['id']}.html").read_bytes()).splitlines()[1]
        assert e["title"] == heading, e["id"]


def test_the_statute_is_the_whole_chapter_from_the_legislatures_pdf():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute"]
    assert [e["id"] for e in statutes] == ["me-mrs-20-a-ch315"] and statutes[0]["url"].endswith("title20-Ach315.pdf") and not statutes[0].get("slice")


def test_the_four_word_rules_are_held_and_the_legacy_doc_is_a_stub_with_its_reason():
    rules = {e["id"]: e for e in seed()["sources"] if e["doc_type"] == "rule"}
    assert set(rules) == {f"me-doe-rule-{n}" for n in (221, 222, 225, 229, 230)}
    assert [r["id"] for r in rules.values() if r.get("stub")] == ["me-doe-rule-222"]
    stub = rules["me-doe-rule-222"]
    assert stub["format"] == "doc" and stub["issuing_body"] and "legacy" in stub["stub_reason"] and "Lift" in stub["stub_reason"]


def test_every_source_is_on_an_official_maine_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "www.maine.gov", "www.mainelegislature.org"}


def test_left_out_records_the_five_classes_the_notice_the_g6_scan_and_the_unprinted_addresses():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "claims a copyright in its codified statutes", "Schoology", "providers list"):
        assert needle in flat

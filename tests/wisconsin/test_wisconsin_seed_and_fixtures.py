"""Wisconsin's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan is the newest the portal maps (no 2026 plan),
the Title II nodes are all named, each plan document's title is its node's heading, and the blank forms are stubs that say what lifts them."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "wisconsin-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "wisconsin.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "wi-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "wi-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "wi-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_rule_fixture_is_the_committed_snapshot():
    assert (ROOT / "tests/fixtures/wisconsin/legis-pi-5-03.html").read_bytes() == (SNAP / "wi-pi-5-03.html").read_bytes()


def test_every_title_ii_address_is_a_portal_node_and_the_sixteen_nodes_are_all_named():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 16 and len(entries) == 11
    assert "https://wioaplans.dol.gov/node/492921" not in addresses


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle():
    plan = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    for e in plan:
        assert e["identity_text"] == "Wisconsin PYs 2024-2027" and "combined-plan" in e["tags"]
    assert [e["url"] for e in seed()["sources"] if e.get("watch_only") and "wioaplans" in e["url"]] == ["https://wioaplans.dol.gov/node/452161"]


def test_each_plan_documents_title_is_the_heading_line_of_its_node():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        raw = (SNAP / f"{e['id']}.html").read_bytes()
        assert e["title"] == t2.node_to_text(raw).splitlines()[1], e["id"]


def test_every_stub_names_what_would_lift_it_and_none_has_a_document():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 6
    for e in stubs:
        assert "Lift:" in e["stub_reason"], e["id"]
        for root in ("statutes", "rules", "policies", "procedures"):
            assert not (ROOT / root / "wisconsin" / f"{e['id']}.md").exists()


def test_wisconsin_holds_no_word_file_so_no_table_alt_text_note_is_needed():
    assert not list(SNAP.glob("wi-*.docx"))


def test_the_refused_node_the_refusal_and_the_dead_lead_are_recorded_by_address_and_status():
    flat = " ".join(" ".join(i["text"] for i in seed()["left_out"]).split())
    assert "https://wioaplans.dol.gov/node/492921" in flat and "Narrative not saved yet." in flat
    assert "https://dpi.wi.gov/ged" in flat and "HTTP 403" in flat
    assert "2026-WI-Assessment-Policy.pdf" in flat and "HTTP 404" in flat
    assert not (ROOT / "statutes" / "wisconsin").exists()


def test_the_chapter_stub_names_both_ways_the_chapter_could_have_been_read():
    stub = next(e for e in seed()["sources"] if e["id"] == "wi-tcs-3")
    assert stub["stub"] and "window" in stub["stub_reason"] and "XEmployed part-timeY" in stub["stub_reason"]

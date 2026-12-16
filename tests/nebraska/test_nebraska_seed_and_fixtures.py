"""Nebraska's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan is the newest the portal maps (no 2026 plan),
the Title II nodes are all named, each plan document's title is its node's heading, and the blank forms are stubs that say what lifts them."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "nebraska-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "nebraska.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "ne-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "ne-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "ne-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_page_and_statute_fixtures_are_the_committed_snapshots():
    assert (ROOT / "tests/fixtures/nebraska/nde-retake-policy.html").read_bytes() == (SNAP / "ne-nde-ged-retake-policy.html").read_bytes()
    assert (ROOT / "tests/fixtures/nebraska/legislature-79-730.html").read_bytes() == (SNAP / "ne-rs-79-730.html").read_bytes()


def test_every_title_ii_address_is_a_portal_node_and_the_seventeen_nodes_are_all_named():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle():
    plan = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    for e in plan:
        assert e["identity_text"] == "Nebraska PYs 2024-2027" and "combined-plan" in e["tags"]
    assert [e["url"] for e in seed()["sources"] if e.get("watch_only") and "wioaplans" in e["url"]] == ["https://wioaplans.dol.gov/node/452031"]


def test_each_plan_documents_title_is_the_heading_line_of_its_node():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        raw = (SNAP / f"{e['id']}.html").read_bytes()
        assert e["title"] == t2.node_to_text(raw).splitlines()[1], e["id"]


def test_every_stub_names_what_would_lift_it_and_none_has_a_document():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 2
    for e in stubs:
        assert "Lift:" in e["stub_reason"], e["id"]
        for root in ("statutes", "rules", "policies", "procedures"):
            assert not (ROOT / root / "nebraska" / f"{e['id']}.md").exists()


def test_nebraska_holds_no_word_file_so_no_table_alt_text_note_is_needed():
    assert not list(SNAP.glob("ne-*.docx"))


def test_the_rule_proposals_that_served_a_script_application_are_recorded_by_address_and_no_rule_is_held():
    flat = " ".join(" ".join(i["text"] for i in seed()["left_out"]).split())
    for n in ("0000000000001281", "0000000000001372"):
        assert f"regtrack/proposals/{n}.pdf" in flat
    assert "803-byte" in flat and "HTTP 404" in flat
    assert not (ROOT / "rules" / "nebraska").exists()


def test_the_nine_statute_sections_are_held_each_from_the_legislatures_own_site():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute"]
    assert len(statutes) == 9
    assert all("nebraskalegislature.gov/laws/statutes.php?statute=" in e["url"] for e in statutes)

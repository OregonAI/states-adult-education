"""New York's seed list: the fixtures are unchanged bytes of the committed snapshots, every address the Fetcher was asked for is
recorded in the seed file, and the three refused addresses are recorded with their status and reason."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "new-york-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "new-york.yml"
PORTAL = "https://wioaplans.dol.gov/"
REFUSED = ["https://www.acces.nysed.gov/aepp", "https://www.acces.nysed.gov/hse/high-school-equivalency-hse",
           "https://www.nysed.gov/standards-instruction/part-100-regulations-commissioner-education"]


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "ny-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "ny-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "ny-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_every_seeded_address_is_a_portal_node_and_the_fifteen_title_ii_nodes_are_all_named():
    entries = [e for e in seed()["sources"] if not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15
    assert len(entries) == 11


def test_the_home_page_the_plan_page_and_the_refused_addresses_are_recorded_by_address():
    text = " ".join(item["text"] for item in seed()["left_out"])
    flat = " ".join(text.split())
    assert PORTAL in flat
    assert "https://wioaplans.dol.gov/node/585341" in [e["url"] for e in seed()["sources"] if e.get("watch_only")]
    for address in REFUSED:
        assert address in flat
    assert flat.count("TLS chain incomplete") >= 1


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle():
    for e in seed()["sources"]:
        if e["doc_type"] == "title_ii_plan":
            assert e["identity_text"] == "New York PYs 2026-2027 (Mod)"
            assert "combined-plan" in e["tags"]

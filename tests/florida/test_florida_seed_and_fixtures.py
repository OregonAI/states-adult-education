"""Florida's seed list: the fixtures are unchanged bytes of the committed snapshots, every statute is a section page of the Legislature's
site, the rules are stubs whose addresses were printed by the chapter page, the refused address is recorded with its status."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "florida"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "florida.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "fl-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "fl-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "fl-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_statute_fixtures_are_the_committed_snapshots():
    assert (FIX / "fs-1004-93.html").read_bytes() == (SNAP / "fl-fs-1004-93.html").read_bytes()
    assert (FIX / "fs-1011-80.html").read_bytes() == (SNAP / "fl-fs-1011-80-1.html").read_bytes()


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Florida PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_every_statute_is_a_section_page_of_the_legislatures_site_and_a_cut_names_its_markers():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute" and not e.get("watch_only")]
    assert len(statutes) == 10
    for e in statutes:
        assert e["url"].startswith("https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&Search_String=&URL=")
        assert e["url"].endswith(".html") and "/Sections/" in e["url"]
    cuts = [e for e in statutes if "slice" in e]
    assert sorted(e["id"] for e in cuts) == ["fl-fs-1011-80-1", "fl-fs-1011-80-4-5"]


def test_every_rule_is_a_stub_naming_a_legacy_word_file_and_no_rule_has_a_snapshot():
    rules = [e for e in seed()["sources"] if e["doc_type"] == "rule" and not e.get("watch_only")]
    assert len(rules) == 7
    for e in rules:
        assert e["stub"] is True and e["url"].endswith(".doc") and "legacy Word" in e["stub_reason"]
        assert not (SNAP / f"{e['id']}.html").exists()


def test_the_refused_address_and_the_portal_home_page_are_recorded_by_address():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    assert "https://www.fldoe.org/academics/career-adult-edu/career-adult-edu-technical-assistance-.stml" in flat
    assert "HTTP 403" in flat
    assert "https://wioaplans.dol.gov/" in flat

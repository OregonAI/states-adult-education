"""North Dakota's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, the Legislature's two chapters
are held, and the Department of Public Instruction's host, which prints a noncommercial-use notice, contributes no document, no snapshot and no fixture."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "north-dakota"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "north-dakota.yml"
PORTAL = "https://wioaplans.dol.gov/"
NOTICE = "The material is for the noncommercial use of the education communities and general public"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "nd-title-ii-plan-c.html", "portal-title-ii-indicators.html": "nd-title-ii-plan-indicators.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "nd-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_with_no_combined_plan_tag():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "North Dakota PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]


def test_the_held_instruments_are_the_two_legislature_chapters_and_the_plan():
    docs = [e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only") and e["doc_type"] != "title_ii_plan"]
    assert sorted(e["id"] for e in docs) == ["nd-ndac-67-17-01", "nd-ndcc-15-1-26"]
    assert {e["url"].split("/")[2] for e in docs} == {"ndlegis.gov"}


def test_nothing_is_held_from_the_departments_host_because_of_its_noncommercial_use_notice():
    dpi = [e for e in seed()["sources"] if e["url"].startswith("https://www.nd.gov/")]
    assert {e["id"] for e in dpi} == {"nd-dpi-road-to-success-2025", "nd-dpi-ged-testing-page"}
    for e in dpi:
        assert e.get("stub") is True and NOTICE in e["stub_reason"] and "Lift" in e["stub_reason"]
    assert NOTICE in flat_left_out() and "https://www.nd.gov/dpi/copyright-website-use-and-disclaimer" in flat_left_out()
    assert not list(SNAP.glob("nd-dpi-*")) and not (ROOT / "policies" / "north-dakota").exists() and not (ROOT / "procedures" / "north-dakota").exists()


def test_the_plan_names_the_department_and_the_authorizing_node_holds_only_the_lobbying_text():
    flat = flat_left_out()
    assert "serves as the administrative/fiscal agent for Title II" in flat and "509 words" in flat
    assert all(e["issuing_body"].startswith("North Dakota Department of Public Instruction") for e in seed()["sources"] if e["doc_type"] == "title_ii_plan")


def test_left_out_records_the_five_classes_and_the_leads_not_requested():
    flat = flat_left_out()
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects", "NOTICE", "insights.nd.gov", "arc201410354", "Repealed"):
        assert needle in flat or needle.lower() in flat.lower()

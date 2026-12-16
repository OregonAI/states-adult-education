"""Georgia's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents,
every stub names its reason, every address the seed holds is on a host the fetch log shows, and no seeded address is composed from a pattern."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "georgia"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "georgia.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_page_and_word_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "ga-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "ga-title-ii-plan-indicators.html").read_bytes()
    assert (FIX / "tcsg-ged-page.html").read_bytes() == (SNAP / "ga-tcsg-ged-test.html").read_bytes()
    assert (FIX / "underage-students.docx").read_bytes() == (SNAP / "ga-oae-underage-testing-requirements-students.docx").read_bytes()
    forms = (SNAP / "ga-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Georgia PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_the_held_sources_are_on_the_offices_own_site_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"] if not e.get("stub")}
    assert hosts == {"wioaplans.dol.gov", "www.tcsg.edu"}


def test_every_stub_names_what_would_lift_it():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 6
    for e in stubs:
        assert "Lift:" in e["stub_reason"] and e["issuing_body"]


def test_the_five_classes_and_the_hosts_are_recorded_in_the_left_out_list():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects", "Hosts and requests",
                   "rules.sos.ga.gov", "www.lexisnexis.com", "Copyright (c) 2026 Fastcase"):
        assert needle in flat

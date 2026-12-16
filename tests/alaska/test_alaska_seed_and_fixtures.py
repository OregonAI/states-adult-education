"""Alaska's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents with the combined-plan tag, and
every instrument on the Department of Labor and Workforce Development's hosts is a stub that quotes the copyright statement that bars reposting, so none of its text is held."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "alaska-state"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "alaska.yml"
PORTAL = "https://wioaplans.dol.gov/"
DOLWD_HOSTS = {"jobs.alaska.gov", "www.jobs.alaska.gov", "labor.alaska.gov", "dol.alaska.gov"}


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ak-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ak-title-ii-plan-indicators.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ak-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Alaska PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_every_instrument_on_the_departments_hosts_is_a_stub_that_quotes_the_copyright_statement_and_no_document_is_held_from_them():
    on_dolwd = [e for e in seed()["sources"] if e["url"].split("/")[2] in DOLWD_HOSTS]
    assert len(on_dolwd) >= 10
    for e in on_dolwd:
        assert e.get("stub") and "expressly prohibited" in e["stub_reason"] and "labor.alaska.gov/copyright.htm" in e["stub_reason"], e["id"]
    held = [e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only")]
    assert {e["url"].split("/")[2] for e in held} == {"wioaplans.dol.gov"}
    assert not [p for p in SNAP.glob("ak-aae-*")]


def test_the_notice_and_its_owner_decision_are_recorded_in_left_out():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("NOTICE", "owner decision 1", "https://labor.alaska.gov/copyright.htm", "https://labor.alaska.gov/use.htm", "Class (a)", "Class (b)", "Class (e)", "G6", "Reader defects"):
        assert needle in flat


def test_the_copyright_link_is_placed_on_the_one_page_of_the_host_that_was_read():
    text = (ROOT / "_meta" / "sources" / "alaska.yml").read_text(encoding="utf-8")
    assert "footer of every page" not in " ".join(text.split())

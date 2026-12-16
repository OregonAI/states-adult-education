"""Vermont's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, every title is the
heading its node prints, the statute section and the manual filed as testimony are held, and the Agency's two documents on the host that refused are stubs with their reason."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "vermont"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "vermont.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "vt-title-ii-plan-c.html", "portal-title-ii-indicators.html": "vt-title-ii-plan-indicators.html",
             "statute-16-vsa-945.html": "vt-vsa-16-945.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "vt-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Vermont PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_each_single_node_title_is_the_heading_line_its_node_prints():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        heading = t2.node_to_text((SNAP / f"{e['id']}.html").read_bytes()).splitlines()[2]      # after the plan-modification label
        assert e["title"] == heading, e["id"]


def test_the_statute_is_the_one_section_and_the_manual_is_held_from_the_legislatures_copy():
    held = {e["id"]: e for e in seed()["sources"] if e["doc_type"] in ("statute", "procedure") and not e.get("stub") and not e.get("watch_only")}
    assert set(held) == {"vt-vsa-16-945", "vt-aoe-adp-pilot-policy-manual"}
    assert held["vt-vsa-16-945"]["url"] == "https://legislature.vermont.gov/statutes/section/16/023/00945"
    assert held["vt-aoe-adp-pilot-policy-manual"]["url"].startswith("https://legislature.vermont.gov/Documents/2026/Workgroups/")


def test_the_agencys_documents_on_the_host_that_refused_are_stubs_that_name_the_refusal_and_what_would_lift_it():
    stubs = [e for e in seed()["sources"] if e["url"].split("/")[2] == "education.vermont.gov"]
    assert len(stubs) == 2 and all(e["stub"] and e["issuing_body"] and "HTTP 403" in e["stub_reason"] and "Lift:" in e["stub_reason"] for e in stubs)


def test_every_source_is_on_an_official_vermont_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "legislature.vermont.gov", "education.vermont.gov"}


def test_left_out_records_the_five_classes_the_refusal_and_the_g6_scan():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "HTTP 403", "initiatives-and-resources", "unofficial copy"):
        assert needle in flat

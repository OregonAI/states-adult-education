"""New Hampshire's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, every title is the
heading its node prints, the General Court's sections and chapter are held, and everything on the Department's host that refused is a stub with its reason."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "new-hampshire"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "new-hampshire.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "nh-title-ii-plan-c.html", "portal-title-ii-indicators.html": "nh-title-ii-plan-indicators.html",
             "rsa-186-62.html": "nh-rsa-186-62.html", "rule-ed-700.html": "nh-ed-700.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "nh-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "New Hampshire PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_each_single_node_title_is_the_heading_line_its_node_prints():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        heading = t2.node_to_text((SNAP / f"{e['id']}.html").read_bytes()).splitlines()[2]      # after the plan-modification label
        assert e["title"] == heading, e["id"]


def test_the_two_sections_and_the_rule_chapter_are_held_from_the_general_court():
    held = {e["id"]: e for e in seed()["sources"] if e["doc_type"] in ("statute", "rule")}
    assert set(held) == {"nh-rsa-186-61", "nh-rsa-186-62", "nh-ed-700"}
    assert all(e["url"].split("/")[2] in ("gc.nh.gov", "www.gc.nh.gov") and not e.get("stub") for e in held.values())


def test_everything_on_the_department_host_is_a_stub_that_names_the_refusal_and_what_would_lift_it():
    stubs = [e for e in seed()["sources"] if e["url"].split("/")[2].endswith("education.nh.gov")]
    assert len(stubs) == 7 and all(e["stub"] and e["issuing_body"] and "HTTP 403" in e["stub_reason"] and "Lift:" in e["stub_reason"] for e in stubs)
    assert {e["doc_type"] for e in stubs} == {"policy", "procedure", "grant_competition"}


def test_every_source_is_on_an_official_new_hampshire_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "gc.nh.gov", "www.gc.nh.gov", "www.education.nh.gov", "education.nh.gov"}


def test_left_out_records_the_five_classes_the_refusal_and_the_g6_scan():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "HTTP 403", "https://www.education.nh.gov/adulted"):
        assert needle in flat

"""Rhode Island's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, every title is the
heading its node prints, all 18 sections of the Adult Education Act are held from the addresses the chapter's index prints, and the Department's challenged page is a stub."""
import re
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "rhode-island"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "rhode-island.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ri-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ri-title-ii-plan-indicators.html",
             "gen-laws-16-63-18.html": "ri-gl-16-63-18.html", "gen-laws-16-63-6.html": "ri-gl-16-63-6.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ri-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-q4"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Rhode Island PYs 2024-2027" and "combined-plan" in e["tags"]


def test_each_single_node_title_is_the_heading_line_its_node_prints():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        assert e["title"] == t2.node_to_text((SNAP / f"{e['id']}.html").read_bytes()).splitlines()[1], e["id"]


def test_all_eighteen_sections_of_the_chapter_are_held_from_the_addresses_its_index_prints():
    sections = [e for e in seed()["sources"] if e["doc_type"] == "statute"]
    assert [e["id"] for e in sections] == [f"ri-gl-16-63-{n}" for n in range(1, 19)]
    for n, e in enumerate(sections, 1):
        assert e["url"] == f"https://webserver.rilegislature.gov/Statutes/TITLE16/16-63/16-63-{n}.htm" and not e.get("stub")
        assert re.fullmatch(rf"§ 16-63-{n}\. .+\.", e["identity_text"])


def test_the_departments_challenged_page_is_a_stub_that_names_the_challenge_and_what_would_lift_it():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert [e["id"] for e in stubs] == ["ri-ride-adult-education-ged"]
    assert stubs[0]["issuing_body"] and "Cloudflare managed challenge" in stubs[0]["stub_reason"] and "Lift:" in stubs[0]["stub_reason"]


def test_every_source_is_on_an_official_rhode_island_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "webserver.rilegislature.gov", "ride.ri.gov"}


def test_left_out_records_the_five_classes_the_challenge_and_the_g6_scan():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Cloudflare managed challenge", "Adult Education Act"):
        assert needle in flat

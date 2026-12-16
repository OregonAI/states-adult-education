"""Delaware's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, every title is the
heading its node prints, the prison education chapter and the request for proposals are held, and every address on the Department's host that refused, the blank appendices and the rule
whose only address is the archive's are stubs with their reason."""
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "delaware"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "delaware.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "de-title-ii-plan-c.html", "portal-title-ii-indicators.html": "de-title-ii-plan-indicators.html",
             "code-title-14-chapter-24.html": "de-code-14-ch-24.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "de-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Delaware PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_each_single_node_title_is_the_heading_line_its_node_prints():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        assert e["title"] == t2.node_to_text((SNAP / f"{e['id']}.html").read_bytes()).splitlines()[2], e["id"]      # after the plan-modification label


def test_the_prison_education_chapter_and_the_request_for_proposals_are_the_held_documents_besides_the_plan():
    held = {e["id"]: e for e in seed()["sources"] if e["doc_type"] != "title_ii_plan" and not e.get("stub") and not e.get("watch_only")}
    assert set(held) == {"de-code-14-ch-24", "de-doe-rfp-doe26008-abe"}
    assert held["de-code-14-ch-24"]["url"] == "https://delcode.delaware.gov/title14/c024/index.html"
    assert held["de-doe-rfp-doe26008-abe"]["doc_type"] == "grant_competition" and held["de-doe-rfp-doe26008-abe"]["url"].startswith("https://bidcondocs.delaware.gov/DOE/")


def test_the_departments_pages_that_refused_are_stubs_that_name_the_challenge_and_what_would_lift_it():
    stubs = [e for e in seed()["sources"] if e["url"].split("/")[2] == "education.delaware.gov"]
    assert sorted(e["id"] for e in stubs) == ["de-doe-adult-basic-education-ged", "de-doe-groves-adult-high-school", "de-doe-prison-education"]
    assert all(e["stub"] and e["issuing_body"] and "Cloudflare managed challenge" in e["stub_reason"] and "Lift:" in e["stub_reason"] for e in stubs)


def test_the_left_out_notes_do_not_say_the_one_requested_page_was_not_requested_or_cite_a_brief():
    text = " ".join(x["text"] for x in seed()["left_out"])
    assert "Adult Education landing and" not in text and "supervisor" not in text


def test_the_rule_whose_only_address_is_the_archives_is_a_stub_and_nothing_is_held_from_the_archive():
    rule = [e for e in seed()["sources"] if e["doc_type"] == "rule"]
    assert [e["id"] for e in rule] == ["de-doe-rule-915"] and rule[0]["stub"] and "2025-05-19" in rule[0]["stub_reason"] and "Lift:" in rule[0]["stub_reason"]
    assert not [e for e in seed()["sources"] if "archive.regulations" in e["url"] and not e.get("stub")]


def test_the_blank_appendices_are_stubs_by_type():
    apps = [e for e in seed()["sources"] if "-app-" in e["id"]]
    assert len(apps) == 3 and all(e["stub"] and e["doc_type"] == "grant_competition" and "blank" in e["stub_reason"] for e in apps)


def test_every_source_is_on_an_official_delaware_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "delcode.delaware.gov", "bidcondocs.delaware.gov", "education.delaware.gov", "archive.regulations.delaware.gov"}


def test_left_out_records_the_five_classes_the_challenge_and_the_g6_scan():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Cloudflare managed challenge", "chapter 1 subchapter III"):
        assert needle in flat

"""Pennsylvania's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, and the Pennsylvania Code
(whose host prints a notice against reproduction for profit) holds section 4.72 under the owner's ruling of 2026-12-15, with the notice on the document."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "pennsylvania"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "pennsylvania.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "pa-title-ii-plan-c.html", "portal-title-ii-indicators.html": "pa-title-ii-plan-indicators.html", "pde-hse-cssd-page.html": "pa-pde-hse-cssd.html",
             "pde-policy-c100-page.html": "pa-pde-policy-c100.html", "policy-h400.pdf": "pa-pde-policy-h400.pdf", "act-143-of-1986.pdf": "pa-act-143-of-1986.pdf",
             "pacode-4-72.html": "pa-code-22-4-72.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "pa-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_each_with_the_combined_plan_tag():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Pennsylvania PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_the_pennsylvania_code_host_holds_one_rule_section_with_the_notice_on_its_document_and_no_stub():
    entries = [e for e in seed()["sources"] if "pacodeandbulletin.gov" in e["url"]]
    assert [e["id"] for e in entries] == ["pa-code-22-4-72"]
    assert not entries[0].get("stub") and "stub_reason" not in entries[0] and entries[0]["doc_type"] == "rule"
    doc = (ROOT / "rules" / "pennsylvania" / "pa-code-22-4-72.md").read_text(encoding="utf-8")
    assert "No part of the information on this site may be reproduced for profit or sold for profit." in doc.split("## Curator notes")[1]
    assert "reproduced for profit" not in doc.split("## Curator notes")[0]          # the text above the notes is the section's
    left_out = " ".join(" ".join(x["text"].split()) for x in seed()["left_out"])
    assert "owner ruling of 2026-12-15" in left_out and "is a stub quoting the words" not in left_out


def test_the_competitions_held_are_those_in_force_and_the_ended_cycles_are_not_seeded():
    urls = " ".join(e["url"] for e in seed()["sources"] if e["doc_type"] == "grant_competition")
    assert "070122-063027-adultbasic" in urls and "historical/070121" not in urls and "historical/070122-063024" not in urls and "historical/070123" not in urls
    assert len([e for e in seed()["sources"] if e["doc_type"] == "grant_competition"]) == 12


def test_every_source_is_on_an_official_pennsylvania_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "www.pa.gov", "www.palegis.us", "www.pacodeandbulletin.gov"}


def test_left_out_records_the_five_classes_the_notice_and_the_unrequested_items():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "NOTICE (owner ruling of 2026-12-15", "may be reproduced for profit", "legis.state.pa.us"):
        assert needle in flat

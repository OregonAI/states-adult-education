"""Hawaii's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, the Hawaii Revised Statutes
host that refused the fetcher holds only stubs, and the two reposts of federal files are tagged as reposts."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "hawaii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "hawaii.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "hi-title-ii-plan-c.html", "portal-title-ii-indicators.html": "hi-title-ii-plan-indicators.html",
             "doe-adult-education-page.html": "hi-doe-adult-education.html", "har-8-33.pdf": "hi-har-8-33.pdf"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "hi-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Hawaii PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]


def test_the_statutes_host_that_refused_the_fetcher_holds_only_stubs_and_no_address_of_its_data_host_is_in_the_seed():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute"]
    assert statutes and all(e.get("stub") and "403" in e["stub_reason"] and e["url"].split("/")[2] == "www.capitol.hawaii.gov" for e in statutes)
    assert "data.capitol.hawaii.gov" not in " ".join(e["url"] for e in seed()["sources"])
    assert "data.capitol.hawaii.gov" in " ".join(i["text"] for i in seed()["left_out"])


def test_the_two_files_that_are_the_departments_copies_of_federal_publications_carry_the_repost_tag():
    assert {e["id"] for e in seed()["sources"] if "repost" in e["tags"]} == {"hi-doe-elp-standards-adult-ed", "hi-doe-aefla-overview"}
    doc = (ROOT / "policies" / "hawaii" / "hi-doe-aefla-overview.md").read_text(encoding="utf-8")
    assert "This file is a repost" in doc


def test_the_standards_pdfs_logo_only_last_page_is_the_one_page_declared_without_text():
    entry = next(e for e in seed()["sources"] if e["id"] == "hi-doe-elp-standards-adult-ed")
    assert entry["no_text_pages"] == [96]


def test_every_source_is_on_an_official_hawaii_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "hawaiipublicschools.org", "boe.hawaii.gov", "www.capitol.hawaii.gov"}

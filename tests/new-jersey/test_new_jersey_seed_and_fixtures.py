"""New Jersey's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan is the newest the portal maps (a 2026 modification), the 15
Title II nodes are all named, each plan document's title is its node's heading, no Word file prints a table's alt text, and the stub, the old edition and
the blank forms are recorded by address."""
import re
import zipfile
from pathlib import Path

import yaml

from src import title_ii_plan as t2

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "new-jersey-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "new-jersey.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "nj-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "nj-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "nj-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_page_fixtures_are_the_committed_snapshots():
    assert (ROOT / "tests/fixtures/new-jersey/njdoe-ged.html").read_bytes() == (SNAP / "nj-njdoe-ged.html").read_bytes()
    assert (ROOT / "tests/fixtures/new-jersey/njdoe-accommodations.html").read_bytes() == (SNAP / "nj-njdoe-special-accommodations.html").read_bytes()


def test_every_title_ii_address_is_a_portal_node_and_the_fifteen_nodes_are_all_named():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle():
    plan = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    for e in plan:
        assert e["identity_text"] == "New Jersey PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]
    assert [e["url"] for e in seed()["sources"] if e.get("watch_only") and "wioaplans" in e["url"]] == ["https://wioaplans.dol.gov/node/585331"]


def test_each_plan_documents_title_is_the_heading_line_of_its_node():
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        raw = (SNAP / f"{e['id']}.html").read_bytes()
        assert e["title"] == t2.node_to_text(raw).splitlines()[2], e["id"]


def test_every_stub_names_what_would_lift_it_and_none_has_a_document():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 2
    for e in stubs:
        assert "Lift:" in e["stub_reason"], e["id"]
        for root in ("statutes", "rules", "policies", "procedures"):
            assert not (ROOT / root / "new-jersey" / f"{e['id']}.md").exists()


def test_no_word_file_of_new_jersey_prints_a_tables_alt_text_so_no_note_about_it_is_needed():
    docx = list(SNAP.glob("nj-*.docx"))
    assert len(docx) == 2
    for snap in docx:
        xml = zipfile.ZipFile(snap).read("word/document.xml").decode("utf-8")
        assert not re.search(r'<w:tbl(?:Caption|Description) w:val="[^"]+"', xml), snap.name


def test_the_older_assessment_policy_and_the_blank_forms_are_recorded_by_address_and_not_held():
    flat = flat_left_out()
    assert "2026-NJ-Assessment-Policy Revised February 2026.docx" in flat
    assert "forms/ConsentParticipate.pdf" in flat and "WD-186" in flat
    assert not list(SNAP.glob("nj-*2026-NJ-Assessment*"))

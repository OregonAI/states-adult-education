"""Texas's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan is the newest the portal maps, the Title II nodes are all
named, the stubs say what would lift them, and the addresses that served a script shell or a page by script are recorded by address."""
import re
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "texas-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "texas.yml"
PORTAL = "https://wioaplans.dol.gov/"
SHELLS = ["https://statutes.capitol.texas.gov/Docs/LA/htm/LA.315.htm", "https://twc-texas-gov.bonfirehub.com/portal/?tab=openOpportunities"]


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "tx-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "tx-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "tx-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_tea_fixtures_are_the_committed_snapshots():
    assert (ROOT / "tests" / "fixtures" / "texas" / "tea-eligibility.html").read_bytes() == (SNAP / "tx-tea-hse-eligibility.html").read_bytes()
    assert (ROOT / "tests" / "fixtures" / "texas" / "tea-faq.html").read_bytes() == (SNAP / "tx-tea-hse-faq.html").read_bytes()


def test_every_title_ii_address_is_a_portal_node_and_the_fifteen_nodes_are_all_named():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15
    assert len(entries) == 11


def test_the_plan_is_the_newest_the_portal_maps_and_each_document_says_its_cycle():
    plan = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    for e in plan:
        assert e["identity_text"] == "Texas PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]
    assert [e["url"] for e in seed()["sources"] if e.get("watch_only") and "wioaplans" in e["url"]] == ["https://wioaplans.dol.gov/node/585411"]


def test_the_pages_that_served_a_script_shell_or_a_script_loaded_list_are_recorded_by_address():
    flat = flat_left_out()
    for address in SHELLS:
        assert address in flat
    assert "250,874 bytes" in flat and "script-loaded" in flat
    assert "https://texas-sos.appianportalsgov.com/rules-and-meetings?recordId, " not in flat and "?recordId (HTTP 200, 2,492 bytes" in flat


def test_every_stub_names_what_would_lift_it_and_none_has_a_document():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 14
    for e in stubs:
        assert "Lift:" in e["stub_reason"], e["id"]
        for root in ("statutes", "rules", "policies", "procedures"):
            assert not (ROOT / root / "texas" / f"{e['id']}.md").exists()


def test_the_four_cuts_of_chapter_800_share_one_pdf_and_name_their_own_markers():
    cuts = [e for e in seed()["sources"] if e["id"].startswith("tx-twc-rule-800-")]
    assert [e["id"] for e in cuts] == ["tx-twc-rule-800-68", "tx-twc-rule-800-78", "tx-twc-rule-800-79", "tx-twc-rule-800-80"]
    assert len({e["url"] for e in cuts}) == 1
    for e in cuts:
        assert e["slice"]["section_start"].startswith("§" + e["id"].replace("tx-twc-rule-", "").replace("-", ".", 1))
        assert (SNAP / f"{e['id']}.pdf").read_bytes() == (SNAP / "tx-twc-rule-800-68.pdf").read_bytes()


def test_no_word_file_of_texas_prints_a_tables_alt_text_so_no_note_about_it_is_needed():
    for snap in SNAP.glob("tx-*.docx"):
        xml = zipfile.ZipFile(snap).read("word/document.xml").decode("utf-8")
        assert not re.search(r'<w:tbl(?:Caption|Description) w:val="[^"]+"', xml), snap.name


def test_each_plan_documents_title_is_the_heading_line_of_its_node_not_the_first_line_of_the_answer():
    from src import title_ii_plan as t2
    for e in seed()["sources"]:
        if e["doc_type"] != "title_ii_plan" or e.get("watch_only") or e.get("bundle_urls"):
            continue
        raw = (SNAP / f"{e['id']}.html").read_bytes()
        lines = t2.node_to_text(raw).splitlines()
        heading = lines[2 if b'class="plan-mod-year"' in raw else 1]
        assert e["title"] == heading, e["id"]

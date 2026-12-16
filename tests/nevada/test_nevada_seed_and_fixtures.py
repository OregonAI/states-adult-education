"""Nevada's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, every held file on the
Department's own content host is linked by address from a page of doe.nv.gov that is itself seeded or recorded, and the refused host's documents are stubs that name the refusal."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "nevada"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "nevada.yml"
PORTAL = "https://wioaplans.dol.gov/"
CONTENT_HOST = "webapp-strapi-paas-prod-nde-001.azurewebsites.net"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "nv-title-ii-plan-c.html", "portal-title-ii-indicators.html": "nv-title-ii-plan-indicators.html",
             "doe-hse-faq-page.html": "nv-doe-hse-faq.html", "leg-nac-390.html": "nv-nac-390-hse.html", "leg-nac-388h.html": "nv-nac-388h.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "nv-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Nevada PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]


def test_every_source_is_on_an_official_nevada_host_or_the_portal_and_the_refused_host_holds_only_stubs():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "doe.nv.gov", CONTENT_HOST, "www.leg.state.nv.us", "leg.state.nv.us", "nevadaadulteducation.org"}
    refused = [e for e in seed()["sources"] if e["url"].split("/")[2] == "nevadaadulteducation.org"]
    assert refused and all(e.get("stub") and "403" in e["stub_reason"] and e["stub_reason"].strip().endswith(".") for e in refused)
    assert not [e for e in seed()["sources"] if e.get("stub") and e["url"].split("/")[2] != "nevadaadulteducation.org"]


def test_a_file_on_the_content_host_is_held_only_when_a_page_of_the_department_prints_its_exact_address():
    printed = " ".join((SNAP / f"{e['id']}.html").read_text(encoding="utf-8", errors="replace")
                      for e in seed()["sources"] if e["url"].startswith("https://doe.nv.gov/") and not e.get("watch_only") and (SNAP / f"{e['id']}.html").exists())
    printed += (ROOT / "_meta" / "snapshots" / "nv-doe-hse-administration.html").read_text(encoding="utf-8", errors="replace")
    held = [e for e in seed()["sources"] if e["url"].split("/")[2] == CONTENT_HOST]
    assert len(held) == 6
    # the grant competition files are printed on the grants page, which is watched and not held: its address list is in the seed's left_out record
    for e in held:
        if e["doc_type"] != "grant_competition":
            assert e["url"] in printed, e["id"]


def test_the_department_policy_documents_are_named_in_left_out_with_their_addresses():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("High_School_Equivalency_Test_Centers_in_Nevada_de74030b7b.pdf", "AHSD_Annual_Report_FY_21_22", "Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects",
                   "NAC 389.695"):
        assert needle in flat

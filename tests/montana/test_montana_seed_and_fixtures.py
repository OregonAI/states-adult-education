"""Montana's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, the Code's part 7 is held
section by section except the sections the 2025 Code prints as repealed or reserved, and what could not be read (the script-only rule page, the picture-only PDF) is a stub with its reason."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "montana"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "montana.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "mt-title-ii-plan-c.html", "portal-title-ii-indicators.html": "mt-title-ii-plan-indicators.html",
             "opi-hse-ace-page.html": "mt-opi-hse-ace-page.html", "mca-20-7-704.html": "mt-mca-20-7-704.html", "mca-20-7-714.html": "mt-mca-20-7-714.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "mt-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-q4"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_each_with_the_combined_plan_tag():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Montana PYs 2024-2027" and "combined-plan" in e["tags"]


def test_the_statutes_are_part_7_without_the_repealed_and_reserved_sections_and_the_hse_diploma_section():
    held = sorted(e["id"] for e in seed()["sources"] if e["doc_type"] == "statute")
    assert held == ["mt-mca-20-7-131", "mt-mca-20-7-701", "mt-mca-20-7-702", "mt-mca-20-7-703", "mt-mca-20-7-704", "mt-mca-20-7-705",
                    "mt-mca-20-7-711", "mt-mca-20-7-713", "mt-mca-20-7-714"]
    assert all(e["url"].startswith("https://mca.legmt.gov/bills/mca/") for e in seed()["sources"] if e["doc_type"] == "statute")
    assert "Repealed" in flat_left_out() and "20-7-712" in flat_left_out()
    assert not any("section_0120" in e["url"] for e in seed()["sources"])      # the repealed section's address is not seeded


def test_the_rule_and_the_picture_only_pdf_are_stubs_with_what_would_lift_them():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert set(stubs) == {"mt-arm-hse-testing", "mt-opi-hiset-vs-options"}
    assert "894 bytes" in stubs["mt-arm-hse-testing"]["stub_reason"] and "Lift" in stubs["mt-arm-hse-testing"]["stub_reason"]
    assert "16 symbol characters" in stubs["mt-opi-hiset-vs-options"]["stub_reason"] and "Lift" in stubs["mt-opi-hiset-vs-options"]["stub_reason"]


def test_the_two_agencies_are_named_each_on_its_own_documents():
    by_id = {e["id"]: e["issuing_body"] for e in seed()["sources"]}
    assert by_id["mt-title-ii-plan-a"].startswith("Montana Office of Public Instruction")
    assert by_id["mt-dli-title-ii-nofo-2026"] == by_id["mt-dli-assessment-standards-2025-26"] == "Montana Department of Labor and Industry"
    assert "Montana State Office of Public Instruction" in flat_left_out() and "MTDLI" in flat_left_out()


def test_the_old_edition_leads_and_the_forms_are_recorded_and_not_seeded():
    flat = flat_left_out()
    for needle in ("20_7_7.htm", "2015 edition", "blank forms and templates", "HiSET-Resources", "HTTP 404", "Health Science Education", "Class (a)", "Class (b)", "Class (c)",
                   "Class (d)", "Class (e)", "G6", "Reader defects"):
        assert needle in flat
    assert not any("17%20&%2018%20Year%20Old%20Information" in e["url"] for e in seed()["sources"])

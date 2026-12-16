"""South Dakota's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents with the combined-plan tag,
the Department of Education's and the agency's instruments are held, the Legislature's section pages (script shells) are stubs, and the fetch-log facts the notes rest on are in the left-out list."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "south-dakota"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "south-dakota.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "sd-title-ii-plan-c.html", "portal-title-ii-indicators.html": "sd-title-ii-plan-indicators.html",
             "dlr-adult-education-page.html": "sd-dlr-adult-education-page.html", "doe-ged-page.html": "sd-doe-ged-page.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "sd-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_combined_plan_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "South Dakota PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]
        assert e["issuing_body"].startswith("South Dakota Department of Labor and Regulation")


def test_the_competition_is_held_whole_as_three_documents_and_the_ged_guides_are_the_departments_newest_files():
    docs = {e["id"]: e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only")}
    assert {i for i, e in docs.items() if e["doc_type"] == "grant_competition"} == {"sd-rfp-26rfp19640", "sd-rfp-26rfp19640-rubric", "sd-rfp-26rfp19640-responses"}
    assert docs["sd-doe-path-to-ged-26"]["url"].endswith("/PathtoGED-26.pdf") and docs["sd-doe-ged-faq-1025"]["url"].endswith("/GED-FAQ-1025.pdf")
    assert {docs[i]["issuing_body"] for i in docs if i.startswith("sd-doe-")} == {"South Dakota Department of Education"}
    assert not any("PathtoGED.pdf" in e["url"] or "GED-FAQs-25" in e["url"] or "16-17YearOlds" in e["url"] for e in seed()["sources"])


def test_the_legislatures_pages_are_stubs_because_they_are_script_shells_and_no_address_was_composed():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert set(stubs) == {"sd-sdcl-13-27-1-4", "sd-sdcl-13-27-3"}
    for e in stubs.values():
        assert e["url"].startswith("https://sdlegislature.gov/Statutes/") and "script shell" in e["stub_reason"] and "Lift" in e["stub_reason"]
    assert not any("/api/" in e["url"] for e in seed()["sources"])


def test_title_i_the_directories_and_the_slides_are_left_out_with_their_http_status():
    flat = flat_left_out()
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects", "5.38_adult_prep.pdf", "Title I is in no corpus",
                   "adult_education_providers.aspx", "agenda-090325", "high_school_equivalency/", "adult-education-fact-sheet.pdf", "HTTP 404", "13-3.html?all=true"):
        assert needle in flat

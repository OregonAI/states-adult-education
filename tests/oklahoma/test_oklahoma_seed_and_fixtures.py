"""Oklahoma's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents of a combined plan, the
rules are one chapter cut from the whole title, and a scan and a blank application are stubs that name what would lift them."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "oklahoma"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "oklahoma.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ok-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ok-title-ii-plan-indicators.html",
             "oklahoma-about-page.html": "ok-aefl-about.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ok-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_of_a_combined_plan():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Oklahoma PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_the_rules_are_chapter_35_cut_from_the_whole_title_and_run_to_the_end_of_the_file():
    (rule,) = [e for e in seed()["sources"] if e["doc_type"] == "rule"]
    assert rule["slice"] == {"section_start": "CHAPTER 35. ADULT EDUCATION AND FAMILY LITERACY", "section_end_before": "END OF FILE"}
    text = (ROOT / "rules" / "oklahoma" / "ok-oac-780-35.md").read_text(encoding="utf-8")
    assert "780:35-1-1. General Provisions" in text and "TABLE OF CONTENTS" not in text


def test_the_two_stubs_name_what_would_lift_them():
    stubs = {e["id"]: e["stub_reason"] for e in seed()["sources"] if e.get("stub")}
    assert set(stubs) == {"ok-aefl-youth-dual-enrollment", "ok-aefl-rfp-application-2026-30"}
    assert "no text layer" in stubs["ok-aefl-youth-dual-enrollment"] and "Lift:" in stubs["ok-aefl-youth-dual-enrollment"]
    assert "blank grant application" in stubs["ok-aefl-rfp-application-2026-30"] and "Lift:" in stubs["ok-aefl-rfp-application-2026-30"]


def test_every_word_file_document_says_the_alt_text_defect():
    docs = [e for e in seed()["sources"] if e["format"] == "docx" and not e.get("stub")]
    assert len(docs) == 5
    for e in docs:
        text = next((ROOT / "policies" / "oklahoma").glob(f"{e['id']}.md")).read_text(encoding="utf-8")
        assert "corpus-toolkit #266" in " ".join(text.split())


def test_the_notice_check_and_the_five_classes_are_recorded_in_left_out():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("NOTICE read before holding", "Linking Policy", "Class (a)", "Class (b)", "Class (c)", "Class (e)", "G6", "oscn.net"):
        assert needle in flat

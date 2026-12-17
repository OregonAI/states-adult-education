"""Utah's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven combined-plan documents, the two rules are held
from the Board's rule pages, and the Legislature's site, whose terms of use bar commercial use, contributes no document, no snapshot and no fixture."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "utah"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "utah.yml"
PORTAL = "https://wioaplans.dol.gov/"
TERMS = "may not use any part of the information on a legislative web site for commercial purposes or publish the information for commercial gain without proper attribution of source"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ut-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ut-title-ii-plan-indicators.html",
             "board-hse-page.html": "ut-ae-hse-page.html", "board-rule-r277-722.html": "ut-r277-722.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ut-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_combined_plan_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Utah PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]
        assert e["issuing_body"].startswith("Utah State Board of Education")


def test_the_two_rules_are_held_from_the_boards_rule_pages_and_the_older_guide_and_pdf_copies_are_not_seeded():
    docs = {e["id"]: e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only")}
    assert docs["ut-r277-733"]["url"] == "https://schools.utah.gov/adminrules/R277-733" and docs["ut-r277-722"]["doc_type"] == "rule"
    assert docs["ut-policies-procedures-guide-2025"]["url"].endswith("/directors_coordinatorspage/PoliciesProceduresGuide.pdf")
    assert not any("_documents_incorporated" in e["url"] or "EffectiveDecember2026" in e["url"] or "Application" in e["url"] for e in seed()["sources"])
    flat = flat_left_out()
    assert "March 2023" in flat and "no text layer (a scan)" in flat and "blank forms" in flat


def test_the_legislatures_site_has_four_stubs_whose_reason_is_the_script_shell_not_the_terms_and_no_snapshot_or_document():
    """The owner's ruling of 2026-12-15 lifted the terms as a reason (tests/utah/test_utah_code_stubs.py has the rest)."""
    le = [e for e in seed()["sources"] if e["url"].startswith("https://le.utah.gov/")]
    assert {e["id"] for e in le} == {"ut-code-53e-10-part2", "ut-code-53e-10-202", "ut-code-53e-10-205", "ut-code-53f-2-401"}
    for e in le:
        assert e.get("stub") is True and e["doc_type"] == "statute" and TERMS in e["stub_reason"] and "Lift" in e["stub_reason"]
        assert "script shell" in e["stub_reason"] and "no longer block" in e["stub_reason"]
    assert TERMS in flat_left_out() and "https://le.utah.gov/documents/disclaimer.htm" in flat_left_out()
    assert not list(SNAP.glob("ut-code-*")) and not (ROOT / "statutes" / "utah").exists()


def test_the_competition_notice_is_a_stub_with_the_readers_refusal_quoted_and_the_five_classes_are_recorded():
    notice = {e["id"]: e for e in seed()["sources"]}["ut-rfp-notice-2026"]
    assert notice["stub"] is True and "cannot read the PDF" in notice["stub_reason"] and "Lift" in notice["stub_reason"]
    flat = flat_left_out()
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects", "NOTICES", "154 words", "R277-735"):
        assert needle in flat

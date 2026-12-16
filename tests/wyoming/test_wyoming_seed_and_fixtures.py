"""Wyoming's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, the handbook is held as its
contents and 15 chapters, the files on Google's viewer and the script-shell rules and statutes pages are stubs that were not composed, and the fetch-log facts the notes rest on are recorded."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "wyoming"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "wyoming.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "wy-title-ii-plan-c.html", "portal-title-ii-indicators.html": "wy-title-ii-plan-indicators.html",
             "wccc-enrolling-page.html": "wy-ae-enrolling-page.html", "wccc-hsec-page.html": "wy-hsec-page.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "wy-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_with_no_combined_plan_tag():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Wyoming PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]
        assert e["issuing_body"].startswith("Wyoming Community College Commission")


def test_the_handbook_is_held_as_its_contents_and_every_chapter_the_directors_page_links_except_the_directory():
    docs = {e["id"]: e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only")}
    chapters = {i for i in docs if i.startswith("wy-handbook-")}
    assert chapters == {"wy-handbook-toc"} | {f"wy-handbook-ch{n:02d}" for n in (*range(2, 14), 15, 16)}
    assert all(docs[i]["doc_type"] == "procedure" and "/2023-10/" in docs[i]["url"] for i in chapters)
    assert "Directory" in flat_left_out() or "directory of contacts" in flat_left_out().lower() or "Directory of contacts" in flat_left_out()


def test_handbook_chapter_1_is_a_stub_because_its_snapshot_trips_the_placeholder_gate_and_leaves_no_files():
    ch1 = {e["id"]: e for e in seed()["sources"]}["wy-handbook-ch01"]
    assert ch1["stub"] is True and ch1["url"].endswith("/Chapter-1-Introduction-To-Adult-Education-in-Wyoming.pdf")
    assert "two opening braces" in ch1["stub_reason"] and "grep -I" in ch1["stub_reason"] and "Lift" in ch1["stub_reason"]
    assert not (ROOT / "procedures" / "wyoming" / "wy-handbook-ch01.md").exists() and not list(SNAP.glob("wy-handbook-ch01.*"))


def test_the_scoring_policy_is_the_held_grant_document_and_the_2025_competition_files_are_stubs():
    sources = {e["id"]: e for e in seed()["sources"]}
    assert sources["wy-scoring-ae-competitive-grants"]["doc_type"] == "grant_competition" and not sources["wy-scoring-ae-competitive-grants"].get("stub")
    for i in ("wy-grant-2025-application-information", "wy-grant-2026-reapplication", "wy-grant-2025-questions-responses", "wy-grant-2025-bidders-presentation"):
        assert sources[i]["stub"] is True and sources[i]["doc_type"] == "grant_competition" and "Lift" in sources[i]["stub_reason"]
        assert "ouid" not in sources[i]["url"] and "?" not in sources[i]["url"]


def test_the_assessment_policy_is_a_stub_with_the_readers_refusal_quoted_and_the_rules_and_statutes_pages_are_stubs():
    sources = {e["id"]: e for e in seed()["sources"]}
    refusal = sources["wy-assessment-policy-2026-27"]
    assert refusal["stub"] is True and "U+FFFD, a lost ligature" in refusal["stub_reason"] and "Lift" in refusal["stub_reason"]
    for i in ("wy-rule-ch5-administrative-functions", "wy-rule-ch1-definitions", "wy-statutes-title-21-landing"):
        assert sources[i]["stub"] is True and "Lift" in sources[i]["stub_reason"]
    assert not any("justia" in e["url"] or "findlaw" in e["url"] or "cornell" in e["url"] for e in seed()["sources"])


def test_left_out_records_the_five_classes_the_notices_and_the_old_rule_filings():
    flat = flat_left_out()
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects", "NOTICES", "Terms & Conditions", "\"#\"", "ARR22-092P", "ARR16-047", "ae.wyo.gov", "131"):
        assert needle in flat

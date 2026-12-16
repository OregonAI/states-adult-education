"""Iowa's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents, the rule chapter that
the Administrative Code says was moved (877-32, now 871-76) is not held, and the sources with no printed address are recorded in left_out and not made stubs."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "iowa"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "iowa.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ia-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ia-title-ii-plan-indicators.html",
             "iwd-hsed-program-page.html": "ia-iwd-hsed-program.html", "doe-hsed-page.html": "ia-de-hsed.html", "iac-871-76.pdf": "ia-iac-871-76.pdf",
             "ico-259a.pdf": "ia-code-259a.pdf", "ico-84a-19.pdf": "ia-code-84a-19.pdf"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ia-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Iowa PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]


def test_the_held_rules_are_the_two_chapters_in_force_and_the_moved_chapter_is_recorded_as_replaced():
    rules = {e["id"]: e["url"] for e in seed()["sources"] if e["doc_type"] == "rule"}
    assert rules == {"ia-iac-871-76": "https://www.legis.iowa.gov/docs/iac/chapter/05-14-2025.871.76.pdf",
                     "ia-iac-281-32": "https://www.legis.iowa.gov/docs/iac/chapter/281.32.pdf"}
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    assert "08-23-2023.877.32.pdf" in flat and "[Prior to 5/14/25, see Workforce Development Board, State[877] Ch 32]" in flat


def test_every_source_is_on_an_official_iowa_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "workforce.iowa.gov", "educate.iowa.gov", "www.legis.iowa.gov"}


def test_the_sources_with_no_printed_address_are_named_in_left_out_and_there_is_no_stub_without_an_address():
    assert not [e for e in seed()["sources"] if e.get("stub")]
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Notice of Funding Opportunity", "Iowa Assessment Policy", "Employment and Training Hub", "Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "Reader defects"):
        assert needle in flat


def test_iowa_code_84a_19_is_requested_at_the_briefs_dated_address_and_the_lapse_is_recorded():
    entry = next(e for e in seed()["sources"] if e["id"] == "ia-code-84a-19")
    assert entry["url"] == "https://www.legis.iowa.gov/docs/code/2026/84A.19.pdf"
    text = SEED.read_text(encoding="utf-8")
    assert "composed by the builder" in text and "/docs/code/84A.19.pdf" in text

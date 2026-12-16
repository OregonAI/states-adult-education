"""North Carolina's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, the Code's two
adult education subchapters are slices of one PDF, and the pages and playbook the readers cannot read are stubs with their reason."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "north-carolina"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "north-carolina.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "nc-title-ii-plan-c.html", "portal-title-ii-indicators.html": "nc-title-ii-plan-indicators.html",
             "sbccc-entire-code.pdf": "nc-sbccc-1d-200.pdf", "guidance-release-memo.pdf": "nc-guidance-release-memo.pdf", "mphse-operating-guidelines.docx": "nc-mphse-operating-guidelines.docx"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    assert (SNAP / "nc-sbccc-1d-200.pdf").read_bytes() == (SNAP / "nc-sbccc-1e-500.pdf").read_bytes()
    forms = (SNAP / "nc-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-q4"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "North Carolina PYs 2024-2027" and "combined-plan" not in e["tags"]


def test_the_two_rules_are_slices_of_the_one_pdf_of_the_whole_code():
    rules = {e["id"]: e for e in seed()["sources"] if e["doc_type"] == "rule"}
    assert set(rules) == {"nc-sbccc-1d-200", "nc-sbccc-1e-500"}
    assert len({r["url"] for r in rules.values()}) == 1 and all(r["slice"] for r in rules.values())


def test_every_stub_gives_its_reason_and_the_pages_are_stubs_because_of_the_accordions():
    stubs = [e for e in seed()["sources"] if e.get("stub")]
    assert len(stubs) == 7 and all(e["stub_reason"] and e["issuing_body"] for e in stubs)
    assert len([e for e in stubs if e["format"] == "html"]) == 6 and all("accordion" in e["stub_reason"] for e in stubs if e["format"] == "html")
    assert [e["id"] for e in stubs if e["format"] == "pdf"] == ["nc-iet-playbook-2026"]


def test_every_source_is_on_an_official_north_carolina_host_or_the_portal():
    hosts = {e["url"].split("/")[2] for e in seed()["sources"]}
    assert hosts == {"wioaplans.dol.gov", "www.nccommunitycolleges.edu", "nccommunitycolleges.edu", "wordpress.nccommunitycolleges.edu"}


def test_left_out_records_the_five_classes_the_repealed_grant_appeal_rules_and_the_unread_accordions():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "REPEALED eff. May 1, 2025", "accordion", "CC25-080"):
        assert needle in flat

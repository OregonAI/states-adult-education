"""Michigan's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 15 Title II nodes are all named and held as eleven documents,
the statute is the Legislature's PDF, the two Department pages the Fetcher was refused are stubs that name the refusal, and the refusals are recorded."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "michigan"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "michigan.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_and_statute_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "mi-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "mi-title-ii-plan-indicators.html").read_bytes()
    assert (FIX / "mcl-388-1707.pdf").read_bytes() == (SNAP / "mi-mcl-388-1707.pdf").read_bytes()
    forms = (SNAP / "mi-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Michigan PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_the_statute_is_the_legislatures_pdf_for_the_one_section():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute"]
    assert [(e["citation"], e["format"], e["url"]) for e in statutes] == [
        ("MCL 388.1707", "pdf", "https://www.legislature.mi.gov/documents/mcl/pdf/MCL-388-1707.pdf")]


def test_the_two_refused_department_pages_are_stubs_that_name_the_refusal_and_are_recorded_as_refusals():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert sorted(stubs) == ["mi-leo-adult-education-program-administration", "mi-leo-hse"]
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for e in stubs.values():
        assert "HTTP 403" in e["stub_reason"] and "Lift:" in e["stub_reason"]
        assert e["id"] in flat
    assert "Refusals:" in flat

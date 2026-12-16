"""Missouri's seed list: the fixtures are unchanged bytes of the committed snapshots, the statutes and the rule are the pages the Revisor and the
Secretary of State print, the two PDFs of the Department and the Code's chapter 200 are stubs that name their cause, and no address is both seeded and
left out."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "missouri"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "missouri.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "mo-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "mo-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "mo-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_statute_page_and_department_pages_and_chapter_file_fixtures_are_the_committed_snapshots():
    assert (FIX / "rsmo-161-094.html").read_bytes() == (SNAP / "mo-rsmo-161-094.html").read_bytes()
    assert (FIX / "dese-iet-general-information.html").read_bytes() == (SNAP / "mo-dese-iet-general-information.html").read_bytes()
    assert (FIX / "dese-ael-site-review.html").read_bytes() == (SNAP / "mo-dese-ael-site-review.html").read_bytes()
    assert (FIX / "5c20-500.pdf").read_bytes() == (SNAP / "mo-5-csr-20-500-320.pdf").read_bytes()


def test_the_fifteen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 15 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Missouri PYs 2026-2027 (Mod)" and "combined-plan" in e["tags"]


def test_every_statute_is_a_section_page_of_the_revisors_site_and_cited_as_rsmo():
    statutes = [e for e in seed()["sources"] if e["doc_type"] == "statute" and not e.get("watch_only")]
    assert [e["citation"] for e in statutes] == ["RSMo 161.093", "RSMo 161.094", "RSMo 161.227", "RSMo 167.275"]
    for e in statutes:
        assert e["url"].split("//")[1].startswith("revisor.mo.gov/main/") and "section=" in e["url"]


def test_the_held_rule_is_cut_from_chapter_500_and_the_chapter_200_rule_is_a_stub_naming_the_ligature_check():
    rules = {e["id"]: e for e in seed()["sources"] if e["doc_type"] == "rule" and not e.get("watch_only")}
    assert sorted(rules) == ["mo-5-csr-20-200-310", "mo-5-csr-20-500-320"]
    assert rules["mo-5-csr-20-500-320"]["slice"]["section_end_before"].startswith("5 CSR 20-500.330")
    assert rules["mo-5-csr-20-200-310"]["stub"] is True and "may be a ligature" in rules["mo-5-csr-20-200-310"]["stub_reason"]


def test_the_two_department_pdfs_are_stubs_that_quote_the_readers_refusal_and_the_form_is_a_stub():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert sorted(stubs) == ["mo-5-csr-20-200-310", "mo-dese-ael-grant-allocations-fy27", "mo-dese-ael-policy-procedure-guide", "mo-form-hse-age-waiver"]
    for sid in ("mo-dese-ael-grant-allocations-fy27", "mo-dese-ael-policy-procedure-guide"):
        assert "invisible text layer" in stubs[sid]["stub_reason"]
        assert stubs[sid]["url"].startswith("https://dese.mo.gov/sites/g/files/zuston521/files/media/pdf/2026/")


def test_the_portal_home_page_is_recorded_by_address_and_no_refusal_is_claimed():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    assert PORTAL in flat and "Refusals: none." in flat

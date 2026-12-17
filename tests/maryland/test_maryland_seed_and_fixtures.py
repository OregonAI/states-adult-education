"""Maryland's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven
documents, COMAR 09.37.01 and .02 are held regulation by regulation, the four blank forms are stubs that name their cause, and the address that
answered 404 is recorded and not seeded."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "maryland"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "maryland.yml"
PORTAL = "https://wioaplans.dol.gov/"
COMMIT = "24036759808448b5626880d37ff6ab49d16b06e8"          # the commit whose license.md dedicates the content to the public domain from 2026-12-16


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_chapter_file_and_department_page_fixtures_are_the_committed_snapshots():
    assert (FIX / "comar-09-37-01.xml").read_bytes() == (SNAP / "md-comar-09-37-01-18.xml").read_bytes()
    assert (FIX / "comar-09-37-02.xml").read_bytes() == (SNAP / "md-comar-09-37-02-05.xml").read_bytes()
    assert (FIX / "labor-gedformswithdrawal.html").read_bytes() == (SNAP / "md-ged-underage-homeschool.html").read_bytes()
    assert (FIX / "labor-aeadulthsproposals.html").read_bytes() == (SNAP / "md-adult-high-school-solicitation-page.html").read_bytes()


def test_the_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "md-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "md-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "md-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan"]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Maryland PYs 2024-2027" and "combined-plan" in e["tags"]


def test_every_regulation_is_a_slice_of_its_chapters_file_pinned_to_the_public_domain_commit_and_cited_as_comar():
    rules = [e for e in seed()["sources"] if e["doc_type"] == "rule" and not e.get("watch_only")]
    cites = [f"COMAR 09.37.01.{n:02d}" for n in range(1, 21)] + [f"COMAR 09.37.02.{n:02d}" for n in range(1, 9)]
    assert [e["citation"] for e in rules] == cites
    for e in rules:
        ch, n = e["citation"].removeprefix("COMAR 09.37.").split(".")
        assert e["url"] == f"https://raw.githubusercontent.com/maryland-dsd/law-xml-codified/{COMMIT}/us/md/exec/comar/09/37/{ch}.xml"
        last = int(n) == {"01": 20, "02": 8}[ch]
        assert e["format"] == "xml" and e["slice"] == {"section_start": f".{n}", "section_end_before": "<end of file>" if last else f".{int(n) + 1:02d}"}


def test_the_four_blank_forms_are_stubs_that_say_why_and_name_what_lifts_them():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert sorted(stubs) == ["md-form-adult-high-school-application", "md-form-ged-school-withdrawal",
                             "md-form-home-instruction-verification", "md-form-nedp-credentialing-request"]
    for e in stubs.values():
        assert "blank form" in e["stub_reason"] and "Lift:" in e["stub_reason"]


def test_a_held_address_is_not_also_left_out_as_not_fetched_and_the_404_is_recorded():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    assert "https://labor.maryland.gov/adultliteracy/standards.shtml" in flat and "HTTP 404" in flat
    assert not any(e["url"].endswith("standards.shtml") for e in seed()["sources"])
    assert "Refusals: none." in flat


def _flat_left_out():
    return " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())


def test_the_recorded_statute_address_is_the_one_the_page_prints_with_its_ampersand():
    flat = _flat_left_out()
    printed = "StatuteText?article=ged&section=7-301"
    assert printed.encode() in (SNAP / "md-ged-underage-homeschool.html").read_bytes()
    assert printed in flat and "§ion" not in flat


def test_the_regs_site_notice_and_the_owners_ruling_are_recorded_and_the_watch_entries_on_the_site_are_gone():
    flat = _flat_left_out()
    assert "Please do not scrape. Instead, bulk download" in flat and "CC BY-NC-SA" in flat
    assert "2026-12-16" in flat and "checked for by hand" in flat and COMMIT in flat
    assert not [e["id"] for e in seed()["sources"] if "regs.maryland.gov" in e["url"]]


def test_the_forms_document_is_titled_with_the_portals_headings_not_a_placeholder():
    forms = [e for e in seed()["sources"] if e["id"] == "md-title_ii-plan-forms".replace("_", "-")][0]
    assert forms["title"].startswith("Adult Education and Family Literacy Act Program Certifications, Assurances, Authorizing or Certifying Representative")
    assert "TITLE" not in forms["title"]


def test_requests_made_before_the_restart_are_marked_as_such():
    flat = _flat_left_out()
    assert "before the restart" in flat
    assert "requested once on 2026-12-15" not in flat

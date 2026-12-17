"""The fixtures in tests/fixtures/district-of-columbia-title-ii and tests/fixtures/district-of-columbia are unchanged bytes of the committed snapshots (or of the nodes
the forms snapshot holds). The seed list's own shape for the District (ids, plan titles, plan type and cycle, stubs), the notices rule for code.dccouncil.gov (no
page requested, a stub with the printed words), and the two reader-defect stubs: no held text has a word with its `ti` dropped."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "district-of-columbia-title-ii"
SNAP = ROOT / "_meta" / "snapshots"
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "district-of-columbia.yml").read_text(encoding="utf-8"))
ENTRIES = SEED["sources"]
FORMS_NAMES = ['certifications', 'assurances', 'representative', 'gepa-1', 'pointer']


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item.html").read_bytes() == (SNAP / "dc-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "dc-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "dc-title-ii-plan-forms.html").read_bytes()
    for name in FORMS_NAMES:
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_page_fixtures_are_the_committed_snapshots():
    for fixture, snapshot in {"osse-ged-age-waiver": "dc-osse-ged-age-waiver-page", "osse-ged-tests": "dc-osse-ged-tests",
                              "osse-ged-registration-checklist": "dc-osse-ged-registration-checklist"}.items():
        assert (ROOT / "tests/fixtures/district-of-columbia" / f"{fixture}.html").read_bytes() == (SNAP / f"{snapshot}.html").read_bytes(), fixture


def test_every_id_starts_with_the_jurisdictions_code_and_is_unique():
    ids = [e["id"] for e in ENTRIES]
    assert len(ids) == len(set(ids))
    assert all(i.startswith("dc-") or i.startswith("watch-dc-") for i in ids)
    assert all(e["jurisdiction"] == "district-of-columbia" for e in ENTRIES)


PLAN_LABEL = {"b5b-i": r"III\. b\. 5\. B\. i\. ", "b5b-ii": r"III\. b\. 5\. B\. ii\. ", "a": r"a\. ", "b": r"b\. ", "c": r"c\. ", "d": r"d\. ",
              "e1": r"e\. 1\. ", "e2": r"e\. 2\. ", "f": r"f\. "}


def test_a_single_node_plan_entrys_title_is_the_items_heading_the_portal_prints_not_a_line_of_the_answer():
    plan = {e["id"].split("title-ii-plan-")[1]: e for e in ENTRIES if e["doc_type"] == "title_ii_plan"}
    assert set(plan) == set(PLAN_LABEL) | {"forms", "indicators"}
    for item, label in PLAN_LABEL.items():
        assert re.match(label, plan[item]["title"]), (item, plan[item]["title"])
        assert len(plan[item]["title"]) < 400


def test_the_plan_is_the_newest_the_portal_maps_the_unified_plan_has_no_combined_plan_tag_and_each_document_says_its_cycle():
    plan = [e for e in ENTRIES if e["doc_type"] == "title_ii_plan"]
    assert len(plan) == 11
    for e in plan:
        assert e["identity_text"] == "District of Columbia PYs 2026-2027 (Mod)" and "combined-plan" not in e["tags"]
        assert "Unified State Plan" in e["citation"]
    assert [e["url"] for e in ENTRIES if e.get("watch_only") and "wioaplans" in e["url"]] == ["https://wioaplans.dol.gov/node/585216"]


def test_the_fifteen_title_ii_nodes_are_all_named_and_the_forms_name_five():
    forms = next(e for e in ENTRIES if e["id"] == "dc-title-ii-plan-forms")
    assert len([forms["url"], *forms["bundle_urls"]]) == 5
    nodes = [e["url"] for e in ENTRIES if e["doc_type"] == "title_ii_plan"] + forms["bundle_urls"]
    assert len(nodes) == len(set(nodes)) == 15 and all(n.startswith("https://wioaplans.dol.gov/node/") for n in nodes)


def test_every_stub_names_what_would_lift_it_and_has_an_issuing_body_and_no_document():
    for e in ENTRIES:
        if e.get("stub"):
            assert "Lift:" in e["stub_reason"] and e["issuing_body"], e["id"]
            assert not list(SNAP.glob(f"{e['id']}.*")), e["id"]
            assert not list(ROOT.glob(f"*/district-of-columbia/{e['id']}.md")), e["id"]


def test_the_councils_code_site_is_not_a_source_and_its_section_is_read_from_the_pinned_bulk_xml():
    assert not [e["id"] for e in ENTRIES if "code.dccouncil.gov" in e["url"]]
    code = [e for e in ENTRIES if e["id"] == "dc-code-38-2608"]
    assert len(code) == 1 and not code[0].get("stub") and code[0]["format"] == "xml"
    assert code[0]["url"] == ("https://raw.githubusercontent.com/DCCouncil/law-xml-codified/16f4863fb21ba899769dd630c2f2c3747a599c16/"
                              "us/dc/council/code/titles/38/sections/38-2608.xml")
    assert (ROOT / "statutes" / "district-of-columbia" / "dc-code-38-2608.md").is_file() and (SNAP / "dc-code-38-2608.xml").is_file()
    assert not (SNAP / "dc-code-38-2608.html").exists()



def test_no_held_text_has_a_word_with_its_ligature_letters_dropped():
    """The shared PDF reader does not catch a ligature glyph with no mapped letters (`Educa on` for `Education`): two PDFs of the Office are stubs for it,
    and none of the documents held has one."""
    bad = re.compile(r"\b(?:Educa|Informa|Implementa|Applica|Instruc|Administra|Le)\s(?:on|ons|er|ers)\b")
    for path in list((ROOT / "_meta" / "snapshots").glob("dc-*.txt")):
        assert not bad.search(path.read_text(encoding="utf-8")), path.name
    stubbed = {e["id"] for e in ENTRIES if e.get("stub") and "ligature" in e["stub_reason"]}
    assert {"dc-osse-afe-assessment-policy-v6", "dc-osse-ogl-afe-1-2025", "dc-osse-afe-distance-education-policy"} <= stubbed


def test_the_unified_plan_and_the_grants_page_are_watched_and_nothing_held_is_from_an_unlicensed_host():
    held = [e for e in ENTRIES if not e.get("stub") and not e.get("watch_only")]
    hosts = {e["url"].split("/")[2] for e in held}
    assert hosts == {"wioaplans.dol.gov", "osse.dc.gov", "raw.githubusercontent.com"}      # the last: the Council's bulk XML of one Code section
    assert {e["id"] for e in ENTRIES if e.get("watch_only")} >= {"watch-dc-osse-afe-grant-competitions", "watch-dc-osse-afe-providers-and-partners"}


def test_the_district_holds_no_word_file_so_no_table_alt_text_note_is_needed():
    assert not list(SNAP.glob("dc-*.docx"))

"""Seam: the Revisor's rule pages the fill pass fetched on 2026-12-15 (real bytes in tests/fixtures/minnesota/; they are not held as
documents, so no committed snapshot equals them) and the seed list that records them. Rule 3500.3100 was the starting address; chapter
3500's table of parts and the Education Department's chapter list are the pages that reconcile it."""
from pathlib import Path

import yaml

from src.states import minnesota

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "minnesota"
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "minnesota.yml").read_text())
LEFT = "\n".join(item["text"] for item in SEED["left_out"])


def rule_text(name):
    return minnesota.revisor_to_text((FIX / name).read_bytes(), "rule")


def test_rule_3500_3100_as_the_revisor_prints_it_is_four_repealed_subparts_and_no_text():
    lines = rule_text("rule-3500-3100.html").splitlines()
    assert lines[:2] == ["Minnesota Administrative Rules", "3500.3100"]
    subparts = [l for l in lines if l.startswith("Subp")]
    assert len(subparts) == 4 and all("[Repealed" in l for l in subparts)
    assert lines[-1] == "Published Electronically: September 5, 2017"


def test_no_part_of_chapter_3500_still_in_force_is_about_equivalency_or_adult_education():
    rows = [l.split(" | ", 1) for l in rule_text("rules-chapter-3500.html").splitlines() if l.startswith("3500.")]
    in_force = [title for number, title in rows if "Repealed" not in title]
    assert len(rows) == 46 and in_force == ["INCLUSIVE EDUCATIONAL PROGRAM.", "EXPERIMENTAL AND FLEXIBLE SCHOOL YEAR PROGRAMS.",
                                            "DEFINITIONS FOR PUPIL FEES."]
    assert ("3500.3100", "Repealed by subpart") in [tuple(r) for r in rows]


def test_the_seed_list_records_the_starting_address_and_the_pages_that_reconciled_it_and_holds_no_rule():
    assert "https://www.revisor.mn.gov/rules/3500.3100/ (200)" in LEFT and "repealed" in LEFT.lower()
    assert "https://www.revisor.mn.gov/rules/agency/129 (200)" in LEFT
    assert not [s for s in SEED["sources"] if s["doc_type"] == "rule" and not s.get("watch_only")]
    assert not (ROOT / "rules" / "minnesota").exists()
    watched = {s["url"] for s in SEED["sources"] if s.get("watch_only")}
    assert {"https://www.revisor.mn.gov/rules/3500/", "https://www.revisor.mn.gov/rules/agency/129"} <= watched

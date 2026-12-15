"""Seam: the committed Idaho seed list after the fill pass (2026-12-15). The starting addresses the pass was given are each recorded
by address with the status the Fetcher returned, and the rule it was asked to find is not invented."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "idaho.yml").read_text())
LEFT = "\n".join(item["text"] for item in SEED["left_out"])


def test_the_ged_starting_address_is_recorded_with_its_redirect_to_the_page_already_held():
    assert "https://cte.idaho.gov/students/ged/ (200)" in LEFT and "id-cte-ged" in LEFT
    assert any(s["id"] == "id-cte-ged" for s in SEED["sources"])


def test_idapa_08_02_01_is_left_out_with_why_no_address_was_found_and_has_no_rule_entry():
    assert "08.02.01" in LEFT and "script" in LEFT
    assert not [s for s in SEED["sources"] if s["doc_type"] == "rule" and not s.get("watch_only")]
    assert not (ROOT / "rules" / "idaho").exists()


def test_the_rules_division_pages_fetched_in_the_fill_pass_are_recorded_by_address():
    assert "https://adminrules.idaho.gov/cumulative-index/ (200)" in LEFT
    assert "https://adminrules.idaho.gov/current-rules/" in {s["url"] for s in SEED["sources"]}

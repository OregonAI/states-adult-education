"""Seam: the seed titles of the single-node Title II entries of Georgia, Iowa, North Carolina, Colorado and Pennsylvania.

A title is the portal's own heading of the item ("a. Aligning of Content Standards ...", "III. b. 5. B. i. Describe ..."), the same as in the
states already held, never the first line of the state's answer (`check_title_ii` would then check nothing)."""
import re
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
STATES = ("georgia", "iowa", "north-carolina", "colorado", "pennsylvania")
HEADING = re.compile(r"^(III\. b\. 5\. B\. (i|ii)\. Describe |[a-f]\. ([12]\. Describe |[A-Z])|Adult Education and Literacy Program Performance Indicators$)")


@pytest.mark.parametrize("state", STATES)
def test_a_single_node_title_ii_entry_is_titled_with_the_portals_item_heading(state):
    entries = [e for e in yaml.safe_load((ROOT / "_meta" / "sources" / f"{state}.yml").read_text(encoding="utf-8"))["sources"]
               if e["doc_type"] == "title_ii_plan" and not e.get("bundle_urls")]
    assert len(entries) == 10
    for e in entries:
        assert HEADING.match(e["title"]), (e["id"], e["title"][:80])
        assert len(e["title"]) < 400, e["id"]

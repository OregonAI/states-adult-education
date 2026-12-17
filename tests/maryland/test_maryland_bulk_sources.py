"""Seam: Maryland's seed file, held documents and snapshots. By the owner's ruling of 2026-12-16 no page of regs.maryland.gov is a source or a
watch entry: the 28 regulations are read from the Division of State Documents' bulk XML, each file pinned to the full commit whose license.md
promises to dedicate the content to the public domain from 2026-12-16, and no snapshot or fixture holds a page of the site."""
import re
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
SCRAPED = "regs.maryland.gov"
COMMIT = "24036759808448b5626880d37ff6ab49d16b06e8"


def entries():
    return yaml.safe_load((ROOT / "_meta" / "sources" / "maryland.yml").read_text(encoding="utf-8"))["sources"]


def test_no_seed_entry_or_watch_entry_is_on_the_site_that_asks_not_to_be_scraped():
    assert [e["id"] for e in entries() if urlsplit(e["url"]).hostname == SCRAPED] == []


def test_every_regulation_is_a_file_of_the_bulk_repository_pinned_to_its_full_commit():
    rules = [e for e in entries() if e["doc_type"] == "rule"]
    assert len(rules) == 28
    for e in rules:
        assert re.fullmatch(rf"https://raw\.githubusercontent\.com/maryland-dsd/law-xml-codified/{COMMIT}/us/md/exec/comar/09/37/0[12]\.xml", e["url"]), e["id"]


def test_no_held_regulation_has_a_source_url_on_the_site_and_each_has_an_xml_snapshot_and_no_html_one():
    for e in entries():
        if e["doc_type"] != "rule":
            continue
        doc = (ROOT / "rules" / "maryland" / f"{e['id']}.md").read_text(encoding="utf-8")
        assert urlsplit(re.search(r"(?m)^source_url: (\S+)", doc).group(1)).hostname != SCRAPED, e["id"]
        assert (ROOT / "_meta" / "snapshots" / f"{e['id']}.xml").is_file()
        assert not (ROOT / "_meta" / "snapshots" / f"{e['id']}.html").exists()


def test_no_fixture_or_snapshot_of_maryland_is_a_page_of_the_site():
    folders = [ROOT / "tests" / "fixtures" / "maryland", ROOT / "_meta" / "snapshots"]
    for folder in folders:
        for path in folder.glob("*"):
            if not path.is_file() or not re.match(r"(md-|comar|labor|portal|law-xml)", path.name):
                continue
            head = path.read_bytes()[:200_000]
            assert b"Please do not scrape" not in head, path.name       # the footer every page of the site prints


def test_the_seed_file_says_the_site_is_not_requested_and_new_publications_are_checked_by_hand():
    text = (ROOT / "_meta" / "sources" / "maryland.yml").read_text(encoding="utf-8")
    assert "checked for by hand" in text and "2026-12-16" in text

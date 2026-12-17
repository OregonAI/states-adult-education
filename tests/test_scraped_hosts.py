"""Seam: the seed files, held documents and snapshots of every state. By the owner's ruling of 2026-12-16 no page of regs.maryland.gov or
code.dccouncil.gov is a source or a watch entry (a stub's lead address included), no document's source_url is on them, and the regulations and
the Code section are read from the official bulk downloads, each file pinned to a full commit."""
import re
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCRAPED = {"regs.maryland.gov", "code.dccouncil.gov"}


def on_scraped_site(url):
    host = urlsplit(url).hostname or ""
    return any(host == h or host.endswith("." + h) for h in SCRAPED)
SEEDS = sorted((ROOT / "_meta" / "sources").glob("*.yml"))
ROOTS = ("statutes", "rules", "policies", "procedures", "title-ii-plans", "grant-competitions")


def test_no_seed_entry_of_any_state_is_on_a_site_that_asks_not_to_be_scraped():
    bad = [(f.stem, e["id"]) for f in SEEDS for e in yaml.safe_load(f.read_text(encoding="utf-8"))["sources"]
           if on_scraped_site(e["url"])]
    assert bad == []


def test_no_held_document_has_a_source_url_on_those_sites():
    bad = []
    for root in ROOTS:
        for path in (ROOT / root).rglob("*.md"):
            m = re.search(r"(?m)^source_url: (\S+)", path.read_text(encoding="utf-8"))
            if m and on_scraped_site(m.group(1)):
                bad.append(str(path.relative_to(ROOT)))
    assert bad == []


def test_the_district_section_is_a_file_of_the_councils_repository_pinned_to_its_full_commit():
    e = next(e for e in yaml.safe_load((ROOT / "_meta" / "sources" / "district-of-columbia.yml").read_text(encoding="utf-8"))["sources"]
             if e["id"] == "dc-code-38-2608")
    assert re.fullmatch(r"https://raw\.githubusercontent\.com/DCCouncil/law-xml-codified/16f4863fb21ba899769dd630c2f2c3747a599c16/"
                        r"us/dc/council/code/titles/38/sections/38-2608\.xml", e["url"]) and e["format"] == "xml"


def test_the_seed_file_of_the_district_records_the_ruling_and_the_hand_check_that_replaces_a_watch_entry():
    text = (ROOT / "_meta" / "sources" / "district-of-columbia.yml").read_text(encoding="utf-8")
    assert "checked for by hand" in text and "2026-12-16" in text


def test_the_host_check_also_catches_a_subdomain():
    assert on_scraped_site("https://www.regs.maryland.gov/x") and on_scraped_site("https://code.dccouncil.gov/x")
    assert not on_scraped_site("https://raw.githubusercontent.com/x") and not on_scraped_site("https://notregs.maryland.gov.example/x")

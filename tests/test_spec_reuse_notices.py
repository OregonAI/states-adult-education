"""Seam: docs/spec.md, Corpus rules 15 records the owner's ruling of 2026-12-15 on reuse notices, as corpus 1's rule 11 does: statutes and rules are held where a site prints a
general reuse notice, the state's notice is printed on the document, and what the ruling does not cover is said not to be decided. The cases it names are the ones this corpus holds."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = (ROOT / "docs" / "spec.md").read_text(encoding="utf-8")


def rule_15() -> str:
    m = re.search(r"^15\. \*\*Reuse notices \(owner ruling, 2026-12-15\)\.\*\*(.*?)(?=^## )", SPEC, re.S | re.M)
    assert m, "docs/spec.md, Corpus rules has no rule 15 on reuse notices"
    return " ".join(m.group(1).split())


def test_the_rule_says_statutes_and_rules_are_held_and_the_states_notice_is_printed_on_the_document():
    r = rule_15()
    assert "Statutes and rules are held even where the official site prints a general reuse notice" in r
    assert "the state's own notice is printed on the document, in its curator notes, word for word, with its source named" in r
    assert "Nothing is removed" in r


def test_the_rule_names_the_cases_this_corpus_holds_and_the_one_it_leaves_a_stub_for_another_reason():
    r = rule_15()
    for case in ("22 Pa. Code section 4.72", "No part of the information on this site may be reproduced for profit or sold for profit.",
                 "South Carolina Code of Laws chapter 59-43", "S.C. Code Regs. 43-237.1 and 43-259", "This information is intended for personal, not commercial, uses.",
                 "Utah Code sections stay stubs", "script shell"):
        assert case in r, case


def test_the_rule_says_what_it_does_not_decide_and_does_not_present_it_as_decided():
    r = rule_15()
    assert "Not decided" in r and "not touched or written about as if decided" in r
    undecided_part = r.split("Not decided")[1].split("Decided (owner ruling, 2026-12-16)")[0]
    for undecided in ("ed.sc.gov", "North Dakota", "Alaska", "West Virginia", "wvde.us"):
        assert undecided in undecided_part, undecided
    for decided in ("Maryland", "code.dccouncil.gov"):             # ruled on 2026-12-16: read from the official bulk downloads
        assert decided not in undecided_part, decided


def test_the_rule_records_the_ruling_of_2026_12_16_on_sites_that_ask_not_to_be_scraped():
    r = rule_15()
    assert "Decided (owner ruling, 2026-12-16)" in r and "no page of the site is requested again" in r
    for fact in ("github.com/maryland-dsd/law-xml-codified", "github.com/DCCouncil/law-xml-codified", "CC0 1.0 180 days after its publication on 2026-06-19",
                 "nothing is held from them", "checked by hand", "Still not decided"):
        assert fact in r, fact

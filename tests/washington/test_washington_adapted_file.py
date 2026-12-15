"""The part of src/states/washington.py that is corpus 1's, unchanged. The file is adapted (it gains the Title II reader's hooks, the
handbook page reader and a looser policy-title pattern: docs/research/washington-adult-education-and-sources.md), so it is not a
row of src/COPIED.md; this test is its integrity check. Each function and constant below is hashed as source text. The literal
hashes were computed from OregonAI/states-career-technical-education src/states/washington.py at a4bc969 (not from this repo's
file), so a change to one of them fails here; the change then belongs in corpus 1 first (CLAUDE.md, Hard rule 3)."""
import ast
import hashlib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS_1_COMMIT = "a4bc969"
UNCHANGED = {
    "_check_leg_chapter": "f73dc4f2986c5297da84f997767dde4d1a37dd3f59d538133028d714e5f6910b",
    "_check_leg_slice": "981564629e8d7587c4d26d0ee05148601a3cbe2ed71b84c6b4702261e867a0ae",
    "_check_policy": "972d7fd68cc6be5cd1d7c3e26311db38b4afa6dfba31c6311f5ba9d29441d297",
    "_headings": "87103b7f5dcc526511b455b780abf668487eb310e778f7fcb834edf9fa85dee9",
    "_inline": "ae6ce1389d6178e9b4921db1ac6970d2afd1926dca3d1c78ae587f7daf1837f8",
    "_lines": "81c3a5665916438fb9180352732ac5f24c599848f2491eaa73221ae632e12f53",
    "_rule_effective_date": "9d520c4216c3bcb92ffcc90440ed5b5aaf73f0bbb7766969007fe8fedd156722",
    "_section_lines": "6ee482eec1886360c3d37b8064809e00229874ad5e5cf609726bbdb6626c370f",
    "_section_page": "647856ba25aab211df87d3e6a4cd8a298ea0cac510e08e19e95e6b1a0a7d477f",
    "_sections": "ab546482233165d464f207924bb4b7f9b4da55cc3abffa97de73e62fd3afea39",
    "legislature_html_to_text": "fc50445be6f387f2c2a6fc10355742f2a5d96dbae92753da18af2ae813e11b01",
    "sbctc_policy_to_text": "e23c7558284e158b1beb639dfef709021577dc04e0d4b1c3bf3439201d411113",
}
UNCHANGED_CONSTANTS = {
    "CHAPTER_END": "3a9837e9143d3ad459f3ea7365b029c229ca31f34f6c6eb6c64378d28a21bca8",
    "_ACCORDION": "fda6382e9e6ba30175d19b3484f7f9a9fe2ba9ce585d3db24f145e29b9bcf314",
    "_ANCHOR": "82362548f9060050029fd0a1c52c3d702363abb1d90e2ba3e30d9f363b90594d",
    "_CHAPTER_CITE": "833de2c1382563fcc09b454252e3f6968d958db693dbb770e9c9cfdc49066e42",
    "_EFFECTIVE": "d487ff828ef969c1f84fff087fcea75291a0831630fd70bc6e2b650e84fe56d8",
    "_H3": "2263f9a70d760e75e7683a65389505fdb8afca25c076ee5bf0c3a082b6f79559",
    "_HEADING": "be9d88489b567b85e66373bd5992157eb95209efd01b2cd13c250d2cc898fccc",
    "_LAST_UPDATE": "5cb86694a86792778f3a5b212f339b48c6b07c03ca52910621fc1a98ad4b79ad",
    "_LEG_READING": "75d4f24efdf30401799747f40fc2224b982cf7b21e99a93346326eea766dbf0a",
    "_NOT_IN_FORCE": "e0e211dc0b839ce4b4b1e3f6ddbadab1ded20bc96aadcb539e30e8b4b0b2d707",
    "_NUM": "40407b6d2a744045d7cd672395413ad28b5249a44ea09e7dee430ea00b36ccd1",
    "_POLICY_CITE": "bee70e3342fd8ef3619ec612fd0cf15e2c68e34396906778f98970e4aace21c8",
    "_REGION_START": "14949bbda9caec88642fe6fc2acfc7a044ab2fe233781a27b9d298aadaf17b94",
    "_SECTION_CITE": "13effdde93f83f404546601dc6cf9c8600d912f03547f9eb774f34f1c24f4479",
    "_SECTION_PAGE": "9beb09307fcaf1871b0b8e9a4e6ba0cdf134aa9d138aa2ac01f15b9b891c35f5",
    "_SECTION_PAGE_END": "2866ec1083bcaa0fa1f7b0ed509a279631308723f559743ff87bf664beff0bbe",
    "_WSR_ENTRY": "928e29d2a02cb6156f354142f33f8bbe864b3c42ef9b164b0943d8c54b49599a",
}


def _text():
    return (ROOT / "src" / "states" / "washington.py").read_text()


@pytest.mark.parametrize("name", sorted(UNCHANGED))
def test_a_function_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {n.name: ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED[name], f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first"


@pytest.mark.parametrize("name", sorted(UNCHANGED_CONSTANTS))
def test_a_constant_taken_from_corpus_1_is_still_corpus_1s_text(name):
    text = _text()
    found = {ast.unparse(n.targets[0]): ast.get_source_segment(text, n) for n in ast.parse(text).body if isinstance(n, ast.Assign)}
    assert hashlib.sha256(found[name].encode()).hexdigest() == UNCHANGED_CONSTANTS[name], (
        f"{name} differs from corpus 1 at {CORPUS_1_COMMIT}: fix it there first")


def test_the_file_names_the_corpus_1_commit_it_was_adapted_from_and_the_note_that_lists_what_changed():
    first = _text().splitlines()[0]
    assert CORPUS_1_COMMIT in first and "docs/research/washington-adult-education-and-sources.md" in first
    assert (ROOT / "docs" / "research" / "washington-adult-education-and-sources.md").is_file()

"""Seam: _meta/domain.yml, the domain pack, read as the seed check and the agents read it.

Expected values are literals taken from docs/spec.md ("_meta/domain.yml (the text to be written)", Scope and the tag
list), never recomputed from the file under test."""
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = yaml.safe_load((ROOT / "_meta" / "domain.yml").read_text())

SPEC_TAGS = {
    "governance", "funding", "providers", "accountability", "standards-instruction", "english-language",
    "iet-career-pathways", "corrections", "hse", "adult-diploma", "youth-16-17", "learner-eligibility",
    "combined-plan", "repost",
}
SPEC_TYPES = {"statute", "rule", "policy", "procedure", "title_ii_plan", "grant_competition"}
SPEC_TERMS = [
    "adult education", "adult basic education", "adult basic skills", "adult literacy", "adult high school diploma",
    "high school equivalency", "GED", "HiSET", "English as a second language", "English language acquisition",
    "integrated English literacy and civics", "integrated education and training",
    "Adult Education and Family Literacy Act", "Title II",
]


def test_the_tag_vocabulary_is_exactly_the_fourteen_tags_of_the_spec():
    assert set(DOMAIN["tags"]) == SPEC_TAGS
    assert len(DOMAIN["tags"]) == 14


@pytest.mark.parametrize("tag", sorted(SPEC_TAGS))
def test_every_tag_has_a_description(tag):
    assert isinstance(DOMAIN["tags"][tag], str) and DOMAIN["tags"][tag].strip()


def test_there_is_no_level_tag_because_this_corpus_has_no_levels():
    assert not [t for t in DOMAIN["tags"] if t.startswith("level-")]


def test_the_instrument_types_are_the_six_of_the_spec_each_described():
    assert set(DOMAIN["instrument_types"]) == SPEC_TYPES
    assert all(str(v).strip() for v in DOMAIN["instrument_types"].values())


def test_no_executive_order_type_is_declared_because_none_was_found():
    assert "executive_order" not in DOMAIN["instrument_types"]


def test_the_scope_statement_names_adult_education_hse_and_the_title_ii_plan_sections():
    scope = " ".join(DOMAIN["scope"].split())
    for needle in ("adult education and literacy", "English language instruction for adults",
                   "high school equivalency (HSE)", "adult high school diploma", "Title II (AEFLA)", "WIOA plan"):
        assert needle in scope, needle


def test_the_inclusion_test_has_the_two_legs_obligated_party_and_subject():
    legs = DOMAIN["inclusion_test"]
    assert len(legs) == 2
    assert "obligated party" in legs[0].lower() and "state-level body" in legs[0]
    assert "subject" in legs[1].lower() and "adult_education_terms" in legs[1] and "Title II item" in legs[1]


def test_the_term_list_is_the_fourteen_terms_of_the_spec_and_a_list_of_strings():
    terms = DOMAIN["adult_education_terms"]
    assert terms == SPEC_TERMS
    assert "cte_terms" not in DOMAIN


def test_the_out_list_names_every_exclusion_of_the_spec():
    out = " ".join(DOMAIN["out_of_scope"]).lower()
    for needle in ("federal-reference", "34 cfr parts 463 and 462", "wioa title i", "eligible training provider",
                   "calendars and provider lists", "national career readiness certificate",
                   "individual colleges and school districts", "bills not yet enacted", "blank forms and templates",
                   "legacy .doc", "scanned pdf", "interagency agreements and memoranda",
                   "test content", "vendor", "grant applications", "provider files", "monitoring records"):
        assert needle in out, needle


def test_domain_yml_lists_no_states_because_they_are_the_files_in_sources():
    assert "states" not in DOMAIN

"""Seam: _meta/corpus.yml as the toolkit loads it (corpus_toolkit.config.load), the one reader that counts."""
from pathlib import Path

import yaml
from corpus_toolkit import config as config_mod

ROOT = Path(__file__).resolve().parent.parent
CFG = config_mod.load(ROOT / "_meta" / "corpus.yml")
RAW = yaml.safe_load((ROOT / "_meta" / "corpus.yml").read_text())
DOMAIN = yaml.safe_load((ROOT / "_meta" / "domain.yml").read_text())


def test_the_corpus_is_named_for_the_repo_and_is_a_document_corpus():
    assert CFG.id == "states-adult-education"
    assert CFG.archetype == "document"


def test_the_two_declared_types_are_verbatim_and_procedure_is_not_redeclared():
    assert CFG.extra_doc_types == {"title_ii_plan": True, "grant_competition": True}


def test_each_instrument_type_has_one_content_root_of_its_own():
    roots = {r.doc_type: r.path for r in CFG.content_roots}
    assert roots == {"statute": "statutes", "rule": "rules", "policy": "policies", "procedure": "procedures",
                     "title_ii_plan": "title-ii-plans", "grant_competition": "grant-competitions"}


def test_the_content_root_doc_types_are_the_domain_instrument_types():
    assert {r.doc_type for r in CFG.content_roots} == set(DOMAIN["instrument_types"])


def test_the_disclaimer_marker_and_front_door_are_set():
    assert CFG.disclaimer_marker == "NON-AUTHORITATIVE"
    assert CFG.authoritative_source.startswith("https://github.com/OregonAI/states-adult-education")


def test_provenance_thresholds_are_declared():
    assert RAW["provenance"]["coverage_fail_threshold"] == 0.70


def test_the_server_is_configured_under_mcp_and_erf_id_is_served_from_there_never_from_plugins():
    # states-government-it#68: the toolkit reads extra_document_fields only from `mcp:` (Hard rule 12).
    assert RAW["mcp"]["server_name"] == "states-adult-education"
    assert "extra_document_fields" not in (RAW.get("plugins") or {})
    assert CFG.mcp_extra_document_fields == ["erf_id"]


def test_the_toolkit_would_serve_an_extra_field_declared_under_mcp(tmp_path):
    raw = dict(RAW, mcp=dict(RAW["mcp"], extra_document_fields=["text_source"]))
    (tmp_path / "_meta").mkdir()
    (tmp_path / "_meta" / "corpus.yml").write_text(yaml.safe_dump(raw))
    assert config_mod.load(tmp_path / "_meta" / "corpus.yml").mcp_extra_document_fields == ["text_source"]


def test_the_semantic_search_keys_are_corpus_1s_model_and_revision():
    # The owner's pin (Hard rule 11; spec "Serving"): literals, not read back from the file under test.
    plugins = RAW["plugins"]
    assert plugins["semantic_backend"] == "model2vec"
    assert plugins["semantic_model"] == "minishlab/potion-retrieval-32M"
    assert plugins["semantic_model_revision"] == "6fc8051fab2a1e0ee76689cf08c853792ac285e7"
    assert plugins["semantic_search_module"] == "corpus_toolkit.semantic.search"
    assert plugins["extra_schema_checks"] == []


def test_the_manifest_path_is_set_exactly_when_a_state_has_a_seed_file():
    # The toolkit refuses an empty manifest directory ("Refusing to report zero sources as success"), so
    # corpus-generate-status cannot run on it. Until the first state file exists the key is null; the
    # moment one exists it must be set, or the drift run and STATUS.md go blind to that state.
    states = sorted((ROOT / "_meta" / "sources").glob("*.yml"))
    if states:
        assert CFG.source_manifest_path == ROOT / "_meta" / "sources"
    else:
        assert CFG.source_manifest_path is None


def test_there_is_no_eval_folder_and_no_crosswalk():
    # Hard rule 10: no permanent retrieval test set, no questions file, no baseline.
    assert not (ROOT / "_meta" / "eval").exists()
    assert not (ROOT / "src" / "eval_questions.py").exists()
    assert not list((ROOT / "_meta").glob("*crosswalk*"))

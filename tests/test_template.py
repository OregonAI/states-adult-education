"""Seam: _meta/templates/document.md against this repo. The template is what documents.md tells agents to
start from; nothing else compares its `corpus:` with config.id (the toolkit fills it with setdefault)."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (ROOT / "_meta" / "templates" / "document.md").read_text()


def test_the_template_names_this_corpus_not_a_sibling():
    corpus_id = yaml.safe_load((ROOT / "_meta" / "corpus.yml").read_text())["corpus"]["id"]
    assert re.search(rf'^corpus: "{re.escape(corpus_id)}"$', TEMPLATE, flags=re.M)
    for sibling in ("states-government-it", "states-career-technical-education"):
        assert sibling not in TEMPLATE


def test_the_template_points_only_at_files_and_keys_this_repo_has():
    assert "domain.yml `states`" not in TEMPLATE
    for m in re.findall(r"\bsrc/[\w/]+\.py", TEMPLATE):
        assert (ROOT / m).is_file(), m


def test_the_template_carries_the_frontmatter_fields_of_the_spec():
    fields = ["schema_version", "corpus", "jurisdiction", "id", "title", "doc_type", "citation", "authority_level",
              "issuing_body", "source_url", "source_format", "retrieved", "source_sha256", "effective_date",
              "source_version", "status", "content_mode", "conversion_notes", "last_verified", "verified_by",
              "maintainer", "relationships", "tags"]
    front = TEMPLATE.split("---")[1]
    assert set(fields) <= set(re.findall(r"^([a-z0-9_]+):", front, flags=re.M))
    assert re.search(r'^last_verified: ""', front, flags=re.M) and re.search(r'^verified_by: ""', front, flags=re.M)

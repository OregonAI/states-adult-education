"""Seam: src.states.check_identity for a Kentucky Revised Statutes section, which the Legislative Research Commission publishes as
one PDF per section and the shared PDF reader turns to text. The fixture tests/fixtures/kentucky/krs-151b-406.pdf is the real PDF of
KRS 151B.406 fetched on 2026-12-15 through the corpus Fetcher."""
from pathlib import Path

import pytest

from src import ingest_common as ic
from src import states

FIX = Path(__file__).resolve().parent.parent / "fixtures" / "kentucky"
TEXT = ic.pdf_to_text((FIX / "krs-151b-406.pdf").read_bytes())
SRC = {"id": "ky-krs-151b-406", "jurisdiction": "kentucky", "doc_type": "statute", "citation": "KRS 151B.406", "format": "pdf",
       "title": "KRS 151B.406 Office of Adult Education -- Educational strategy and responsibilities -- Organization -- Sole agency for developing and approving state plans."}


def test_the_section_pdf_opens_on_its_number_and_its_caption():
    assert TEXT.split(None, 1)[0] == "151B.406"
    assert "Office of Adult Education" in TEXT.splitlines()[0]


def test_a_pdf_of_the_cited_section_is_the_cited_instrument():
    states.check_identity({**SRC, "identity_text": "Office of Adult Education -- Educational strategy and responsibilities -- Organization -- Sole agency for developing and approving state plans."}, TEXT, "pdf")


def test_a_pdf_of_another_number_is_not_the_cited_section():
    with pytest.raises(ValueError, match="is not KRS 151B.40"):
        states.check_identity({**SRC, "citation": "KRS 151B.40"}, TEXT, "pdf")
    with pytest.raises(ValueError, match="is not KRS 151B.407"):
        states.check_identity({**SRC, "citation": "KRS 151B.407"}, TEXT, "pdf")


def test_a_statute_gets_no_effective_date_and_no_version_from_the_state_module():
    assert states.effective_date(TEXT, "statute", "kentucky") is None
    assert states.source_version(TEXT, "statute", "kentucky", "pdf") == ""

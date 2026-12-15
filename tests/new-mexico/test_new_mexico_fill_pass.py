"""Seam: the committed New Mexico documents and seed list from the fill pass (the Division's pages, policy and competitions). The
expected strings are read off the real files the Division published (the bytes in _meta/snapshots, fetched 2026-12-15)."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
SEED = yaml.safe_load((ROOT / "_meta" / "sources" / "new-mexico.yml").read_text())
BY_ID = {s["id"]: s for s in SEED["sources"]}


def doc(folder, sid):
    return (ROOT / folder / "new-mexico" / f"{sid}.md").read_text()


def test_the_aefla_competition_held_is_the_pdf_the_divisions_page_prints_not_the_earlier_file_named_by_address():
    src = BY_ID["nm-hed-aefla-rfa-2025-2029"]
    assert src["url"].endswith("New_Mexico_AE_RFA_2025-2029_2.pdf")
    assert not any(s["url"].endswith("New_Mexico_AE_RFA_2025-2029_1.pdf") for s in SEED["sources"])
    assert any("New_Mexico_AE_RFA_2025-2029_1.pdf" in item["text"] and "not held" in item["text"] for item in SEED["left_out"])


def test_the_rule_refused_by_the_state_records_center_is_a_stub_that_names_the_status_and_what_lifts_it():
    stub = BY_ID["nm-nmac-6-30-3"]
    assert stub["stub"] is True and "403" in stub["stub_reason"] and "Lift:" in stub["stub_reason"]
    assert not (ROOT / "rules" / "new-mexico").exists()


def test_every_stub_names_what_would_lift_it_and_none_has_a_document():
    stubs = [s for s in SEED["sources"] if s.get("stub")]
    assert len(stubs) == 6
    for s in stubs:
        assert "Lift:" in s["stub_reason"], s["id"]
        assert not list(ROOT.glob(f"*/new-mexico/{s['id']}.md")), s["id"]


def test_the_competition_documents_carry_the_text_of_their_files():
    rfa = doc("grant-competitions", "nm-hed-aefla-rfa-2025-2029")
    assert "REQUEST FOR APPLICATION" in rfa and "JULY 1, 2025 – JUNE 30, 2029" in rfa
    sf = doc("grant-competitions", "nm-hed-literacy-rfa-santa-fe-2027-2028")
    assert "Santa Fe County, New Mexico" in sf and "February 1, 2027 – June 30, 2028" in sf
    assert "RFP# 26-950-6819-00035" in doc("grant-competitions", "nm-hed-ae-professional-development-rfp-fy27-30")



def test_the_6_30_3_stub_does_not_assert_an_issuer_no_fetched_page_shows():
    stub = BY_ID["nm-nmac-6-30-3"]
    assert "Higher Education Department" not in stub["issuing_body"]
    assert stub["issuing_body"].strip() and "not shown" in stub["issuing_body"].lower()


def test_the_departments_rulemaking_page_printed_on_every_fetched_page_is_named_as_a_lead_not_called_absent():
    # /data-reports/rulemaking is printed in the navigation of the fetched HSE page snapshot
    assert 'href="/data-reports/rulemaking"' in (ROOT / "_meta" / "snapshots" / "nm-hed-high-school-equivalency.html").read_text()
    text = " ".join(item["text"] for item in SEED["left_out"])
    assert "https://hed.nm.gov/data-reports/rulemaking" in text and "not fetched" in text


def test_the_divisions_esl_and_family_literacy_pages_are_left_out_with_a_reason():
    item = next(i["text"] for i in SEED["left_out"] if "English as a Second Language" in i["text"])
    assert "sibling" in item and "owner" in item

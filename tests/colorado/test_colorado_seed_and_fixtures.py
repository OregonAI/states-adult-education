"""Colorado's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, and what could not be fetched or
read (the challenged grantees page, the script-only rule PDFs) is a stub with its reason."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "colorado"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "colorado.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "co-title-ii-plan-c.html", "portal-title-ii-indicators.html": "co-title-ii-plan-indicators.html",
             "state-assessment-policy.docx": "co-state-assessment-policy.docx"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "co-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-q4"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents_each_with_the_combined_plan_tag():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "Colorado PYs 2024-2027" and "combined-plan" in e["tags"]


def test_the_rules_are_stubs_because_the_pdf_address_is_only_in_a_script_and_the_grantees_page_because_of_the_challenge():
    stubs = {e["id"]: e for e in seed()["sources"] if e.get("stub")}
    assert set(stubs) == {"co-ccr-301-2", "co-ccr-301-98", "co-cde-current-grantees-page"}
    assert all("script" in stubs[i]["stub_reason"] and "composed" in stubs[i]["stub_reason"] for i in ("co-ccr-301-2", "co-ccr-301-98"))
    assert "403" in stubs["co-cde-current-grantees-page"]["stub_reason"] and "Cloudflare" in stubs["co-cde-current-grantees-page"]["stub_reason"]
    assert not any("/CCR/Upload" in e["url"] for e in seed()["sources"])


def test_the_one_policy_held_is_the_assessment_policy_with_its_effective_date():
    docs = [e for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only") and e["doc_type"] != "title_ii_plan"]
    assert [e["id"] for e in docs] == ["co-state-assessment-policy"] and docs[0]["format"] == "docx"
    text = (ROOT / "policies" / "colorado" / "co-state-assessment-policy.md").read_text(encoding="utf-8")
    assert "effective_date: '2024-07-01'" in text or "effective_date: 2024-07-01" in text


def test_left_out_records_the_five_classes_the_truncated_request_and_the_challenge():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Class (a)", "Class (b)", "Class (c)", "Class (d)", "Class (e)", "G6", "truncated address", "HTTP 500", "403"):
        assert needle in flat

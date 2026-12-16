"""The fixtures in tests/fixtures/kansas are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot holds): a
test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "kansas"
SNAP = ROOT / "_meta" / "snapshots"
SAME = {"ksa-74-32-143.html": "ks-ksa-74-32-143", "ksa-74-32-259.html": "ks-ksa-74-32-259", "ksa-74-32-263.html": "ks-ksa-74-32-263",
        "kar-88-24.html": "ks-kar-88-24", "kar-88-25-1.html": "ks-kar-88-25-1", "kar-88-25-4.html": "ks-kar-88-25-4",
        "kbor-pathway.html": "ks-kbor-pathway-to-career-hse", "kbor-ged-information.html": "ks-kbor-ged-information",
        "kbor-ged-options.html": "ks-kbor-hse-options", "kbor-ged-records.html": "ks-kbor-obtaining-ged-records",
        "portal-title-ii-corrections.html": "ks-title-ii-plan-c", "portal-title-ii-indicators.html": "ks-title-ii-plan-indicators"}


def test_each_page_and_portal_fixture_is_the_committed_snapshot():
    for fixture, sid in SAME.items():
        assert (FIX / fixture).read_bytes() == (SNAP / f"{sid}.html").read_bytes(), fixture


def test_the_form_node_fixtures_are_nodes_inside_the_forms_snapshot():
    forms = (SNAP / "ks-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms, name

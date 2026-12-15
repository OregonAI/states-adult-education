"""The fixtures in tests/fixtures/idaho are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot holds): a
test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "idaho"
SNAP = ROOT / "_meta" / "snapshots"
SAME = {"idc-33-123.html": "id-idc-33-123", "idc-33-2202.html": "id-idc-33-2202", "cte-ged.html": "id-cte-ged",
        "portal-title-ii-corrections.html": "id-title-ii-plan-c", "portal-title-ii-indicators.html": "id-title-ii-plan-indicators"}


def test_each_page_and_portal_fixture_is_the_committed_snapshot():
    for fixture, sid in SAME.items():
        assert (FIX / fixture).read_bytes() == (SNAP / f"{sid}.html").read_bytes(), fixture


def test_the_form_node_fixtures_are_nodes_inside_the_forms_snapshot():
    forms = (SNAP / "id-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms, name

"""The fixtures in tests/fixtures/new-mexico are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot
holds): a test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "new-mexico"
SNAP = ROOT / "_meta" / "snapshots"


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item-a.html").read_bytes() == (SNAP / "nm-title-ii-plan-a.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "nm-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "nm-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "gepa-question-1"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_division_page_fixtures_are_the_committed_snapshots():
    assert (FIX / "hed-high-school-equivalency.html").read_bytes() == (SNAP / "nm-hed-high-school-equivalency.html").read_bytes()
    assert (FIX / "hed-iet-career-pathways.html").read_bytes() == (SNAP / "nm-hed-iet-career-pathways.html").read_bytes()

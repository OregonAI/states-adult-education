"""The fixtures in tests/fixtures/kentucky are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot
holds): a test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "kentucky"
SNAP = ROOT / "_meta" / "snapshots"


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "ky-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "ky-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "ky-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "section-427-answer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_regulation_fixtures_are_the_committed_snapshots():
    for number in ("020", "050"):
        assert (FIX / f"kar-13-3-{number}.html").read_bytes() == (SNAP / f"ky-kar-13-3-{number}.html").read_bytes()

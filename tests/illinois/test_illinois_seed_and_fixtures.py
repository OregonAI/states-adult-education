"""The fixtures in tests/fixtures/illinois are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot
holds): a test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "illinois"
SNAP = ROOT / "_meta" / "snapshots"


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-item-a.html").read_bytes() == (SNAP / "il-title-ii-plan-a.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "il-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "il-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "gepa-question-1"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_page_fixtures_are_the_committed_snapshots():
    for fixture, sid in {"iccb-hse.html": "il-iccb-state-high-school-diploma", "iccb-constitution.html": "il-iccb-hse-constitution-requirement",
                         "iccb-diploma-program.html": "il-iccb-hsdalp-page"}.items():
        assert (FIX / fixture).read_bytes() == (SNAP / f"{sid}.html").read_bytes(), fixture

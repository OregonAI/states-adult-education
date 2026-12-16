"""The fixtures in tests/fixtures/minnesota are unchanged bytes of the committed snapshots (or of the nodes the forms snapshot holds): a
test that read a doctored fixture would prove nothing about the source. The statute tests read the committed snapshots directly."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "minnesota"
SNAP = ROOT / "_meta" / "snapshots"


def test_the_portal_fixtures_are_the_committed_snapshots_or_nodes_inside_the_forms_snapshot():
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "mn-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "mn-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "mn-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_every_statute_section_snapshot_is_the_same_chapter_page():
    pages = {p.read_bytes() for p in SNAP.glob("mn-stat-124d-*.html")}
    assert len(pages) == 1

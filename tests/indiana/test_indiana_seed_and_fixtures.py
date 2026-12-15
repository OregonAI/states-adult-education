"""The fixtures in tests/fixtures/indiana are unchanged bytes of the committed snapshots (or of the Fetcher's answer the snapshot
holds): a test that read a doctored fixture would prove nothing about the source."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "indiana"
SNAP = ROOT / "_meta" / "snapshots"


def test_the_code_excerpt_is_the_title_22_files_head_and_a_contiguous_run_of_its_body():
    snap = (SNAP / "in-ic-22-4-1-18.html").read_bytes()
    fixture = (FIX / "ic-title-22-chapters-18-to-20-excerpt.html").read_bytes()
    body_open = fixture.index(b"<body>") + len(b"<body>")
    assert fixture[:body_open] == snap[:snap.index(b"<body>") + len(b"<body>")]
    rest = fixture[body_open:-len(b"</body></html>")]
    assert rest.startswith(b'<div class="chapter" id="22-4.1-18"')
    assert rest in snap, "the excerpt body is not one contiguous run of the committed snapshot"


def test_the_page_pdf_and_portal_fixtures_are_the_committed_snapshots():
    assert (FIX / "dwd-indiana-hse-page.html").read_bytes() == (SNAP / "in-hse-page.html").read_bytes()
    assert (FIX / "dwd-policy-2019-01-change-8.pdf").read_bytes() == (SNAP / "in-dwd-policy-2019-01-change-8.pdf").read_bytes()
    assert (FIX / "dwd-policy-2013-07-change-1.pdf").read_bytes() == (SNAP / "in-dwd-policy-2013-07-change-1.pdf").read_bytes()
    assert (FIX / "portal-title-ii-corrections.html").read_bytes() == (SNAP / "in-title-ii-plan-c.html").read_bytes()
    assert (FIX / "portal-title-ii-indicators.html").read_bytes() == (SNAP / "in-title-ii-plan-indicators.html").read_bytes()
    forms = (SNAP / "in-title-ii-plan-forms.html").read_bytes()
    assert (FIX / "portal-title-ii-certifications.html").read_bytes() in forms
    assert (FIX / "portal-title-ii-representative.html").read_bytes() in forms
    assert (FIX / "portal-title-ii-compliance-pointer.html").read_bytes() in forms

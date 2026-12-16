"""California's seed list: the fixtures are unchanged bytes of the committed snapshots, the plan's 17 Title II nodes are all named and held as eleven documents, and every page the
Department's host answered with a bot challenge is a stub, never a document."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
FIX = ROOT / "tests" / "fixtures" / "california"
SNAP = ROOT / "_meta" / "snapshots"
SEED = ROOT / "_meta" / "sources" / "california.yml"
PORTAL = "https://wioaplans.dol.gov/"


def seed():
    return yaml.safe_load(SEED.read_text(encoding="utf-8"))


def test_the_fixtures_are_the_committed_snapshots():
    pairs = {"portal-title-ii-corrections.html": "ca-title-ii-plan-c.html", "portal-title-ii-indicators.html": "ca-title-ii-plan-indicators.html"}
    for fixture, snap in pairs.items():
        assert (FIX / fixture).read_bytes() == (SNAP / snap).read_bytes()
    forms = (SNAP / "ca-title-ii-plan-forms.html").read_bytes()
    for name in ("certifications", "representative", "compliance-pointer"):
        assert (FIX / f"portal-title-ii-{name}.html").read_bytes() in forms


def test_the_seventeen_title_ii_nodes_are_all_named_and_held_as_eleven_documents():
    entries = [e for e in seed()["sources"] if e["doc_type"] == "title_ii_plan" and not e.get("watch_only")]
    addresses = [a for e in entries for a in [e["url"], *e.get("bundle_urls", [])]]
    assert all(a.startswith(PORTAL + "node/") for a in addresses)
    assert len(addresses) == len(set(addresses)) == 17 and len(entries) == 11
    for e in entries:
        assert e["identity_text"] == "California PYs 2024-2027"


def test_every_challenged_or_unrequested_page_is_a_stub_and_only_the_served_pages_are_held():
    held = {e["url"].split("/")[2] for e in seed()["sources"] if not e.get("stub") and not e.get("watch_only")}
    assert held == {"wioaplans.dol.gov", "cwdb.ca.gov"}
    cde_held = [e["url"] for e in seed()["sources"] if not e.get("stub") and "cde.ca.gov" in e["url"]]
    assert cde_held == []
    stubs = [e for e in seed()["sources"] if e.get("stub") and "cde.ca.gov" in e["url"]]
    assert len(stubs) == 14
    assert sum("requested once and the body was the challenge" in e["stub_reason"] for e in stubs) == 6
    assert not [e for e in stubs if "six pages later" in e["stub_reason"]]
    landing = [e for e in stubs if e["url"] == "https://www.cde.ca.gov/Sp/ae/"]
    assert len(landing) == 1 and "IP address" in landing[0]["stub_reason"] and not [p for p in (ROOT / "policies" / "california").glob("ca-cde-*")]
    assert not [p for p in SNAP.glob("ca-cde-ae-*")]


def test_the_host_notices_and_the_refusal_are_recorded_in_left_out():
    flat = " ".join(" ".join(item["text"] for item in seed()["left_out"]).split())
    for needle in ("Radware", "Statutes (class b)", "Class (e)", "G6", "Reader defects", "leginfo"):
        assert needle in flat


def test_no_committed_file_carries_the_fetching_machines_address_in_a_bot_management_token():
    """The Department's page embeds the requester's public address, base64-encoded, in a Radware `__uzdbm_2` token: the page is a stub, and no snapshot or fixture may hold the token."""
    held = [p for d in (SNAP, FIX) for p in d.rglob("*") if p.is_file() and (p.name.startswith("ca-") or d == FIX)]
    assert held and not [p.name for p in held if b"__uzdbm" in p.read_bytes()]

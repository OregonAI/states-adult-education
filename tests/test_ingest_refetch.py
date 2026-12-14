"""Seam: src.ingest.ingest on a re-fetch (the network is faked with httpx.MockTransport): `retrieved` advances and the
mirrored text is replaced exactly when the fetched bytes differ from what the manifest recorded, and not otherwise.
The last tests pin that the manifest `sha256` is the hash record_snapshot compares (corpus-toolkit v1.40.0, #241)."""
import sys
import textwrap
import time
from pathlib import Path

import pytest
from corpus_toolkit import config as config_mod
from corpus_toolkit.repo import content_hash, hash_snapshot, parse_frontmatter
from corpus_toolkit.sources.snapshots import record_snapshot

from seedutil import make_corpus, make_fetcher
from src import ingest as ing
from src import states

ROOT = Path(__file__).resolve().parent.parent


def today():
    """The date now, read where a test uses it: a value fixed at import fails a gate run that crosses midnight."""
    return time.strftime("%Y-%m-%d")


OLD_DAY = "2026-01-01"

REFETCHLAND = textwrap.dedent('''
    import re

    def to_text(raw, fmt, doc_type, slice_, host):
        if fmt != "html":
            return None
        s = re.sub(r'<p data-k="2">.*?</p>', "", raw.decode())     # this state's reader drops marked paragraphs
        return re.sub(r"<[^>]+>", "\\n", s).replace("\\n\\n", "\\n").strip() + "\\n"

    def notes(src, fmt, text):
        return "Refetchland html is read as is."
''')
SRC = {"id": "rf-handbook", "url": "https://example.gov/handbook.html", "format": "html",
       "citation": "Program Approval Handbook", "title": "Refetchland Program Approval Handbook",
       "doc_type": "procedure", "jurisdiction": "refetchland", "issuing_body": "Refetchland Board",
       "tags": ["providers"], "why_relevant": "How programs are approved."}
V1 = "Refetchland Program Approval Handbook\nEffective Date: March 3, 2025\nA program is approved by the board.\n"
V2 = "Refetchland Program Approval Handbook\nEffective Date: May 9, 2026\nA program is approved by the council.\n"


@pytest.fixture(autouse=True)
def refetchland(tmp_path_factory, monkeypatch):
    d = tmp_path_factory.mktemp("states")
    (d / "refetchland.py").write_text(REFETCHLAND)
    monkeypatch.setattr(states, "__path__", [*states.__path__, str(d)])
    monkeypatch.setattr(states, "_modules", None)
    yield
    monkeypatch.setattr(states, "_modules", None)
    sys.modules.pop("src.states.refetchland", None)


def entry(cfg, sid):
    """The seed entry as `run` hands it to `ingest`: from the manifest, with the recorded `sha256`."""
    return next(s for _, g in config_mod.load_source_manifest_group_files(cfg) for s in g["sources"] if s["id"] == sid)


def ingest_once(cfg, body, refetch, src=None):
    with make_fetcher(cfg, {SRC["url"]: (200, body.encode())}) as f:
        return ing.ingest(src or entry(cfg, SRC["id"]), f, refetch, cfg)


def backdate(doc):
    doc.write_text(doc.read_text().replace(f"retrieved: '{today()}'", f"retrieved: '{OLD_DAY}'"))
    assert parse_frontmatter(doc)[0]["retrieved"] == OLD_DAY


def first_ingest(tmp_path):
    cfg = make_corpus(tmp_path, [dict(SRC, sha256="")])
    doc = ingest_once(cfg, V1, False)
    backdate(doc)
    return cfg, doc


def test_a_first_fetch_writes_the_document_dated_today_with_its_text(tmp_path):
    cfg = make_corpus(tmp_path, [dict(SRC, sha256="")])
    doc = ingest_once(cfg, V1, False)
    fm, body = parse_frontmatter(doc)
    assert fm["retrieved"] == today()
    assert "approved by the board" in body
    assert (cfg.snapshot_dir / "rf-handbook.txt").read_text() == V1


def test_a_refetch_that_brings_changed_bytes_advances_retrieved_and_replaces_the_text(tmp_path):
    cfg, doc = first_ingest(tmp_path)
    ingest_once(cfg, V2, True)
    fm, body = parse_frontmatter(doc)
    assert fm["retrieved"] == today()
    assert "approved by the council" in body and "approved by the board" not in body
    assert (cfg.snapshot_dir / "rf-handbook.txt").read_text() == V2
    assert ing.check([entry(cfg, "rf-handbook")], cfg) == []


def test_a_refetch_that_brings_identical_bytes_moves_nothing(tmp_path):
    cfg, doc = first_ingest(tmp_path)
    before = {p.name: p.read_bytes() for p in [doc, *cfg.snapshot_dir.iterdir()]}
    ingest_once(cfg, V1, True)
    assert parse_frontmatter(doc)[0]["retrieved"] == OLD_DAY
    assert {p.name: p.read_bytes() for p in [doc, *cfg.snapshot_dir.iterdir()]} == before


def test_a_hook_that_returns_a_plain_tuple_is_judged_from_the_manifest_baseline(tmp_path, monkeypatch):
    """A state's own `snapshot` hook returns (raw, fresh), which has no previous_content_hash: the manifest `sha256` is used."""
    cfg, doc = first_ingest(tmp_path)
    hook = {"value": None}

    def snapshot(src, fetcher, dest, refetch):      # as the real hooks do: write the raw file, return a plain tuple
        dest.write_bytes(hook["value"].encode())
        return hook["value"].encode(), True
    real = states.hook
    monkeypatch.setattr(states, "hook", lambda j, name: snapshot if name == "snapshot" else real(j, name))
    for body, want_date, want in ((V1, OLD_DAY, "board"), (V2, today(), "council")):
        hook["value"] = body
        with make_fetcher(cfg, {}) as f:
            ing.ingest(entry(cfg, "rf-handbook"), f, True, cfg)
        fm, text = parse_frontmatter(doc)
        assert (fm["retrieved"], want in text) == (want_date, True)


# ---- the manifest `sha256` is the content_hash record_snapshot compares, for every format this corpus holds ----

FIXTURES = ROOT / "tests" / "fixtures" / "shared"


def xlsx_bytes() -> bytes:
    import io

    import openpyxl
    wb = openpyxl.Workbook()
    wb.active.title = "Sheet1"
    wb.active.append(["Adult education", "Funding"])
    wb.active.append(["Title II", "Section 222"])
    out = io.BytesIO()
    wb.save(out)
    return out.getvalue()


# One entry per format this corpus reads. Corpus 1 took them from its own seed list and snapshots; this corpus has none yet,
# so each is made from a fixture (a real PDF and Word file) or a small page and workbook, and `ing.ingest` writes the
# baseline hash into the temporary corpus's manifest, which is the `sha256` these tests compare.
FORMATS = {
    "html": (HANDBOOK_HTML := V1.encode(), "procedure", "refetchland"),
    "pdf": ((FIXTURES / "eis-memo-cloud.pdf").read_bytes(), "policy", "oregon"),
    "docx": ((FIXTURES / "wa-metadata-standard-187-10.docx").read_bytes(), "procedure", "washington"),
    "xlsx": (xlsx_bytes(), "procedure", "oregon"),
}


@pytest.mark.parametrize("fmt", ["html", "pdf", "docx", "xlsx"])
def test_the_manifest_sha256_is_the_hash_record_snapshot_compares_for_the_same_bytes(fmt, tmp_path):
    raw, doc_type, state = FORMATS[fmt]
    title = {"html": SRC["title"], "pdf": "Mandatory Cloud Services", "docx": "Metadata Standard", "xlsx": "Adult education"}[fmt]
    src = dict(SRC, id=f"x-{fmt}", url=f"https://example.gov/file.{fmt}", format=fmt, doc_type=doc_type, jurisdiction=state,
               title=title, identity_text=title if fmt != "docx" else None)
    src = {k: v for k, v in src.items() if v is not None}
    cfg = make_corpus(tmp_path, [src])
    if fmt == "docx":
        src["identity_text"] = ing.derive(dict(src, title=""), raw)[1].splitlines()[0]
        cfg = make_corpus(tmp_path, [src])
    with make_fetcher(cfg, {src["url"]: (200, raw)}) as f:
        ing.ingest(src, f, False, cfg)
    recorded = entry(cfg, src["id"])["sha256"]
    assert content_hash(raw, fmt, cfg.volatile_patterns or ()) == recorded
    fmt_, text = ing.derive(src, raw)
    snap = record_snapshot(cfg, src["id"], raw, fmt_, text, baseline=False, previous_content_hash=recorded)
    assert (snap.fresh, snap.content_hash) == (False, recorded)

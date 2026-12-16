"""South Carolina: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). Nothing else
is held: the Department of Education's site (ed.sc.gov, adulted.ed.sc.gov) prints a user agreement that forbids copying its materials, and the Legislative
Services Agency's site (www.scstatehouse.gov) prints that its information is intended for personal, not commercial, uses; the seed list stubs their instruments
with the printed words (the notices rule of corpus 2, 2026-12-16). So this module has no reader of its own. Hooks are described in src/states/__init__.py.
The notes are docs/research/south-carolina-adult-education-and-sources.md."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2

MARKER = "sc-node"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None

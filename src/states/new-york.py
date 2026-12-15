"""New York: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). Written for this corpus; the module holds no other reader because every other address this corpus asked
New York's hosts for was refused (docs/research/new-york-adult-education-and-sources.md). Hooks are described in
src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "ny-node"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading (a merged document, one name line per node)."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def effective_date(text, doc_type):
    """A plan item prints no effective date; the portal's cycle is its `source_version`."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None

# Adapted from OregonAI/states-career-technical-education src/states/kentucky.py at a4bc969 (the Kentucky Revised Statutes identity check); what changed and why: docs/research/kentucky-adult-education-and-sources.md
"""Kentucky: the Kentucky Revised Statutes as the Legislative Research Commission publishes them (one PDF per section, read by the
shared PDF reader) and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "ky-node"

_KRS_CITE = re.compile(r"KRS (\d+[A-Z]?\.\d+[A-Z]?)")


def _check_statute(src, text, what_is):
    """A statute PDF is one section and opens on its number, then the caption (`156.802 Office of Career...`).
    The number is read whole (156.80 is not 156.802, 151.138 is not 151B.138). The shared check then needs the
    caption (the seed title) in the text."""
    number = _KRS_CITE.fullmatch(src["citation"]).group(1)
    first = text.split(None, 1)[0] if text.strip() else ""
    if first != number:
        raise ValueError(f"{src['id']}: {what_is} is not KRS {number}: it opens on {first[:30]!r}")
    return False


# ---- hooks (see src/states/__init__.py) ----------------------------------------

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
    if src["doc_type"] == "statute" and _KRS_CITE.fullmatch(src["citation"]):
        return _check_statute(src, text, what_is)
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def effective_date(text, doc_type):
    return None if doc_type == "title_ii_plan" else UNHANDLED


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None

"""New Mexico: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). New Mexico's newest plan in the portal is the combined plan for PYs 2024-2027 (no 2026 entry); the
eligible agency is the New Mexico Higher Education Department. No other source is held: docs/research/new-mexico-adult-education-and-sources.md
says why. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "nm-node"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading."""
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
    """A plan item prints no effective date."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    """A plan item is its cycle, as the portal prints it."""
    return t2.source_version(text) if doc_type == "title_ii_plan" else None

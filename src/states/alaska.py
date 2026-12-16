"""Alaska: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), and nothing else. The Department of Labor and
Workforce Development's own site (jobs.alaska.gov, labor.alaska.gov, dol.alaska.gov) prints a copyright statement that bars reposting of its electronic documents without the
department's approval (https://labor.alaska.gov/copyright.htm, linked as "Copyright Info" in the footer of the adult education page, the one page of the host that was read), so no reader is written for it: the instruments there are stubs
in the seed list that quote the statement. Written for this corpus: corpus 1's Alaska module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2

MARKER = "ak-node"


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


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`)."""
    return None


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def notes(src, fmt, text):
    return t2.NOTES if fmt == "html" and src["doc_type"] == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) if src["doc_type"] == "title_ii_plan" else ""

"""North Dakota: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), and the Legislature's PDFs of a chapter of the North
Dakota Century Code and of a chapter of the North Dakota Administrative Code, read whole by the shared PDF reader. The Department of Public Instruction's own host prints a noncommercial-use
notice, so none of its pages is held (see the seed list). Written for this corpus: corpus 1's North Dakota module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2

MARKER = "nd-node"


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
    """A plan item prints none (its cycle is `source_version`). The Century Code chapter prints none, and each section of the Administrative Code chapter prints its own `History: Effective ...;
    amended effective ...` line, so the chapter has no single date. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None


def extra_notes(src, fmt, text, eff, version):
    if fmt == "pdf" and src["doc_type"] == "rule":
        return (" The Legislature's PDF prints each section's History line (`Effective ...; amended effective ...`) under the section; no single effective date is recorded for the chapter."
                " The PDF's running page numbers stay between the paragraphs where the pages break.")
    if fmt == "pdf" and src["doc_type"] == "statute":
        return " The Legislature's PDF prints a running page number (`Page No. 1`) where its pages break; those lines stay in the text."
    return t2.bundle_note(src)

"""North Carolina: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and two kinds of document of the System Office
(nccommunitycolleges.edu, files on wordpress.nccommunitycolleges.edu): the State Board of Community Colleges Code, which the System publishes as ONE PDF of the whole Code (546 pages)
and of which this corpus mirrors the adult education subchapters, cut by section range; and the guides and manuals, which are PDF or Word files read whole by the shared readers.

The System's own pages (nccommunitycolleges.edu/college-faculty-staff/federal-programs/...) are not read: the site puts the body of each accordion only in a block of JSON embedded
in the bytes and renders it in the browser, so the rendered text of a page leaves the accordions out. A page is a stub (the reason is in the seed), not a partial mirror."""
from __future__ import annotations

import re

from src import title_ii_plan as t2
from src.states import UNHANDLED, pdf_to_text

MARKER = "nc-node"


def _cut(text: str, slice_: dict) -> str:
    start, stop = slice_["section_start"], slice_["section_end_before"]
    line = lambda s: re.compile(r"^[ \t]*" + re.escape(s) + r"[ \t]*$", re.M)   # a heading on a line of its own: not the table of contents, whose entries end in dot leaders
    a = line(start).search(text)
    if not a:
        raise ValueError(f"section range not found: no line of the Code reads {start!r}")
    b = line(stop).search(text, a.end())
    if not b:
        raise ValueError(f"section range not found: no line after {start!r} reads {stop!r}")
    return text[a.start():b.start()].rstrip() + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == "wioaplans.dol.gov" and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "pdf" and slice_ and doc_type == "rule":
        return _cut(pdf_to_text(raw, ()), slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); the Code prints the effective date of each rule under it, not one for a subchapter. A guide in PDF or Word prints its own
    in the shared label reader's form."""
    if doc_type in ("title_ii_plan", "rule"):
        return None
    return UNHANDLED


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "pdf" and src.get("slice"):
        s = src["slice"]
        return ("The System Office publishes the State Board of Community Colleges Code as one PDF of the whole Code. This document is the section range of it from the line "
                f"\"{s['section_start']}\" up to, and not including, the line \"{s['section_end_before']}\", cut from text extracted with pdftotext -layout (page headers, footers and column layout "
                "kept as extracted; form feeds and trailing spaces removed; ligature glyphs such as fi and fl written as their letters). The page counters the PDF prints (\"140 of 546\") stay "
                "between the paragraphs where the pages break. The PDF prints no edition and no effective date for the Code as a whole; each rule's effective date is in the history note "
                "printed under it, so source_version and effective_date are empty.")
    return None


DOCX_ALT_TEXT = frozenset({"nc-mphse-operating-guidelines"})

# Word files whose tables carry alt text that the toolkit's reader prints (the test beside the state's tests derives this set from the snapshot).
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space, in the table's place (corpus-toolkit #266).")


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else "")

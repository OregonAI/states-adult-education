"""Arkansas: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the Office of
Adult Education's documents (PDFs, Word files and a workbook, read by the shared readers) and its web pages (dws.arkansas.gov, a WordPress site built with
Elementor: the page's content widget, read here). Hooks are described in src/states/__init__.py. Written for this corpus; the notes are
docs/research/arkansas-adult-education-and-sources.md."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render

MARKER = "ar-node"
DWS = "dws.arkansas.gov"

# Word files whose tables carry alt text that the toolkit's reader prints (tests/arkansas/test_arkansas_docx_alt_text.py derives this set from the snapshots).
DOCX_ALT_TEXT: frozenset = frozenset()
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space, in the table's place.")

DWS_NOTES = (
    "Text taken from the page of the Arkansas Division of Workforce Services (dws.arkansas.gov): the page's content widget "
    "(`elementor-widget-theme-post-content`), one line per paragraph, heading and list item. The site's menus, header, footer, "
    "language links and sidebars are not read, nor the page's title, which the site prints in another widget (the document's title is the seed "
    "entry's). A link is read as its words only. The site hides e-mail addresses from robots: where the page's own bytes print "
    "`[email protected]` that is what is written here, as the page prints it.")

REPOST_NOTE = (" This file is the State of Arkansas's repost of a federal publication (it says it was prepared for the U.S. Department of "
               "Education, Office of Career, Technical, and Adult Education or its predecessor): the text is held from the State's address, {url}, and is not "
               "the federal original (owner decision 7).")


def dws_page_to_text(raw: bytes) -> str:
    """One content page of dws.arkansas.gov: its content widget, as the shared HTML reader renders it."""
    node = find(parse(raw), lambda n: n.tag == "div" and "elementor-widget-theme-post-content" in n.classes)
    if node is None:
        raise ValueError("the page has no `elementor-widget-theme-post-content`: not a content page of the Division of Workforce Services, "
                         "or its layout changed")
    return "\n".join(render(node)) + "\n"


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == DWS:
        return dws_page_to_text(raw)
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
    return (t2.bundle_note(src)
            + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else "")
            + (REPOST_NOTE.format(url=src["url"]) if "repost" in (src.get("tags") or ()) else ""))


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return DWS_NOTES
    return None

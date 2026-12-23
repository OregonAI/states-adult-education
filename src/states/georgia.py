"""Georgia: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of the Technical College
System of Georgia's site (www.tcsg.edu, a WordPress site whose page text is the `<main>` element), and the Office of Adult Education's PDFs and Word files (read whole
by the shared readers). The state's code and rules were not reachable (docs/research/georgia-adult-education-and-sources.md), so no statute or rule reader is written.
Written for this corpus: corpus 1's Georgia module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "ga-node"
TCSG_HOST = "www.tcsg.edu"


def tcsg_page_to_text(raw: bytes) -> str:
    """The page's `<main>` element: its own menu of sibling pages (where the page prints one), the page's heading and its blocks, one line per paragraph or list item.
    The site's header, search form, footer and the sidebar widgets are outside it."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "main")
    if main is None:
        raise ValueError("tcsg.edu page has no main content (<main>): the page layout changed or it is not a TCSG page")
    return "\n".join(hr.render(main, skip=lambda n: n.tag in ("script", "style", "noscript") or
                                (n.tag == "span" and bool({"sr-only", "visually-hidden"} & n.classes)))) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == TCSG_HOST and doc_type in ("policy", "procedure", "grant_competition"):
        return tcsg_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`), and neither does a page of the site; a Word file or PDF prints its own in the shared label reader's form."""
    if doc_type == "title_ii_plan":
        return None
    return UNHANDLED


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the main content of the Technical College System of Georgia's page (the page's own menu of sibling pages where it prints one, its heading and "
                "the blocks under it, one line per paragraph or list item, a table row on one line with its cells separated by a vertical bar). The site's header, "
                "search form, footer and sidebar are not read, and an image prints as its alternative text. Links are read as their text; the address a link goes to is not in the text. "
                "Text the page folds under an \"Expand\" heading is in the page's bytes and is read in order with the rest; the screen-reader-only label \"Expand\" the page sets inside each such heading is not read. "
                "A row of tab labels the page sets as separate inline elements (for example \"HOPE HSE Grant Information\", \"Eligibility Requirements\", \"Completing an Application\") is read as one line with "
                "the labels run together and no space between them, as the reader joins adjoining inline elements.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

"""New Hampshire: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), and the General Court's pages (gc.nh.gov): a page
of the Revised Statutes Annotated (one section a page) and the Administrative Rules' chapter Ed 700, a Word export; both are read from their `<body>`. Written for this corpus: corpus 1
holds no New Hampshire source (its one request to the Department of Education was refused). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "nh-node"
PAGE_HOSTS = ("gc.nh.gov", "www.gc.nh.gov")


def gc_page_to_text(raw: bytes) -> str:
    """The page's `<body>`, one line per paragraph, heading or list item, a table row on one line with its cells separated by a vertical bar. The head (the page title, the hidden
    metadata and, for a Word export, the document properties Word writes there) is not read."""
    body = hr.find(hr.parse(raw), lambda n: n.tag == "body")
    if body is None:
        raise ValueError("General Court page has no body: the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(body, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("statute", "rule"):
        return gc_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a section of the statutes and a rule chapter print the history of each provision (the laws and rule filings that made
    it, each with its own effective date), not one date for the text. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. Nothing else New Hampshire holds prints a version."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's body, one line per paragraph, heading or list item (a table row on one line with its cells separated by a vertical bar). The page's head (its "
                "title, the hidden metadata and, for the Administrative Rules, the document properties Word writes there) is not read. Source notes and rule filing histories are the page's "
                "own text and are kept; no single effective date is recorded, because each provision prints its own.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

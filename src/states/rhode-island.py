"""Rhode Island: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and the General Assembly's pages of the General Laws
(webserver.rilegislature.gov), one section a page, a LexisNexis export read from its `<body>`. Written for this corpus: corpus 1's Rhode Island module reads other sources. Hooks are
described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "ri-node"
LEG_HOSTS = ("webserver.rilegislature.gov",)


def section_page_to_text(raw: bytes) -> str:
    """The page's `<body>`: the title and chapter headings, the cite line, the section's text, one line per paragraph or list item, and the section's history. The head (the XML
    namespace declarations on the root element and the page's meta tag) is not read."""
    body = hr.find(hr.parse(raw), lambda n: n.tag == "body")
    if body is None:
        raise ValueError("General Laws page has no body: the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(body, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in LEG_HOSTS and doc_type == "statute":
        return section_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a section prints its history (the public laws that made it), not a date from which it applies. None for both."""
    return None


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. A section prints no edition."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's body (the title and chapter headings, the cite line, the text of the section, one line per paragraph or list item, and the section's history). "
                "The page's head is not read. The page prints no edition and no effective date; the history line names the public laws that enacted and amended the section.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

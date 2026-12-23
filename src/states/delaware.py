"""Delaware: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), a chapter of the Delaware Code Online
(delcode.delaware.gov: the page's title block and its code body) and the Department of Education's request for proposals on the State's bid documents host (a PDF, read whole by the
shared PDF reader). Written for this corpus: corpus 1's Delaware module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "de-node"
CODE_HOSTS = ("delcode.delaware.gov",)


def code_page_to_text(raw: bytes) -> str:
    """The chapter's title block (`<div id="TitleHead">`: title, chapter, headings) and its code body (`<div id="CodeBody">`: each section's head, its text and the session laws that
    enacted and amended it), one line per paragraph. The page's navigation, the list of section links above the title block, the search form and the footer are not read."""
    tree = hr.parse(raw)
    body = hr.find(tree, lambda n: n.attrs.get("id") == "CodeBody")
    if body is None:
        raise ValueError("Delaware Code page has no code body (<div id=\"CodeBody\">): the page layout changed or it is not a chapter page of the site")
    head = hr.find(tree, lambda n: n.attrs.get("id") == "TitleHead")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    lines = (hr.render(head, skip=skip) if head is not None else []) + hr.render(body, skip=skip)
    return "\n".join(lines) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in CODE_HOSTS and doc_type == "statute":
        return code_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a chapter of the Code prints the session laws that enacted and amended each section, not one date for the chapter;
    the request for proposals prints a schedule and a contract term, not a date from which it applies. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. Nothing else Delaware holds prints a version."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's title block and code body (the title, chapter and heading lines, then each section's head, its text and the session laws that enacted and amended it, "
                "one line per paragraph). The page's navigation, its list of section links, the search form and the footer are not read. The page prints no edition and no effective date.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

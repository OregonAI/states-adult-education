"""Wyoming: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and pages of the Wyoming Community College Commission's
site (communitycolleges.wy.edu, whose content is the page's `<div id="main-content">`). The policies, the handbook for local directors and the scoring policy are PDFs read whole by the
shared reader. The Secretary of State's rules system and the Legislature's statutes page are script shells and are stubs. Written for this corpus: corpus 1's Wyoming module reads other
sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "wy-node"
WCCC_HOST = "communitycolleges.wy.edu"


def wccc_page_to_text(raw: bytes) -> str:
    """The page's `<div id="main-content">`: its headings, paragraphs and lists, one line per paragraph or list item. The site's menus (the whole navigation tree is in the markup),
    the contact block and the footer lie outside that block."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "div" and n.attrs.get("id") == "main-content")
    if main is None:
        raise ValueError("WCCC page has no content (<div id=\"main-content\">): the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(main, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == WCCC_HOST and doc_type == "policy":
        return wccc_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`). The policies print the date they were issued (`Date: ...`), the handbook none; those are issue dates, not effective dates."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "policy":
        return ("Text taken from the page's own content block (headings, paragraphs and list items, one line each). The site's menus, contact block and footer are not read; "
                "link targets are not part of the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

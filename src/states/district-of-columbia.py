"""District of Columbia: the Title II (AEFLA) items of the District's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the
pages of the Office of the State Superintendent of Education on osse.dc.gov (read here) and its PDFs (the shared PDF reader). The D.C. Code (code.dccouncil.gov)
prints "Please do not scrape. Instead, bulk download the HTML or XML.", so no page of it was requested and the code section is a stub (the notices rule of
corpus 2). Hooks are described in src/states/__init__.py. The notes are docs/research/district-of-columbia-adult-education-and-sources.md."""
from __future__ import annotations

from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from src.html_reader import find, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "dc-node"
OSSE = "osse.dc.gov"
TAIL = ("Related Content:", "Related Services:", "Attachment(s):")
LICENCE = ("The District's Terms and Conditions of Use (https://dc.gov/page/terms-and-conditions-use) license the content of its sites under a Creative Commons "
           "Attribution 3.0 License, except third-party content and content otherwise noted.")


def osse_page_to_text(raw: bytes) -> str:
    """A page of osse.dc.gov: the page's title (the `h1` with the id `page-title`), then the lines of its `article`, one line per paragraph, list item and
    heading by the shared tree reader, up to the first line of the links the page ends with (`Related Content:`, `Related Services:` or `Attachment(s):`).
    The District's menus, the agency's navigation and its footer sit outside the article and are not read."""
    tree = parse(raw)
    title = find(tree, lambda n: n.tag == "h1" and n.attrs.get("id") == "page-title")
    if title is None or not title.text().strip():
        raise ValueError("the page has no title (an h1 with the id page-title): not a page of osse.dc.gov, or its layout changed")
    article = find(tree, lambda n: n.tag == "article")
    if article is None:
        raise ValueError("the page has no article: not a page of osse.dc.gov, or its layout changed")
    lines = render(article)
    end = next((i for i, l in enumerate(lines) if l.startswith(TAIL)), len(lines))
    body = lines[:end]
    if not body:
        raise ValueError("the page's article is empty")
    return "\n".join([" ".join(title.text().split()), *body]) + "\n"


def _is_osse_page(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == OSSE


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == OSSE and not slice_:
        return osse_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_osse_page(src):
        # a page is the cited one when its title (the first line) is the seed title; a page that only mentions the title is not
        if _squash(text.split("\n", 1)[0]) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its title is {text.split(chr(10), 1)[0][:80]!r}, not {src['title']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """A plan item prints no effective date; every other source is read by the shared label reader (`Effective Date`, `Effective:`)."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    note = t2.bundle_note(src)
    if fmt == "pdf" and urlsplit(src.get("url") or "").hostname == OSSE:
        note += " File served from osse.dc.gov. " + LICENCE
    return note


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page on osse.dc.gov: the page's title, then every paragraph, list item and heading of the page's article, one line each, "
                "up to the links the page ends with (the lines that begin `Related Content:`, `Related Services:` or `Attachment(s):`). The District's menus, "
                "the agency's navigation and its footer sit outside the article and are not read. The host obscures e-mail addresses in the page's bytes, so "
                "they read `[email protected]` here. " + LICENCE)
    return None

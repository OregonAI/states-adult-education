"""South Dakota: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), a page of the Department of Labor and Regulation
(dlr.sd.gov, whose content is the page's `<article id="secondarycontent">`) and the Department of Education's GED page (doe.sd.gov, whose content is its `<section id="content">`).
The competition documents and the Department of Education's guides are PDFs read whole by the shared reader. The Legislature's section pages are script shells and are stubs.
Written for this corpus: corpus 1's South Dakota module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "sd-node"
DLR_HOST = "dlr.sd.gov"
DOE_HOST = "doe.sd.gov"


def dlr_page_to_text(raw: bytes) -> str:
    """The page's `<article id="secondarycontent">`: its headings, paragraphs, lists and the contact block, one line per paragraph or list item. The site's menus, the
    "Find a Form" list and the footer lie outside that article."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "article" and n.attrs.get("id") == "secondarycontent")
    if main is None:
        raise ValueError("DLR page has no content (<article id=\"secondarycontent\">): the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(main, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


def doe_page_to_text(raw: bytes) -> str:
    """The GED page's `<section id="content">`: the heading, the paragraphs, the lists and the accordion blocks (their text is in the markup though the browser folds them),
    one line per paragraph or list item. The site's header (logo, A-Z index, search box) and footer lie outside that section."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "section" and n.attrs.get("id") == "content")
    if main is None:
        raise ValueError("DOE page has no content (<section id=\"content\">): the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(main, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == DLR_HOST and doc_type == "policy":
        return dlr_page_to_text(raw)
    if fmt == "html" and host == DOE_HOST and doc_type == "policy":
        return doe_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`). The pages and the PDFs print the month they were issued or revised at most, not an effective date. None for all."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "policy":
        return ("Text taken from the page's own content block (headings, paragraphs and list items, one line each; the accordion blocks of the Department of Education's page are "
                "in the page's markup though the browser folds them). The site's header, menus and footer are not read; link targets are not part of the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

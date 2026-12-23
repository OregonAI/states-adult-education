"""Hawaii: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and pages of the Department of Education's site
(hawaiipublicschools.org, a WordPress site whose page body is its `<main>` element). PDFs (the Board of Education's rules, the Department's standards and program overview) are
read whole by the shared reader. Written for this corpus: corpus 1's Hawaii module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "hi-node"
PAGE_HOSTS = ("hawaiipublicschools.org",)


def hawaii_page_to_text(raw: bytes) -> str:
    """The page's `<main>` element: its headings and the blocks of the body, one line per paragraph or list item. The site's header with its menus, the language switcher and the
    footer sit outside it and are not read."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "main")
    if main is None:
        raise ValueError("Hawaii page has no main element: the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    return "\n".join(hr.render(main, skip=skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return hawaii_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a page prints the day it was shown; a rule prints its dates in its history notes. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's main element (its headings and the blocks of the body, one line per paragraph or list item, a table row on one line with its cells "
                "separated by a vertical bar). The site's header, menus, language switcher and footer are not read, and an image prints as its alternative text. Links are read as "
                "their text; the address a link goes to is not in the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    if src["doc_type"] == "title_ii_plan":
        return t2.bundle_note(src)
    if "repost" in (src.get("tags") or ()):
        return (f" This file is a repost: the Department of Education posts a copy of a federal publication on its own site. source_url is the Department's address "
                f"({src['url']}), not the federal original, and the document is not presented as the federal original.")
    return ""

"""California: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and a page of the Department of Education's site
(www.cde.ca.gov, whose page body is the `dynamiccontents` column beside the section's sidebar). The Workforce Development Board's PDF is read whole by the shared reader. The
Department's host answered a bot challenge in place of every section page requested after its landing page (Radware, HTTP 200 with a CAPTCHA page): that body has no content column and is
refused here, so it can never be committed as the page. The landing page itself is a stub, because its bytes carry the requester's address in a Radware token. Written for this corpus: corpus 1's California module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "ca-node"
PAGE_HOSTS = ("www.cde.ca.gov",)


def cde_page_to_text(raw: bytes) -> str:
    """The page's `dynamiccontents` column: its headings and the blocks of the body, one line per paragraph or list item. The site's header and menus, the sidebar (the section's
    menu and the trending links) and the footer sit outside it and are not read."""
    column = hr.find(hr.parse(raw), lambda n: "dynamiccontents" in n.classes)
    if column is None:
        raise ValueError("California page has no content column (dynamiccontents): the page layout changed, the site answered a bot challenge, or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    return "\n".join(hr.render(column, skip=skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return cde_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a page prints the day it was shown. None for both."""
    return None


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's content column (its headings and the blocks of the body, one line per paragraph or list item, a table row on one line with its cells "
                "separated by a vertical bar). The site's header, menus, the sidebar beside the column and the footer are not read. Links are read as their text; the address a "
                "link goes to is not in the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) if src["doc_type"] == "title_ii_plan" else ""

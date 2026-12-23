"""Tennessee: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the
pages of the Department of Labor and Workforce Development's Adult Education section on www.tn.gov (read here) and its policy PDF (the shared PDF
reader). No statute or rule of the State Board of Education is printed by any official page fetched, so none is held
(docs/research/tennessee-adult-education-and-sources.md). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "tn-node"
TNGOV = "www.tn.gov"
SIDEBAR = "Explore Adult Education"


def tn_page_to_text(raw: bytes) -> str:
    """A page of the department's Adult Education section: its `article`, one line per paragraph, list item and heading by the shared tree
    reader, up to the line `Explore Adult Education`, which opens the sidebar of boxes some pages hold inside the article (the boxes repeat the
    section's menu). The department's menus and footer sit outside the article and are not read."""
    article = find(parse(raw), lambda n: n.tag == "article")
    if article is None:
        raise ValueError("the page has no article: not a page of the department's Adult Education section, or its layout changed")
    lines = render(article)
    if SIDEBAR in (l.strip() for l in lines):
        lines = lines[:[l.strip() for l in lines].index(SIDEBAR)]
    if not lines:
        raise ValueError("the page's article is empty")
    return "\n".join(lines) + "\n"


def _is_tn_page(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == TNGOV


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == TNGOV and not slice_:
        return tn_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_tn_page(src):
        # a page is the cited one when its heading (the first line) is the seed title; a page that only mentions the title is not
        if _squash(text.split("\n", 1)[0]) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its heading is {text.split(chr(10), 1)[0][:80]!r}, "
                             f"not {src['title']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """A plan item prints no effective date; a policy page prints `Effective Date: <date> | Date Issued: ...`, which the shared label reader takes."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's article on www.tn.gov (the Department of Labor and Workforce Development's Adult Education section): "
                "the heading and every paragraph, list item and sub-heading of the article, one line each. Where the article also holds the "
                "sidebar of boxes that repeats the section's menu (it opens at the line \"Explore Adult Education\"), the text stops before it. "
                "The department's menus, its footer and the print and search controls sit outside the article and are not read. The "
                "effective_date is the one the page labels `Effective Date:`.")
    return None

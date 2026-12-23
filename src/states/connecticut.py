# Written for this corpus; modelled on OregonAI/states-career-technical-education src/states/connecticut.py at a4bc969 (its statute-page and Perkins plan readers are not carried: the General Assembly's host refuses the connection, and no Perkins plan is held); what is new and why: docs/research/connecticut-adult-education-and-sources.md
"""Connecticut: the State Department of Education's adult education pages on portal.ct.gov, and the Title II (AEFLA) items of the state's WIOA
plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). PDFs, Word and Excel files are the shared readers
(`ingest_common`, `corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "ct-node"
_PORTAL = "portal.ct.gov"


def portal_page_to_text(raw: bytes) -> str:
    """A task page of the Department's portal: the page title (`div.page-title`), then the block of the tab shown (`div.tabs-content`, which
    opens on the tab's own heading) with one line per paragraph, heading, list item and table row. A tab other than Overview is named after
    its page: `<page title>: <tab>`. The site menus, the search forms, the tab menu, the breadcrumbs and the footer are not read."""
    tree = hr.parse(raw)
    head = hr.find(tree, lambda n: "page-title" in n.classes)
    block = hr.find(tree, lambda n: "tabs-content" in n.classes)
    title = " ".join(" ".join(hr.render(head)).split()) if head is not None else ""
    body = hr.render(block) if block is not None else []
    if not title or not body:
        raise ValueError("the page has no page title and tab block (div.page-title, div.tabs-content): not a Department page, "
                         "or its layout changed")
    tab = body[0].strip()
    first = title if tab == "Overview" else f"{title}: {tab}"
    return "\n".join([first, *body]) + "\n"


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == _PORTAL:
        return portal_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading; a Department page opens on the seed title."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if (src.get("format") or "html") == "html" and src["doc_type"] in ("procedure", "policy", "grant_competition"):
        first = text.splitlines()[0] if text.strip() else ""
        if _squash(first) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {first[:70]!r}, not {src['title']!r}")
        return True
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def effective_date(text, doc_type):
    return None if doc_type in ("title_ii_plan", "procedure", "policy", "grant_competition") else UNHANDLED


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] in ("procedure", "policy", "grant_competition"):
        return ("Text taken from the page title and the block of the tab the address shows (the site menus, the search forms, the tab menu, "
                "the breadcrumbs and the footer are not read): the page title, then one line per paragraph, heading, list item and "
                "table row. A tab other than Overview is named after its page, `<page title>: <tab>`; each tab is a page of its own, "
                "at its own address. A link is read as its words; the documents a tab links to are held or recorded under their own addresses.")
    return None

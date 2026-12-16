"""Pennsylvania: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of the Department of Education on pa.gov
(the Division of Adult Education's policy, regulations, grants and HSE pages, one Adobe Experience Manager theme), and PDFs (policy manual sections, guidelines, grant documents, an Act of the
General Assembly on palegis.us) read whole by the shared reader. The Pennsylvania Code host (pacodeandbulletin.gov) prints a notice against reproduction for profit, so no document is held from it."""
from __future__ import annotations

import datetime
import re

from src import html_reader as hr
from src import title_ii_plan as t2

MARKER = "pa-node"


def _is_content(node) -> bool:
    return node.tag == "section" and "agencypage-content" in node.classes


def _is_title(node) -> bool:
    return "cmp-hero__title" in node.classes


def pa_page_to_text(raw: bytes) -> str:
    """The page's heading (the hero title) and its content section: not the menus, the search script, the modal or the footer."""
    root = hr.parse(raw)
    body = hr.find(root, _is_content)
    if body is None:
        raise ValueError("no content section (section.agencypage-content) in the page: the page is not read as its whole HTML")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    lines = []
    if (title := hr.find(root, _is_title)) is not None:
        lines += hr.render(title, skip=skip)
    lines += hr.render(body, skip=skip)
    return "\n".join(l for l in lines if l.strip()).strip() + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == "wioaplans.dol.gov" and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == "www.pa.gov" and doc_type in ("policy", "procedure", "grant_competition"):
        return pa_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


_EFFECTIVE = re.compile(r"^Effective:\s+([A-Z][a-z]+ \d{1,2}, \d{4})\s*$", re.M)


def effective_date(text, doc_type):
    """A plan item and a page print none. A policy manual section prints its own line `Effective:  <Month D, YYYY>`, or `Effective:  Immediately` (no date: None). Only that line is read: the
    shared label reader would take, on a section that replaces an earlier one, the earlier section's "issued" date."""
    if doc_type == "title_ii_plan":
        return None
    if m := _EFFECTIVE.search(text):
        return datetime.datetime.strptime(m.group(1), "%B %d, %Y").date().isoformat()
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's heading (the title at the top of the page) and its content section, one line per paragraph or list item, a table row on one line with its cells separated "
                "by a vertical bar. The site's menu, search form and script, the notices at the head and the footer are not read, and an image prints as its alternative text. Links are read as "
                "their text; the address a link goes to is not in the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

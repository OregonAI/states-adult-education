"""Pennsylvania: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of the Department of Education on pa.gov
(the Division of Adult Education's policy, regulations, grants and HSE pages, one Adobe Experience Manager theme), and PDFs (policy manual sections, guidelines, grant documents, an Act of the
General Assembly on palegis.us) read whole by the shared reader, and a section page of the Pennsylvania Code (pacodeandbulletin.gov). That host prints "No part of the information on this site may be
reproduced for profit or sold for profit."; by the owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15) a rule is held and the document's curator notes print the notice."""
from __future__ import annotations

import datetime
import re
import urllib.parse

from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "pa-node"
PACODE_HOST = "www.pacodeandbulletin.gov"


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


def pacode_section_to_text(raw: bytes) -> str:
    """The text window of a section page (`div#pacode-text-window`) as the shared HTML reader writes it, one line per paragraph: the section heading, its subsections and its Cross
    References. The page's menus and breadcrumb are outside the window; the notices at its foot (a reproduction notice, a note that the page may differ slightly from the printed
    Code) and the Top and Bottom buttons are the site's own and are not the section. A page with no window is refused."""
    window = hr.find(hr.parse(raw), lambda n: n.attrs.get("id") == "pacode-text-window")
    if window is None:
        raise ValueError("the page has no text window (div#pacode-text-window): not a Pennsylvania Code section page, or its layout changed")
    skip = lambda n: n.tag in ("script", "style", "noscript", "title", "head") or (n.tag == "button") or "pacode-disclaimer" in n.classes
    lines = [l for l in hr.render(window, skip=skip) if l.strip()]
    return "\n".join(lines) + "\n"


_SECTION_HEAD = re.compile(r"^§ (\d+\.\d+[a-z]?)\. ")
_CITED_SECTION = re.compile(r"22 Pa\. Code section (\d+\.\d+[a-z]?)\b")


def _check_section(src, text, what_is):
    """A section page is the cited section when it prints exactly one section heading and it is the cited number."""
    heads = [m.group(1) for l in text.splitlines() if (m := _SECTION_HEAD.match(l))]
    want = _CITED_SECTION.match(src["citation"]).group(1)
    if heads != [want]:
        raise ValueError(f"{src['id']}: {what_is} is not the cited {src['citation']}: it prints section headings {heads}")


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == PACODE_HOST and doc_type == "rule":
        return pacode_section_to_text(raw)
    if fmt == "html" and host == "wioaplans.dol.gov" and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == "www.pa.gov" and doc_type in ("policy", "procedure", "grant_competition"):
        return pa_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "rule" and (src.get("format") or "html") == "html" and _CITED_SECTION.match(src["citation"]):
        _check_section(src, text, what_is)
        return False                              # the shared check then needs the identity text in the section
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
    if fmt == "html" and src["doc_type"] == "rule":
        return ("Text taken from the section page's text window (div#pacode-text-window) of the Pennsylvania Code and Bulletin, one line per paragraph: the section heading, its subsections "
                "and its Cross References. The menus and breadcrumb around the window and the notices at its foot (a reproduction notice, a note that the page may differ slightly from the "
                "official printed version, and the Top and Bottom buttons) are not read. A numeric character reference is read as the character it names.")
    if fmt == "html":
        return ("Text taken from the page's heading (the title at the top of the page) and its content section, one line per paragraph or list item, a table row on one line with its cells separated "
                "by a vertical bar. The site's menu, search form and script, the notices at the head and the footer are not read, and an image prints as its alternative text. Links are read as "
                "their text; the address a link goes to is not in the text.")
    return None


_REPRODUCTION_NOTICE = "No part of the information on this site may be reproduced for profit or sold for profit."


def extra_notes(src, fmt, text, eff, version):
    """Owner ruling 2026-12-15: a rule is held although its site prints a reuse notice, and the notice is printed on the document. A section page prints it in its own
    `div.disclaimer-hide`, quoted as printed (a test checks the claim against the held snapshot); the Code host's other pages are not held."""
    if src["doc_type"] == "rule" and fmt == "html" and urllib.parse.urlsplit(src.get("url") or "").hostname == PACODE_HOST:
        return f" The page prints this reproduction notice, left out of the text above: '{_REPRODUCTION_NOTICE}'"
    return t2.bundle_note(src)

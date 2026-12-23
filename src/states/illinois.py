"""Illinois: the Illinois Community College Board's site pages (iccb.org), two Parts cut from the Board's compilation of administrative
rules (a PDF), and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). Other PDFs and Word files are the shared readers (`ingest_common`, `corpus_toolkit.docx_to_text`). Hooks are
described in src/states/__init__.py. Not adapted from corpus 1's file (its readers are for the Perkins plan and ilga.gov, which this
repo cannot reach: docs/research/illinois-adult-education-and-sources.md)."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _MONTHS, _squash, pdf_to_text
from src.states import UNHANDLED

MARKER = "il-node"


# ---- the Board's pages (iccb.org) ---------------------------------------------------------

def iccb_html_to_text(raw: bytes) -> str:
    """The page's heading (`<h1>`) and its main content (`<div id="main-content">`), read by the shared reader (`html_reader`): one line
    per block (paragraph, <br>, list item, table row), a list item with its '- ' marker as the reader writes it, an image as [Image: its alt text],
    and each link as its text only (no target). The site's menus, social links, scripts and footer around the main content are not read."""
    tree = hr.parse(raw)
    body = hr.find(tree, lambda n: n.tag == "div" and n.attrs.get("id") == "main-content")
    h1 = hr.find(tree, lambda n: n.tag == "h1")
    lines = [l for l in hr.render(body)] if body is not None else []
    if not h1 or not lines:
        raise ValueError("Board page has no main content: the page layout changed or it is not a content page")
    return "\n".join([h1.text()] + lines) + "\n"


def _check_page(src, text, what_is):
    """A Board page is the cited one when the seed entry's `identity_text` is its heading."""
    want = _squash(src["identity_text"])
    if want != _squash(text.splitlines()[0]):
        raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {text.splitlines()[0][:60]!r}, not {src['identity_text']!r}")
    return True


# ---- the Board's compilation of administrative rules: one Part a document ---------------------------

def slice_text(text: str, sl: dict) -> str:
    """The lines of the compilation's text from the line that is exactly `section_start` (a Part's heading; the table of contents
    prints it followed by dots and a page number, so it does not match) to the line before the first later line that is exactly
    `section_end_before` (the first line of the next Part's heading block: the Title line printed above the Part's name), as extracted;
    the running head of the page the next Part opens on, the line above that block, is dropped as well."""
    lines = text.splitlines()
    first = [i for i, l in enumerate(lines) if _squash(l) == _squash(sl["section_start"])]
    if len(first) != 1:
        raise ValueError(f"{sl['section_start']!r} is printed {len(first)} times as a line of its own "
                         f"(the layout changed or the slice is wrong)")
    stop = next((i for i in range(first[0] + 1, len(lines)) if _squash(lines[i]) == _squash(sl["section_end_before"])), None)
    if stop is None:
        raise ValueError(f"{sl['section_end_before']!r} does not follow {sl['section_start']!r}: the slice would be a guess")
    cut = [l.rstrip() for l in lines[first[0]:stop]]
    while cut and (not cut[-1].strip() or _RUNNING_HEAD.match(cut[-1].strip())):
        cut.pop()
    return "\n".join(cut) + "\n"


_RULE_CITE = re.compile(r"23 Ill\. Adm\. Code (\d{4})")
_RUNNING_HEAD = re.compile(rf"^COMMUNITY COLLEGE ADMINISTRATIVE RULES\s+((?:{_MONTHS.upper()}) \d{{4}})\s*$")


def _check_rule(src, text, what_is, part):
    """The slice opens on `PART <n> <TITLE>` and the seed title is `23 Ill. Adm. Code <n>: <Title>`."""
    want_title = src["title"].partition(": ")[2]
    first = text.splitlines()[0]
    if (not want_title or src["title"].partition(": ")[0] != f"23 Ill. Adm. Code {part}"
            or _squash(first) != _squash(f"PART {part} {want_title}")):
        raise ValueError(f"{src['id']}: {what_is} is not 23 Ill. Adm. Code {part}: it opens {first[:60]!r}, not "
                         f"'PART {part} {want_title}'")
    return True


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type in ("procedure", "grant_competition") and not slice_:
        return iccb_html_to_text(raw)
    if fmt == "pdf" and slice_ and doc_type == "rule":
        return slice_text(pdf_to_text(raw), slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "rule" and (m := _RULE_CITE.fullmatch(src["citation"])):
        return _check_rule(src, text, what_is, m.group(1))
    if src["doc_type"] in ("procedure", "grant_competition") and (src.get("format") or "html") == "html" and src.get("identity_text"):
        return _check_page(src, text, what_is)
    return False


def effective_date(text, doc_type):
    if doc_type in ("rule", "title_ii_plan"):
        return None
    return UNHANDLED


def source_version(text, doc_type, fmt):
    """A plan item is its cycle; a Part cut from the compilation is the compilation's month, as the running head of every page prints
    it (`COMMUNITY COLLEGE ADMINISTRATIVE RULES   DECEMBER 2026`), when all of them agree."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if doc_type == "rule" and fmt == "pdf":
        found = {m.group(1) for l in text.splitlines() if (m := _RUNNING_HEAD.match(l.strip()))}
        if len(found) == 1:
            return "ICCB compilation of " + found.pop().title()
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "rule" and fmt == "pdf":
        return ("A Part of the Illinois Community College Board's compilation of administrative rules (`Community College Administrative "
                "Rules`, a PDF of the Illinois Administrative Code provisions that apply to community colleges): the lines from the "
                "Part's heading to the line before the heading block of the next Part (its Title, Subtitle and Chapter lines), as the PDF's "
                "text layer gives them, with each page's running head and page number left as printed; the running head of the page the "
                "next Part opens on is not here. The compilation says it is a convenience copy that may not reflect the most recent "
                "changes; the Title, Subtitle and Chapter lines above this Part's own heading are in the PDF, not here.")
    if src["doc_type"] in ("procedure", "grant_competition") and fmt == "html":
        return ("Text taken from the page's heading and its main content on the Illinois Community College Board's site: one line per "
                "paragraph, <br> or list item (a list item with its '- ' marker), and an image as [Image: its alt text] where the page prints one; links are read as their text only. "
                "The menus, social links, scripts and footer around the main content are not read.")
    return None


def extra_notes(src, fmt, text, eff, version):
    sl = src.get("slice")
    if sl:
        return (f" This document is part of the PDF's text: from the line that opens {sl['section_start']!r} to the line before "
                f"{sl['section_end_before']!r}; the rest of the PDF is not here.")
    return t2.bundle_note(src)

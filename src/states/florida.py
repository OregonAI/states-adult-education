# Adapted from OregonAI/states-career-technical-education src/states/florida.py at a4bc969 (the Legislature's section-page reader and the statute identity check); what changed and why: docs/research/florida-adult-education-and-sources.md
"""Florida: the Legislature's Online Sunshine section pages of the Florida Statutes (read by corpus 1's reader, unchanged), the Title II
(AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). Florida's administrative rules
(flrules.org) are published only as legacy Word (.doc) files and the Department of Education's site (fldoe.org) answers every request with
HTTP 403, so those sources are stubs and need no reader here. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import Node
from src.states import UNHANDLED

MARKER = "fl-node"


# ---- the Legislature's section pages (corpus 1's reader) -------------------------------------------------------------------

def _sections(node) -> list:
    """The page's `<div class="Section">` nodes, outermost only, in page order (a chapter page holds many)."""
    out = []
    for c in node.children:
        if isinstance(c, Node):
            if c.tag == "div" and c.attrs.get("class") == "Section":
                out.append(c)
            else:
                out.extend(_sections(c))
    return out 

_SECTION_NUMBER = re.compile(r"\d+\.\d+") 

def _begins(line: str, marker: str) -> bool:
    """A line opens on `marker`. A marker that is a bare section number (`1011.803`) must end where the number ends, so
    a neighbouring section whose number only begins with it (`1011.8035`) is not that section."""
    if _SECTION_NUMBER.fullmatch(marker):
        return line == marker or (line.startswith(marker) and line[len(marker)].isspace())
    return line.startswith(marker) 

def fs_html_to_text(raw: bytes, slice_: dict | None = None) -> str:
    """The section as lines, read by the shared HTML reader (`html_reader`): a line for the heading, one for each numbered
    paragraph's own text (a nested paragraph starts a new line) and one for the history note. A slice is the lines from the first line that begins with `section_start` to the line
    before the first later line that begins with `section_end_before` (a subsection range of a long section)."""
    lines = [line for section in _sections(hr.parse(raw)) for line in hr.render(section)]
    if not lines:
        raise ValueError("Florida statute page has no section: the page layout changed or it is not a section page")
    if slice_:
        start = next((i for i, l in enumerate(lines) if _begins(l, slice_["section_start"])), None)
        if start is None:
            raise ValueError(f"section_start {slice_['section_start']!r} is not printed in the page")
        stop = next((i for i in range(start + 1, len(lines)) if _begins(lines[i], slice_["section_end_before"])), None)
        if stop is None:
            raise ValueError(f"section_end_before {slice_['section_end_before']!r} is not printed after the section start")
        lines = lines[start:stop]
    return "\n".join(lines) + "\n" 

_FS_CITE = re.compile(r"s\. (\d+\.\d+)((?:\(\w+\))*)(?:-\((\w+)\))?, Florida Statutes \(\d{4}\)") 

def _check_statute(src, text, what_is):
    """The first line prints the section's number (`1012.43 Career teachers.`): the cited number exactly, not one it
    begins with. A subsection cut opens on the innermost label of the citation (`(1)(c)` opens on `(c)`)."""
    m = _FS_CITE.fullmatch(src["citation"])
    if not m:
        raise ValueError(f"{src['id']}: citation {src['citation']!r} is not a section of the Florida Statutes")
    number, path = m.group(1), re.findall(r"\(\w+\)", m.group(2))
    first = text.splitlines()[0] if text.strip() else ""
    chapter = number.split(".")[0]
    whole_cut = bool(src.get("slice")) and src["slice"]["section_start"] == number     # the whole section, cut from its chapter's page
    if src.get("url") and not re.search(rf"/Sections/0*{re.escape(number)}\.html$", src["url"]) and not (
            whole_cut and re.search(rf"/0*{re.escape(chapter)}/0*{re.escape(chapter)}\.html$", src["url"])):     # chapter 446 is filed as 0446
        raise ValueError(f"{src['id']}: the url is not s. {number}: {src['url']}")
    if whole_cut:
        if not re.match(rf"{re.escape(number)}\s", first):
            raise ValueError(f"{src['id']}: {what_is} does not open on s. {number}: it opens {first[:60]!r}")
        return False
    if src.get("slice"):
        # a cut is a part of a section whose number the whole page printed: the hook checks the cut's own first line
        want = path[-1] if path else None
        if not want or not re.match(rf"{re.escape(want)}(\s|\d)", first):
            raise ValueError(f"{src['id']}: {what_is} does not open on {want or 'a subsection'} of s. {number}: it opens "
                             f"{first[:60]!r}")
        return False
    if not re.match(rf"{re.escape(number)}\s", first):
        raise ValueError(f"{src['id']}: {what_is} is not s. {number}: it opens {first[:60]!r}")
    return False 

def _is_whole_cut(src) -> bool:
    """The document is a whole section cut from its chapter's page (the slice opens on the section's own number)."""
    sl = src.get("slice")
    return bool(sl) and _SECTION_NUMBER.fullmatch(sl["section_start"]) is not None


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "statute":
        return fs_html_to_text(raw, slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading; a statute is the cited section."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute":
        return _check_statute(src, text, what_is)
    return False


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute":
        page = "" if _is_whole_cut(src) else "the section's page on "      # a whole-section cut says which page in its own sentence
        held = ("the heading (number and catchline, with the dash the page prints), one line per numbered or lettered "
                "paragraph or unnumbered continuation paragraph, each nested level on its own line, and the history note."
                if (not src.get("slice") or _is_whole_cut(src)) else
                "one line per numbered or lettered paragraph or unnumbered continuation paragraph, each nested level on "
                "its own line (this cut starts and ends inside the section's body).")
        return (f"Text taken from {page}the Legislature's Online Sunshine site (the 'The 2026 Florida Statutes' "
                f"edition the page names above the text): {held} Links are read as their text. The site's menus, year selector, "
                "footer and navigation are not read.")
    return None


def extra_notes(src, fmt, text, eff, version):
    sl = src.get("slice")
    if src["doc_type"] == "statute" and _is_whole_cut(src):
        return (f" This document is the whole of s. {sl['section_start']}, cut from the chapter's page on the site: the lines from the first line that begins '{sl['section_start']}' to the line before the first line that begins "
                f"'{sl['section_end_before']}'. The chapter's other sections are not mirrored here.")
    if src["doc_type"] == "statute" and sl:
        return (f" This document is part of the section: the lines from the first line that begins '{sl['section_start']}' "
                f"to the line before the first line that begins '{sl['section_end_before']}'. The rest of the section is "
                "general education law and is not mirrored here (docs/spec.md, Out).")
    return t2.bundle_note(src)


def effective_date(text, doc_type):
    """A plan item prints no effective date (its cycle is `source_version`); a statute never gets one."""
    return None if doc_type in ("title_ii_plan", "statute") else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None

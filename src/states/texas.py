"""Texas: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the Texas
Workforce Commission's own PDFs of its rules (chapter 805 whole; section 800.68 cut from chapter 800) and of Labor Code chapters 315 and 317
(read by the shared PDF reader), Word and PDF guides (shared readers), and the Texas Education Agency's pages on high school equivalency
(tea.texas.gov, read here). The Legislature's statute site and the Secretary of State's rules application serve a script shell, so what they
would print is a stub (docs/research/texas-adult-education-and-sources.md). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, line, parse, render
from src.ingest_common import _squash, pdf_to_text
from src.perkins_pdf import cut_lines
from src.states import UNHANDLED

MARKER = "tx-node"
TEA = "tea.texas.gov"

_HISTORY = re.compile(r"The provisions of this §\S+ adopted.*", re.S)
_EFFECTIVE = re.compile(r"\beffective\s+([A-Z][a-z]+)\s+(\d{1,2}),\s+(\d{4})")
_MONTH = {m: i for i, m in enumerate("January February March April May June July August September October November December".split(), 1)}


def tea_page_to_text(raw: bytes) -> str:
    """A page of the Texas Education Agency's site: its heading (the page's one `h1`) and its content block (`div#content`), one line per
    paragraph, list item and question by the shared tree reader. The agency's navigation, the "Related Content" list beside the content and the
    footer sit outside that block and are not read."""
    root = parse(raw)
    content = find(root, lambda n: n.tag == "div" and n.attrs.get("id") == "content")
    heading = find(root, lambda n: n.tag == "h1")
    if content is None or heading is None:
        raise ValueError("the page has no heading and content block (h1 and div#content): not a page of the Texas Education Agency's "
                         "site, or its layout changed")
    return "\n".join([line(heading), *render(content)]) + "\n"


def rule_section_to_text(raw: bytes, slice_: dict) -> str:
    """One section of a chapter PDF: the whole lines from the one `section_start` prints to the one `section_end_before` prints after it
    (the section's heading in the body, not its row in the contents; the history note is the last paragraph)."""
    lines = pdf_to_text(raw).split("\n")
    a, b = cut_lines(lines, slice_)
    return "\n".join(lines[a:b]).strip("\n") + "\n"


def effective_date(text, doc_type):
    """A single rule section prints its history as `The provisions of this §800.68 adopted to be effective ... amended to be effective
    November 30, 2026, 51 TexReg 8356.`: the newest date after `effective` there is its effective date. A chapter holds many sections
    with many dates, so it has none; a statute never gets one."""
    if doc_type == "title_ii_plan":
        return None
    if doc_type != "rule":
        return UNHANDLED
    if not text.lstrip().startswith("§"):
        return None
    history = _HISTORY.search(" ".join(text.split()))
    dates = sorted((int(y), _MONTH[m], int(d)) for m, d, y in _EFFECTIVE.findall(history.group(0)) if m in _MONTH) if history else []
    return "%04d-%02d-%02d" % dates[-1] if dates else None


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == TEA and not slice_:
        return tea_page_to_text(raw)
    if fmt == "pdf" and slice_ and doc_type == "rule":
        return rule_section_to_text(raw, slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == TEA:
        # a page of the agency's site is the cited one when its heading (the first line) is the seed title; a page that only mentions
        # the title somewhere in its text (another page's link text) is not
        if _squash(text.split("\n", 1)[0]) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its heading is {text.split(chr(10), 1)[0][:80]!r}, "
                             f"not {src['title']!r}")
        return True
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the Texas Education Agency's page (tea.texas.gov): the page's heading, then its content block, one line per "
                "paragraph, list item and question. The agency's navigation, the \"Related Content\" list beside the content and the footer "
                "are not read; neither are the links' addresses (the page's links to the test vendor, the Help Desk and the rules application "
                "are not part of the text).")
    if fmt == "pdf" and src.get("slice"):
        heading = re.match(r"§(\d+\.\d+)\. (.+?)\.?\s*$", (src["slice"].get("section_start") or "").splitlines()[0].strip())
        which = f"section {heading.group(1)} ({heading.group(2)})" if heading else "the one section named by this entry"
        return ("Text extracted with pdftotext -layout from the Texas Workforce Commission's PDF of chapter 800 (General Administration) of its "
                f"rules, cut to the one section in scope, {which}: the whole lines from the section's "
                "heading in the body of the chapter to the line before the next section's. The page footers the PDF prints inside the "
                "section stay. The effective_date is the newest date the section's history note prints after `effective`.")
    return None

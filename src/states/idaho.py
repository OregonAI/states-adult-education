# Adapted from OregonAI/states-career-technical-education src/states/idaho.py at a4bc969 (the Legislature's Idaho Code section reader and the section identity check); what changed and why: docs/research/idaho-adult-education-and-sources.md
"""Idaho: the Legislature's Idaho Code section pages, the Division of Career Technical Education's adult education page (cte.idaho.gov),
and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`).
PDFs and Word files are the shared readers (`ingest_common`, `corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "id-node"


def _text_line(s: str) -> str:
    """A line of the parsed tree: its entities are already decoded, so they are not decoded a second time."""
    return " ".join(s.replace("\xa0", " ").split())


def _norm(s: str) -> str:
    """`_squash`, with a double hyphen (how the seed titles write a dash) read as one."""
    return _squash(s).replace("--", "-")


# ---- Idaho Code: the Legislature's section pages ---------------------------------------------

_PAGE_FURNITURE = re.compile(r"<(?:script|footer|form|nav|header|style)\b", re.I)


def idc_html_to_text(raw: bytes) -> str:
    """A section page of legislature.idaho.gov: the statute is the `pgbrk` region (Title and Chapter headings,
    the section, its History line), one <div> per source paragraph. The site's navigation, the legislator
    finder, scripts and footer around it are not text of the law."""
    page = hr.decode(raw)
    start = page.find('class="pgbrk"')
    end = page.find("</body>", start)
    if start < 0 or end < 0:
        raise ValueError("no statute region (class pgbrk) in the page: the layout changed or this is not a section page")
    region = page[page.index(">", start) + 1:end]
    if _PAGE_FURNITURE.search(region):
        raise ValueError("page furniture (a script, footer, form or navigation element) inside the statute region: the region "
                         "did not stop at the `</body>` the page embeds after the statute, or the layout changed")
    lines = [line for line in map(_text_line, hr.render(hr.parse_text(region))) if line]     # the shared tree reader (#116)
    return "\n".join(lines) + "\n"


_SECTION_CITE = re.compile(r"Idaho Code section (\d{1,2}-\d{3,4}[A-Z]?)")


def _check_section(src, text, what_is, number):
    """The page prints `<number>. <TITLE>.` at the head of the section's first paragraph, and the seed title is
    `<number>: <title>` (the page prints the title in capitals)."""
    want_title = src["title"].partition(": ")[2]
    heading = next((l for l in text.splitlines() if l.startswith(f"{number}. ")), None)
    if (not want_title or src["title"].partition(": ")[0] != number or heading is None
            or not _norm(heading).startswith(_norm(f"{number}. {want_title}."))):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its number and title "
                         f"({want_title!r}) are not printed together as a section heading")
    return True


# ---- the Division's pages (cte.idaho.gov) ---------------------------------------------------

def cte_html_to_text(raw: bytes) -> str:
    """The page's heading (`<h1>`) and its `<main>` content, read by the shared reader (`html_reader`): one line per block (paragraph,
    <br>, list item, table row), a list item with its '- ' marker as the reader writes it, an image as [Image: its alt text], and each link as
    its text only (no target). The site's menus, breadcrumbs, search bar, scripts and footer around `<main>` are not read."""
    tree = hr.parse(raw)
    main = hr.find(tree, lambda n: n.tag == "main")
    h1 = hr.find(tree, lambda n: n.tag == "h1")
    lines = [l for l in hr.render(main)] if main is not None else []
    if not h1 or not lines:
        raise ValueError("Division page has no main content: the page layout changed or it is not a content page")
    return "\n".join([h1.text()] + lines) + "\n"


def _check_page(src, text, what_is):
    """A Division page is the cited one when the seed entry's `identity_text` is its heading."""
    want = _squash(src["identity_text"])
    if want != _squash(text.splitlines()[0]):
        raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {text.splitlines()[0][:60]!r}, not {src['identity_text']!r}")
    return True


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "statute" and not slice_:
        return idc_html_to_text(raw)
    if fmt == "html" and doc_type == "procedure" and not slice_:
        return cte_html_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and (m := _SECTION_CITE.fullmatch(src["citation"])):
        return _check_section(src, text, what_is, m.group(1))
    if src["doc_type"] == "procedure" and (src.get("format") or "html") == "html" and src.get("identity_text"):
        return _check_page(src, text, what_is)
    return False


def effective_date(text, doc_type):
    if doc_type in ("statute", "title_ii_plan"):
        return None
    return UNHANDLED


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute":
        return ("The Legislature serves one Idaho Code section per page; this document is that section as the page "
                "prints it: the Title and Chapter headings, the section, and its History line. One line per "
                "source paragraph; markup, scripts, navigation and the page footer removed.")
    if src["doc_type"] == "procedure" and fmt == "html":
        return ("Text taken from the page's heading and its main content on the Division of Career Technical Education's site: one line "
                "per paragraph, <br> or list item (a list item with its '- ' marker), and an image as [Image: its alt text] where the page prints one; links are read as their text only. "
                "The menus, breadcrumbs, search bar, scripts and footer around the main content are not read. The page's "
                "questions and answers (an accordion) are in the page's own order.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

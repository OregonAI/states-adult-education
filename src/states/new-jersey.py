"""New Jersey: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), pages of the
Department of Education's Adult Education section on www.nj.gov (read here) and the State's PDF and Word documents (the shared readers).
Hooks are described in src/states/__init__.py (docs/research/new-jersey-adult-education-and-sources.md)."""
from __future__ import annotations

from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, find_all, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "nj-node"
NJGOV = "www.nj.gov"
ROW = {"justify-content-center", "my-5", "row"}


def njdoe_page_to_text(raw: bytes) -> str:
    """A page of the Adult Education section: inside `main`, the row that holds the page, and in it the first column (the text column, whose width class
    differs from page to page), then the "Advisory" card of a beside-column when a page holds one (a warning about online testing programs). The rest of the
    beside-column (the GED Testing Service box, an aside), the State's menus, the section's side menu, the
    breadcrumb and the footer are not read."""
    main = find(parse(raw), lambda n: n.tag == "main")
    row = find(main, lambda n: n.tag == "div" and ROW <= n.classes) if main is not None else None
    columns = [c for c in (row.children if row is not None else []) if not isinstance(c, str) and c.tag == "div" and any(k.startswith("col-") for k in c.classes)]
    if not columns:
        raise ValueError("the page has no text column: not a page of the Adult Education section, or its layout changed")
    lines = [l for l in render(columns[0]) if l.strip()]
    for column in columns[1:]:
        for card in find_all(column, lambda n: n.tag == "div" and "card" in n.classes):
            head = find(card, lambda n: n.tag == "h3" and "card-header" in n.classes)
            if head is not None and "".join(render(head)).strip() == "Advisory":
                first = find(card, lambda n: n.tag == "li")
                lines += [l for l in render(head) + (render(first) if first is not None else []) if l.strip()]
    if not lines:
        raise ValueError("the page's text column is empty")
    return "\n".join(lines) + "\n"


def _is_njdoe(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == NJGOV


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == NJGOV and not slice_:
        return njdoe_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_njdoe(src):
        first = text.split("\n", 1)[0]
        if _squash(first) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its heading is {first[:80]!r}, not {src['title']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """None for a plan item and a page (a page prints no effective date); other types (the Word and PDF documents) go to the shared reader."""
    return None if doc_type in ("title_ii_plan", "procedure") else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's text column on www.nj.gov (the Department of Education's Adult Education section): the heading and every "
                "paragraph, list item and table row of the column, one line each. The Advisory card a page holds beside the column is read after the column's text; the rest of the aside (the GED Testing Service box), the State's menus, "
                "the section's side menu, the breadcrumb and the footer are not read. The page prints no effective date.")
    return None

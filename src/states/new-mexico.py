"""New Mexico: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). New Mexico's newest plan in the portal is the combined plan for PYs 2024-2027 (no 2026 entry); the
eligible agency is the New Mexico Higher Education Department. The Department's Adult Education Division pages (hed.nm.gov) are read by the shared
HTML reader; its PDFs and Word files by the shared readers. docs/research/new-mexico-adult-education-and-sources.md says what else is held and what is not.
Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "nm-node"
HED_HOST = "hed.nm.gov"


def hed_html_to_text(raw: bytes) -> str:
    """A page of the Higher Education Department's site: its heading (`<h1>`), then the page's main content (`#main-content`), read by the
    shared reader (`html_reader`): one line per block (paragraph, <br>, list item, table row), a list item with its '- ' marker, an image
    as [Image: its alt text], and each link as its text only (no target). The Department's menus, the site map, scripts and footer around
    the main content are not read."""
    tree = hr.parse(raw)
    main = hr.find(tree, lambda n: n.attrs.get("id") == "main-content")
    h1 = hr.find(tree, lambda n: n.tag == "h1")
    lines = list(hr.render(main)) if main is not None else []
    if not h1 or not lines:
        raise ValueError("Department page has no main content: the page layout changed or it is not a content page")
    return "\n".join([h1.text()] + lines) + "\n"


def _check_page(src, text, what_is):
    """A Department page is the cited one when the seed entry's `identity_text` is its heading."""
    want = _squash(src["identity_text"])
    if want != _squash(text.splitlines()[0]):
        raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {text.splitlines()[0][:60]!r}, not {src['identity_text']!r}")
    return True


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == HED_HOST and doc_type == "procedure" and not slice_:
        return hed_html_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "procedure" and (src.get("format") or "html") == "html" and src.get("identity_text"):
        return _check_page(src, text, what_is)
    return False


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "procedure" and fmt == "html":
        return ("Text taken from the page's heading and its main content on the Higher Education Department's site: one line per paragraph, "
                "<br> or list item (a list item with its '- ' marker), and an image as [Image: its alt text] where the page prints one; links are "
                "read as their text only. The Department's menus, site map, scripts and footer around the main content are not read.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def effective_date(text, doc_type):
    """A plan item prints no effective date."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    """A plan item is its cycle, as the portal prints it."""
    return t2.source_version(text) if doc_type == "title_ii_plan" else None

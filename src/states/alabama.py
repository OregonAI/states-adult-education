"""Alabama: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the Alabama
Community College System's Adult Education Division documents (PDFs, read by the shared PDF reader) and two of its web pages (www.accs.edu, a WordPress
theme: the content of the post, read here). Hooks are described in src/states/__init__.py. Written for this corpus; the notes are
docs/research/alabama-adult-education-and-sources.md."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render

MARKER = "al-node"
ACCS = "www.accs.edu"

ACCS_NOTES = (
    "Text taken from the page of the Alabama Community College System (www.accs.edu): the content of the page's post (`div.post-content`), one line "
    "per paragraph, heading and list item (a numbered list keeps the numbers the browser shows). The site's menus, header, footer and sidebars are "
    "not read, nor the hidden title, author name and last-updated stamp the theme prints inside the page for search engines (`rich-snippet-hidden`). "
    "The site hides e-mail addresses from robots: where the page's own bytes print `[email protected]` that is what is written here, as the page prints it.")


def accs_page_to_text(raw: bytes) -> str:
    """One page of www.accs.edu: the content of the post, as the shared HTML reader renders it."""
    node = find(parse(raw), lambda n: n.tag == "div" and "post-content" in n.classes)
    if node is None:
        raise ValueError("the page has no `div.post-content`: not a content page of the Alabama Community College System, or its layout changed")
    return "\n".join(render(node)) + "\n"


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == ACCS:
        return accs_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ACCS_NOTES
    return None

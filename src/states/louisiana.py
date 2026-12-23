"""Louisiana: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the Louisiana
Community and Technical College System's (WorkReady U) policies, the rule's Word file (read by the shared readers) and the one statute section on
the Legislature's web site (legis.la.gov: the law text sits in one `WPMainDoc` block, read here). Hooks are described in src/states/__init__.py. Written for
this corpus; the notes are docs/research/louisiana-adult-education-and-sources.md."""
from __future__ import annotations

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render

MARKER = "la-node"
LEGIS = "legis.la.gov"

# Word files whose tables carry alt text that the toolkit's reader prints (tests/louisiana/test_louisiana_docx_alt_text.py derives this set from the snapshots).
DOCX_ALT_TEXT: frozenset = frozenset()
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space, in the table's place.")

LEGIS_NOTES = (
    "Text taken from the page of the Louisiana Legislature (legis.la.gov): the law block of the page (`WPMainDoc`), one line per paragraph. "
    "The page's menus, session and committee links, login links, the previous and next buttons, the print link and the footer are not read. "
    "The history line (the Acts that enacted and amended the section) is part of the law block and is kept.")


def legis_page_to_text(raw: bytes) -> str:
    node = find(parse(raw), lambda n: n.attrs.get("id") == "WPMainDoc")
    if node is None:
        raise ValueError("the page has no `WPMainDoc` block: not a law page of the Louisiana Legislature, or its layout changed")
    return "\n".join(render(node)) + "\n"


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == LEGIS:
        return legis_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return (t2.bundle_note(src)
            + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else ""))


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "statute":
        return LEGIS_NOTES
    return None

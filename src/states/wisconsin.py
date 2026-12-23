"""Wisconsin: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), one section of
the Administrative Code on docs.legis.wisconsin.gov (read here) and the Technical College System's PDF guidance and grant documents on
mywtcs.wtcsystem.edu (the shared PDF reader). A chapter address on the Legislature's site serves only a window of the chapter, so a chapter is a stub
(docs/research/wisconsin-adult-education-and-sources.md). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, find_all, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "wi-node"
LEGIS = "docs.legis.wisconsin.gov"


def _label(n) -> bool:
    return "reference" in n.classes


def code_section_to_text(raw: bytes) -> str:
    """One section of the Administrative Code at its single-section address (`?view=section`): the block `document` (the section's heading and text,
    one line per subsection, and its History), without the cross-reference labels (`span.reference` and `a.reference`, which repeat the section's
    number before each subsection) and the Up and Down navigation. A page that carries a visible navigation link to load more (`?up=1` or `?down=1`)
    is a window of a chapter, which does not hold the whole chapter, and is refused."""
    block = find(parse(raw), lambda n: n.attrs.get("id") == "document")
    if block is None:
        raise ValueError("the page has no document block: not a page of the Administrative Code, or its layout changed")
    for nav in find_all(block, lambda n: "navigation" in n.classes):
        if any(("up=1" in (a.attrs.get("href") or "") or "down=1" in (a.attrs.get("href") or "")) for a in find_all(nav, lambda a: a.tag == "a")):
            raise ValueError("the page is a window of a chapter (it prints a link to load the lines above or below), not the whole chapter or a whole section")
    skip = lambda n: n.tag in ("script", "style") or _label(n) or any(c.startswith("navigation") for c in n.classes)
    lines = [l for l in render(block, skip=skip) if l.strip()]
    if not lines:
        raise ValueError("the page's document block is empty")
    return "\n".join(lines) + "\n"


def _is_legis(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == LEGIS


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == LEGIS and not slice_:
        return code_section_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_legis(src):
        first = text.split("\n", 1)[0]
        if not _squash(first).startswith(_squash(src["identity_text"])):
            raise ValueError(f"{src['id']}: {what_is} is not the cited section: it opens with {first[:80]!r}, not {src['identity_text']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """None for a plan item and for a rule section: the History dates each amendment, not the text now in force."""
    return None if doc_type in ("title_ii_plan", "rule") else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    note = t2.bundle_note(src)
    if src.get("id") == "wi-title-ii-plan-forms":
        note += (" The portal's item for the Authorizing or Certifying Representative (https://wioaplans.dol.gov/node/492921) is not part of "
                 "this document: it printed only the portal's \"Narrative not saved yet.\", so there was no answer to mirror.")
    return note


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and _is_legis(src):
        return ("Text taken from the section's document block at the Legislature's single-section address: the section's number and heading, each "
                "subsection and its History, one line each. The cross-reference labels the page prints before each subsection, the Legislature's "
                "menus and the Up and Down navigation are not read. The effective_date is empty: the History dates each amendment, and the section "
                "was last amended by the act its History names.")
    return None

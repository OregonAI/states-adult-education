# Adapted from OregonAI/states-career-technical-education src/states/arizona.py at a4bc969 (the Legislature's per-section reader and the section identity check); what changed and why: docs/research/arizona-adult-education-and-sources.md
"""Arizona: the Legislature's per-section pages of the Arizona Revised Statutes (azleg.gov/ars/15/<number>.htm), their identity check, and the
Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). The Department of
Education's host (www.azed.gov) refuses the Fetcher (Cloudflare managed challenge), so its pages are stubs and have no hook here. Hooks are
described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "az-node"
AZLEG = "www.azleg.gov"

_SECTION_NUMBER = re.compile(r"\d+-\d+(?:\.\d+)?\s*\.?")


def _starts_with_green_section_number(paragraph) -> bool:
    """The Legislature prints a section's number in green, first in its heading paragraph."""
    first = next((c for c in paragraph.children if not (isinstance(c, str) and not c.strip())), None)
    return (isinstance(first, html_reader.Node) and first.tag == "font" and (first.attrs.get("color") or "").upper() == "GREEN"
            and _SECTION_NUMBER.fullmatch(first.text()) is not None)


def azleg_html_to_text(raw: bytes) -> str:
    """The section's heading line and one line per `<p>` paragraph of the page, read by the shared tree reader."""
    paragraphs = html_reader.find_all(html_reader.parse(raw), lambda n: n.tag == "p")
    if not paragraphs or not _starts_with_green_section_number(paragraphs[0]):
        raise ValueError("Arizona page has no section heading (the Legislature's green section number): the page "
                         "layout changed or it is not a section page")
    lines = [html_reader.line(p) for p in paragraphs]
    return "\n".join(line for line in lines if line) + "\n"


_CITE = re.compile(r"A\.R\.S\. (\d+-\d+(?:\.\d+)?)((?:\([A-Za-z0-9]+\))*)")
_PRINTED = re.compile(r"(\d+-\d+(?:\.\d+)?)\s*\.")


def _check_statute(src, text, what_is):
    """The page's heading line prints the section's number: it is the number the citation names (a whole-number
    match, not a prefix). The shared check then needs the seed title in the text."""
    if src["doc_type"] != "statute":
        return False
    m = _CITE.fullmatch(src["citation"])
    if not m:
        raise ValueError(f"{src['id']}: {src['citation']!r} is not a citation of the form A.R.S. <number> "
                         f"(optionally with subsection parentheses): the section number would go unchecked")
    first = text.splitlines()[0] if text.strip() else ""
    printed = _PRINTED.match(first)
    if not printed or printed.group(1) != m.group(1):
        raise ValueError(f"{src['id']}: {what_is} is not A.R.S. {m.group(1)}: it prints section "
                         f"{printed.group(1) if printed else repr(first[:40])}")
    return False


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == AZLEG and doc_type == "statute":
        return azleg_html_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return _check_statute(src, text, what_is)


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def effective_date(text, doc_type):
    return None if doc_type == "title_ii_plan" else UNHANDLED


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute" and fmt == "html":
        return ("Text taken from the Legislature's page for the section (www.azleg.gov/ars/15/<number>.htm): the section's heading line "
                "(its number in green and its caption) and each paragraph of the page, one line per paragraph. Left out: the page's head (its "
                "title and the date the page was created), which are not the statute.")
    return None

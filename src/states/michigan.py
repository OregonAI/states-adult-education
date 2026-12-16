"""Michigan: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and a section of the Michigan
Compiled Laws, which the Legislature serves as a PDF (read whole by the shared PDF reader). Michigan's Department pages (michigan.gov) refuse the Fetcher, so no
Department page reader is written. Written for this corpus: corpus 1's Michigan module reads the Legislature's html pages and executive orders, none of which this state holds
(docs/research/michigan-adult-education-and-sources.md). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "mi-node"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


_MCL_SECTION = re.compile(r"MCL (\d+\.\d+[a-z]?)")


def _check_statute(src, text, what_is):
    """A section's PDF prints its heading on a line that opens on the section number (`388.1707 Adult education programs; ...`): the number is read whole
    (388.170 is not 388.1707). The shared check then needs the seed's `identity_text` in the text."""
    m = _MCL_SECTION.fullmatch(src["citation"])
    heading = next((ln.strip() for ln in text.splitlines() if re.match(r"\s*\d+\.\d+[a-z]? ", ln)), "")
    if not m or heading.split(" ", 1)[0] != m.group(1):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its section heading is {heading[:60]!r}")
    return False


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and (src.get("format") or "html") == "pdf":
        return _check_statute(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item and a section print no effective date (a plan item's cycle, a section's compilation, is `source_version`)."""
    return None if doc_type in ("title_ii_plan", "statute") else UNHANDLED


_COMPILATION = re.compile(r"Michigan Compiled Laws (Complete Through PA \d+ of \d{4})")


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if doc_type == "statute" and fmt == "pdf" and (m := _COMPILATION.search(text)):
        return m.group(1)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None


def extra_notes(src, fmt, text, eff, version):
    if src["doc_type"] == "statute" and fmt == "pdf":
        return (" The Legislature's PDF prints, at the foot of every page, \"Michigan Compiled Laws Complete Through PA 114 of 2026\", a line that begins "
                "\"Rendered\" (the date it was rendered, the page number and \"Courtesy of legislature.mi.gov\"); those lines stay between the paragraphs where the pages break. source_version is the compilation the footer names"
                + (f" ({version})" if version else "") + "; the section prints no effective date of its own.")
    return t2.bundle_note(src)

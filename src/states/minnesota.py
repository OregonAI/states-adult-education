# Adapted from OregonAI/states-career-technical-education src/states/minnesota.py at a4bc969 (the Revisor of Statutes' page reader, the line slice and the operative-date check); what changed and why: docs/research/minnesota-adult-education-and-sources.md
"""Minnesota: sections cut from the Revisor of Statutes' page for chapter 124D, and the Title II (AEFLA) items of the state's WIOA plan
on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). Hooks are described in src/states/__init__.py. The Revisor's
page is read by the shared HTML reader (`corpus_toolkit.html_reader`): a tree built with the standard library's parser, then rendered one line
per block (paragraph, heading, list item, table row)."""
from __future__ import annotations

import datetime
import re

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import Glue, find, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "mn-node"


# ---- the reader: the shared HTML tree reader, with the Revisor's label markup glued ---------------------------

# Number labels (Revisor's `Subp. 2.`, `A.`, `(1)`) and the headnote after them are glued to the paragraph that follows.
_GLUE = Glue(labels=frozenset({"subp_no", "subd_no", "item_no", "subitem_no", "unit_no", "subunit_no"}),
             parents=frozenset({"history", "stat_auth", "published"}))


def _render(node, skip=lambda n: False) -> list[str]:
    return render(node, skip, glue=_GLUE)


# ---- Revisor: a statute chapter's page ---------------------------------------

def revisor_to_text(raw: bytes, doc_type: str) -> str:
    """A Revisor page: the heading it prints for the edition (`2026 Minnesota Statutes`, `Minnesota Administrative
    Rules`), then the statute or rule region (`#xtend`) one line per paragraph. The resource box, navigation, the
    Authenticate and PDF links and the footer around it are not text of the instrument."""
    tree = parse(raw)
    region = find(tree, lambda n: n.attrs.get("id") == "xtend")
    if region is None:
        what = "statute" if doc_type == "statute" else "rule"
        raise ValueError(f"the page has no {what} region (#xtend): not a Revisor {what} page, or its layout changed")
    header = find(tree, lambda n: n.attrs.get("id") == "header")
    h1 = find(header, lambda n: n.tag == "h1") if header is not None else None
    lines = ([h1.text()] if h1 is not None and h1.text() else []) + _render(region)
    return "\n".join(lines) + "\n"


def slice_lines(text: str, start: str, end_before: str) -> str:
    """The lines from the one line that begins with `start` to the line before the first later line that
    begins with `end_before`."""
    lines = text.splitlines()
    first = [i for i, l in enumerate(lines) if l.startswith(start)]
    if len(first) != 1:
        raise ValueError(f"{start!r} begins {len(first)} lines of the page (the layout changed, or the slice is wrong)")
    stop = next((i for i in range(first[0] + 1, len(lines)) if lines[i].startswith(end_before)), None)
    if stop is None:
        raise ValueError(f"{end_before!r} does not begin a line after {start!r}: the slice would be a guess")
    return "\n".join(lines[first[0]:stop]) + "\n"


_EDITION = re.compile(r"^\d{4} Minnesota Statutes$")


_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"]


_OPERATIVE = re.compile(r"\b(?:operative|effective|takes effect)\b[^.\[\]]{0,40}?\b(" + "|".join(_MONTHS)
                        + r")\s+(\d{1,2}),\s+(\d{4})", flags=re.I)


def _not_yet_operative(text: str, today: datetime.date | None = None) -> list[str]:
    """ISO dates after `today` that the text prints as the day a provision becomes operative or effective."""
    today = today or datetime.date.today()
    out = []
    for mon, day, year in _OPERATIVE.findall(" ".join(text.split())):
        try:
            d = datetime.date(int(year), _MONTHS.index(mon.capitalize()) + 1, int(day))
        except ValueError:
            continue
        if d > today:
            out.append(d.isoformat())
    return out


_STATUTE = re.compile(r"Minn\. Stat\. (\d{1,3}[A-Z]?\.\d{1,4}[A-Z]?)")


def _refuse(src, what_is, why):
    raise ValueError(f"{src['id']}: {what_is} is not the cited instrument {src['citation']}: {why}")


def _check_section(src, text, what_is, number):
    """A section cut from the chapter page is the instrument when its first line is the edition heading, its second the chapter's
    heading, its third the heading the seed entry names (`identity_text`: the number and title as the Revisor prints them) and that
    heading begins with the cited number; and the text prints no date after today as the day it becomes operative."""
    lines = text.splitlines()
    if len(lines) < 3 or not _EDITION.match(lines[0]):
        _refuse(src, what_is, f"its first line is {lines[0][:60]!r}" if lines else "it has no text")
    want = src.get("identity_text") or src["title"]
    if _squash(lines[2]) != _squash(want) or not lines[2].startswith(number):
        _refuse(src, what_is, f"its heading is {lines[2][:80]!r}, not {want!r}")
    if later := _not_yet_operative(text):
        raise ValueError(f"{src['id']}: {what_is} prints a date after today as the day it becomes operative "
                         f"({', '.join(sorted(set(later)))}): its text is not shown to be the law in force")


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "statute" and slice_:
        whole = revisor_to_text(raw, "statute").splitlines()
        return "\n".join(whole[:2]) + "\n" + slice_lines("\n".join(whole), slice_["section_start"], slice_["section_end_before"])
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and (m := _STATUTE.fullmatch(src["citation"])):
        _check_section(src, text, what_is, m.group(1))
        return True
    return False


def effective_date(text, doc_type):
    """A Revisor page prints no effective date for a statute (`History` lists the session laws)."""
    return None if doc_type in ("statute", "title_ii_plan") else UNHANDLED


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    first = text.splitlines()[0] if text.strip() else ""
    if doc_type == "statute" and _EDITION.match(first):
        return first
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute":
        return ("The Revisor of Statutes serves one page for the whole chapter (`/statutes/cite/124D/full`); this document is one section "
                "cut from it: the edition heading and the chapter heading the page prints, then the lines from the section's heading to "
                "the line before the next section's heading, read by the shared reader (one line per paragraph, a subdivision's number and "
                "headnote joined to its text, the History line; the Revisor's `§` permalink before each subdivision is not read). The chapter's table of sections, the Revisor's navigation, resource "
                "box and footer are not read.")
    return None


def extra_notes(src, fmt, text, eff, version):
    sl = src.get("slice")
    if sl:
        return (f" The snapshot is the whole chapter's page; this document is the part of it from the line that opens "
                f"{sl['section_start']!r} to the line before {sl['section_end_before']!r}.")
    return t2.bundle_note(src)

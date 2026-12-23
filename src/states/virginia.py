# Adapted from OregonAI/states-career-technical-education src/states/virginia.py at a4bc969 (the Virginia Law portal readers for the Code of Virginia and the Virginia Administrative Code, and the rule's effective date); what changed and why: docs/research/virginia-adult-education-and-sources.md
"""Virginia: the Code of Virginia and the Virginia Administrative Code as the Virginia Law portal prints them (law.lis.virginia.gov), and the
Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). Hooks are
described in src/states/__init__.py."""
from __future__ import annotations

import datetime
import re
import urllib.parse

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.ingest_common import _MONTHS, _squash
from src.states import UNHANDLED

LAW = "law.lis.virginia.gov"
MARKER = "va-node"


def _cut(lines: list[str], start: str, end_before: str) -> list[str]:
    """The section's heading line, an empty line, then the lines from the first line that begins with `start` to the
    line before the first later line that begins with `end_before`. A marker that is not on the page is an error:
    the cut would be a guess."""
    first = next((i for i, l in enumerate(lines) if i and l.startswith(start)), None)
    if first is None:
        raise ValueError(f"the slice's start {start!r} begins no line of the section (the page changed, or the slice is wrong)")
    stop = next((i for i in range(first + 1, len(lines)) if lines[i].startswith(end_before)), None)
    if stop is None:
        raise ValueError(f"the slice's end {end_before!r} begins no line after {start!r}: the slice would be a guess")
    return [lines[0], ""] + lines[first:stop]


def code_to_text(raw: bytes, slice_: dict | None = None) -> str:
    """A section page of the Code of Virginia: the section's heading, its text and its history note (`span#va_code`),
    one line per paragraph by the shared HTML reader; with a slice, the heading and the lines it names. The page's print header (title and chapter names) and its print
    date, which is the day of the fetch, sit beside that span and are not the statute."""
    node = find(parse(raw), lambda n: n.tag == "span" and n.attrs.get("id") == "va_code")
    if node is None:
        raise ValueError("the page has no Code of Virginia section (span#va_code): not a section page of the Virginia Law "
                         "portal, or its layout changed")
    lines = render(node)
    if slice_:
        lines = _cut(lines, slice_["section_start"], slice_["section_end_before"])
    return "\n".join(lines) + "\n"


def admincode_to_text(raw: bytes) -> str:
    """A rule page or a whole-chapter page of the Virginia Administrative Code (`article#admincode`): the chapter or
    rule heading, every part, rule, authority line and history note in the order printed, one line per paragraph by the
    shared HTML reader. The page's navigation, print header and print date sit outside that article."""
    node = find(parse(raw), lambda n: n.tag == "article" and n.attrs.get("id") == "admincode")
    if node is None:
        raise ValueError("the page has no Virginia Administrative Code text (article#admincode): not a rule or chapter page "
                         "of the Virginia Law portal, or its layout changed")
    return "\n".join(render(node)) + "\n"


# ---- printed dates ---------------------------------------------------------------------------------

_RULE_HEAD = re.compile(r"8VAC\d+-\d+-\d+\.")
_EFF = re.compile(rf"\beff\. ({_MONTHS}) (\d{{1,2}}), (\d{{4}})")


def effective_date(text, doc_type):
    """A single rule's historical note lists its Register entries oldest first (`Derived from Virginia Register Volume
    34, Issue 24, eff. August 23, 2018; amended, ... eff. October 24, 2024.`); the newest `eff.` date is the day its
    current text took effect. A whole chapter has no one date, and a statute's notes belong to its amending acts."""
    if doc_type != "rule":
        return UNHANDLED
    lines = text.splitlines()
    if not lines or not _RULE_HEAD.match(lines[0]):
        return None
    dates = []
    for m in _EFF.finditer(lines[-1]):
        try:
            dates.append(datetime.date(int(m.group(3)), _MONTHS.split("|").index(m.group(1)) + 1, int(m.group(2))))
        except ValueError:
            return None
    return max(dates).isoformat() if dates else None


def _check_first_line(src, text, what_is):
    """A section or rule is the cited one when the first line of its text is the identity phrase (`§ 22.1-227.01`,
    `8VAC20-23-220`), alone or followed by a period, a space and the heading: `§ 22.1-227.01` is neither `§ 22.1-227.011` nor `§ 22.1-227`."""
    want = _squash(src["identity_text"])
    first = next((_squash(l) for l in text.splitlines() if l.strip()), "")
    if first != want and not first.startswith(want + ". "):
        raise ValueError(f"{src['id']}: {what_is} is not the cited instrument: its first line is {first[:80]!r}, "
                         f"not {src['identity_text']!r}")


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == LAW and doc_type == "statute":
        return code_to_text(raw, slice_)
    if fmt == "html" and host == LAW and doc_type == "rule":
        return admincode_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    host = urllib.parse.urlsplit(src.get("url") or "").hostname
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if host == LAW and src["doc_type"] in ("statute", "rule"):
        if not src.get("identity_text"):
            raise ValueError(f"{src['id']}: a Code or Administrative Code entry needs identity_text (the section number "
                             "the page prints first, e.g. '\u00a7 22.1-254.2', or the chapter heading)")
        _check_first_line(src, text, what_is)
        return True
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    host = urllib.parse.urlsplit(src["url"]).hostname
    if fmt != "html":
        return None
    if src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if host == LAW and src["doc_type"] == "statute":
        return ("Text taken from the section page of the Virginia Law portal (law.lis.virginia.gov): the section's heading, its "
                "text and its history note (the acts that enacted and amended it), one line per paragraph. Left out: the page's "
                "navigation, its print header (the title and chapter names) and its print date, which is the day the page was "
                "fetched and not part of the statute.")
    if host == LAW and src["doc_type"] == "rule":
        return ("Text taken from the page of the Virginia Law portal (law.lis.virginia.gov) that prints the Virginia "
                "Administrative Code text: the heading, each part and rule, the statutory authority line and the historical "
                "notes in the order printed, one line per paragraph. Left out: the page's navigation, its print header and its "
                "print date, which is the day the page was fetched and not part of the rule. A single rule's effective_date is "
                "the newest `eff.` date its historical note prints; a whole chapter has none.")
    return None

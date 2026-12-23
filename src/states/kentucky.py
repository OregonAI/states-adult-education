# Adapted from OregonAI/states-career-technical-education src/states/kentucky.py at a4bc969 (the Kentucky Revised Statutes identity check; the regulation reader below is this corpus's own); what changed and why: docs/research/kentucky-adult-education-and-sources.md
"""Kentucky: the Kentucky Revised Statutes as the Legislative Research Commission publishes them (one PDF per section, read by the
shared PDF reader), the Kentucky Administrative Regulations as its regulation pages print them (the current text, read here) and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import datetime
import re

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "ky-node"
LRC = "apps.legislature.ky.gov"

_KRS_CITE = re.compile(r"KRS (\d+[A-Z]?\.\d+[A-Z]?)")


def _check_statute(src, text, what_is):
    """A statute PDF is one section and opens on its number, then the caption (`156.802 Office of Career...`).
    The number is read whole (156.80 is not 156.802, 151.138 is not 151B.138). The shared check then needs the
    caption (the seed title) in the text."""
    number = _KRS_CITE.fullmatch(src["citation"]).group(1)
    first = text.split(None, 1)[0] if text.strip() else ""
    if first != number:
        raise ValueError(f"{src['id']}: {what_is} is not KRS {number}: it opens on {first[:30]!r}")
    return False


_KAR_CITE = re.compile(r"(\d+) KAR (\d+):(\d+)")
_KAR_HEAD = re.compile(r"(\d+ KAR \d+:\d+)\.(.*)")
_KAR_DATE = re.compile(r"(?:\beff\.|\bTAm) (?:eff\. )?(\d{1,2})-(\d{1,2})-(\d{4})")


def kar_to_text(raw: bytes) -> str:
    """A regulation page of the Kentucky Administrative Regulations: the current text (`div#regular-content`), one line per
    paragraph by the shared HTML reader: the heading, the relates-to, authority and necessity statements, every section, the
    history note and the filing and contact lines. The same page holds, hidden, the text as it appeared before it was engrossed
    (`div#alternate-content`, with the changes marked), and its menus, download links and expiration line: none of those is read."""
    node = find(parse(raw), lambda n: n.tag == "div" and n.attrs.get("id") == "regular-content")
    if node is None:
        raise ValueError("the page has no current regulation (div#regular-content): not a regulation page of the Legislative "
                         "Research Commission, or its layout changed")
    return "\n".join(render(node)) + "\n"


def _check_regulation(src, text, what_is):
    """The first line (after a `Technical Amendment: <date>` line, when the page prints one) is `13 KAR 3:050.GED eligibility requirements.`: the number is read whole (3:05 is not 3:050), then the
    caption (the seed's identity_text) must follow it."""
    want = _KAR_CITE.fullmatch(src["citation"])
    first = next((l for l in text.splitlines() if l.strip() and not l.startswith("Technical Amendment:")), "")
    head = _KAR_HEAD.match(first)
    if not want or not head or head.group(1) != src["citation"] or _squash(src["identity_text"]) not in _squash(head.group(2)):
        raise ValueError(f"{src['id']}: {what_is} is not the cited regulation {src['citation']}: its first line is {first[:80]!r}")
    return True


def effective_date(text, doc_type):
    """A regulation's history note lists its filings oldest first (`... eff. 4-5-2022; 49 Ky.R. 856, 1411; eff. 4-4-2023.`, or
    ending in a technical amendment, `TAm 11-10-2022`); the newest date printed after `eff.` or `TAm` is taken."""
    if doc_type != "rule":
        return None if doc_type == "title_ii_plan" else UNHANDLED
    history = next((l for l in text.splitlines() if l.startswith("HISTORY:")), "")
    dates = []
    for m in _KAR_DATE.finditer(history):
        try:
            dates.append(datetime.date(int(m.group(3)), int(m.group(1)), int(m.group(2))))
        except ValueError:
            return None
    return max(dates).isoformat() if dates else None


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == LRC and doc_type == "rule":
        return kar_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and _KRS_CITE.fullmatch(src["citation"]):
        return _check_statute(src, text, what_is)
    if src["doc_type"] == "rule" and _KAR_CITE.fullmatch(src.get("citation") or ""):
        return _check_regulation(src, text, what_is)
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "rule":
        return ("Text taken from the regulation page of the Legislative Research Commission (apps.legislature.ky.gov): the current "
                "text, one line per paragraph, with its history note and its filing and contact lines. The page also holds, "
                "hidden, the text as it appeared before it was engrossed, with the changes marked, and its menus, download links "
                "and expiration line; none of those is read. The effective_date is the newest date the history note prints "
                "after `eff.` or `TAm` (a technical amendment).")
    return None

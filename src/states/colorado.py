"""Colorado: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and the Department of Education's State Assessment Policy,
a Word file read whole by the shared reader. The Department's other pages are on a host (ed.cde.state.co.us) that answers a Cloudflare managed challenge, and the Secretary of State's rule
PDFs are opened by a script, so neither has a reader: they are stubs in the seed."""
from __future__ import annotations

import datetime
import re

from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "co-node"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == "wioaplans.dol.gov" and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


_EFFECTIVE = re.compile(r"^Effective ([A-Z][a-z]+) (\d{1,2})(?:st|nd|rd|th)?,? (\d{4})\s*$", re.M)


def effective_date(text, doc_type):
    """A plan item prints none. The State Assessment Policy prints "Effective July 1st, 2024" on its title page, a form the shared label reader does not read (the ordinal)."""
    if doc_type == "title_ii_plan":
        return None
    if m := _EFFECTIVE.search(text):
        return datetime.datetime.strptime(" ".join(m.groups()), "%B %d %Y").date().isoformat()
    return UNHANDLED


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    return None


DOCX_ALT_TEXT = frozenset({"co-state-assessment-policy"})

# Word files whose tables carry alt text that the toolkit's reader prints (the test beside the state's tests derives this set from the snapshot).
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space, in the table's place (corpus-toolkit #266).")


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else "")

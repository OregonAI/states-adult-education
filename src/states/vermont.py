"""Vermont: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), a section of the Legislature's Vermont Statutes Online
(legislature.vermont.gov), whose page is the block `<div id="main-content">` with a sidebar beside it, and the Agency of Education's policy manual as the Legislature filed it with testimony
(a PDF, read whole by the shared PDF reader). Written for this corpus: corpus 1's Vermont module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "vt-node"
LEG_HOSTS = ("legislature.vermont.gov",)
_REVISED = re.compile(r"\(Revised: ([A-Z][a-z]+ \d{1,2}, \d{4})\)")


def _is_main(node) -> bool:
    return node.attrs.get("id") == "main-content"


def statute_page_to_text(raw: bytes) -> str:
    """The page's `<div id="main-content">`: the headings (title, chapter, subchapter), the cite line and the section's text, one line per paragraph. The print button, the site's
    unofficial-copy note, the breadcrumb, the sidebar's menu and the page header and footer are not read."""
    main = hr.find(hr.parse(raw), _is_main)
    if main is None:
        raise ValueError("Vermont statutes page has no main block (<div id=\"main-content\">): the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript") or bool({"print-top", "alert", "breadcrumb"} & n.classes)
    return "\n".join(hr.render(main, skip=skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in LEG_HOSTS and doc_type == "statute":
        return statute_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a statute section prints the history of each amendment; the manual prints the day it was revised and a change log, not
    a date from which it applies. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. The Agency's manual: the revision its page footer prints (`(Revised: March 13, 2026)`)."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if fmt == "pdf" and doc_type == "procedure" and (m := _REVISED.search(text)):
        return f"Revised {m.group(1)}"
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's main block (the headings of the title, chapter and subchapter, the cite line and the text of the section, one line per paragraph). The print "
                "button, the breadcrumb, the sidebar's menu and the site's header and footer are not read. The page also prints a note, above the section, that the Vermont Statutes Online "
                "\"is an unofficial copy of the Vermont Statutes Annotated that is provided as a convenience\"; the note is the Legislature's about its site, not part of the section, and is "
                "not in the text. The section's history (the acts that added and amended it) is printed after its last subsection and is kept. No effective date is recorded for the "
                "section: its history gives one for each amendment.")
    return None


def extra_notes(src, fmt, text, eff, version):
    if fmt == "pdf" and src["doc_type"] == "procedure":
        return (" The Agency of Education issued this manual (the cover says so) and it is held from the copy the Legislature's House Commerce workgroup posted as a witness document "
                "(follow-up testimony on S.313, 2026-04-17): the Agency's own posting could not be fetched, so a later edition may exist there." + (f" source_version is the revision the page footer prints ({version})." if version else ""))
    return t2.bundle_note(src)

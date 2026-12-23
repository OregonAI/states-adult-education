"""Nebraska: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), pages of the
Department of Education's Adult Education and GED section on www.education.ne.gov and sections of the Revised Statutes on www.nebraskalegislature.gov
(both read here). The Secretary of State's rules site serves a script shell, so no rule of Title 92 is held
(docs/research/nebraska-adult-education-and-sources.md). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.ingest_common import _squash

MARKER = "ne-node"
NDE = "www.education.ne.gov"
LEG = "www.nebraskalegislature.gov"
LEG_HOSTS = (LEG, "nebraskalegislature.gov")
UPDATED = re.compile(r"^Updated\s+\S")


def nde_page_to_text(raw: bytes) -> str:
    """A page of the Adult Education and GED section: the block `primary-content` (the heading and the page's text, one line per paragraph and list
    item by the shared tree reader), then the page's own "Updated <date>" line, which sits below it. The department's menus, the section's menu and the
    feedback form sit outside the block and are not read."""
    root = parse(raw)
    block = find(root, lambda n: n.attrs.get("id") == "primary-content")
    if block is None:
        raise ValueError("the page has no primary-content block: not a page of the Adult Education and GED section, or its layout changed")
    lines = render(block)
    updated = find(root, lambda n: n.tag == "div" and "text-right" in n.classes and UPDATED.match(" ".join(n.text().split())))
    if updated is not None:
        lines.append(" ".join(updated.text().split()))
    return "\n".join(lines) + "\n"


def statute_to_text(raw: bytes) -> str:
    """A section of the Revised Statutes: the block `statute` (the number, the section's heading, its text and its Source notes, one line each)."""
    block = find(parse(raw), lambda n: "statute" in n.classes and n.tag == "div")
    if block is None:
        raise ValueError("the page has no statute block: not a section of the Revised Statutes, or its layout changed")
    return "\n".join(render(block)) + "\n"


def _host(src) -> str | None:
    return urlsplit(src.get("url") or "").hostname


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == NDE and not slice_:
        return nde_page_to_text(raw)
    if fmt == "html" and host in LEG_HOSTS and not slice_:
        return statute_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    first = text.split("\n", 1)[0]
    if (src.get("format") or "html") == "html" and _host(src) == NDE:
        # a page is the cited one when its heading (the first line) is the seed title; a page that only mentions the title is not
        if _squash(first) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its heading is {first[:80]!r}, not {src['title']!r}")
        return True
    if (src.get("format") or "html") == "html" and _host(src) in LEG_HOSTS:
        if _squash(first) != _squash(src["identity_text"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited section: it opens with {first[:80]!r}, not {src['identity_text']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """None for a plan item and for a department page (it prints only when it was updated, which is not a date the text takes effect). A statute
    never reaches this hook: the shared reader gives a statute no effective date, because the `Effective Date:` its Source notes print is the
    amending act's."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    last = text.rstrip("\n").rsplit("\n", 1)[-1]
    return last if UPDATED.match(last) else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "statute":
        return ("Text taken from the section's statute block on the Legislature's site: the section number, its heading, its text and its Source "
                "notes, one line each. The Legislature's menus, the links to the neighbouring sections and its footer are not read. The section has no "
                "effective_date: the `Effective Date:` its Source notes may print is the amending act's.")
    if fmt == "html":
        return ("Text taken from the page's content block on www.education.ne.gov: the heading and every paragraph and list item of the page, one line "
                "each, then the \"Updated <date>\" line the page prints below it (the source_version). The department's menus, the section's menu "
                "and the feedback form are not read. The effective_date is empty: the page prints only when it was updated.")
    return None

"""Nevada: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of the Department of Education's site
(doe.nv.gov, whose page body is the `main-content` block), and the Legislature's chapter pages of the Nevada Revised Statutes and Nevada Administrative Code, cut to a section
range. PDFs (the Department's policies, handbook and requests for proposals) are read whole by the shared reader. Written for this corpus: corpus 1's Nevada module reads
other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "nv-node"
PAGE_HOSTS = ("doe.nv.gov",)
LEG_HOSTS = ("www.leg.state.nv.us", "leg.state.nv.us")


def _is_main_content(node) -> bool:
    return any(c.startswith("style_main-content__") for c in node.classes)


def nevada_page_to_text(raw: bytes) -> str:
    """The page's `main-content` block: its heading and the blocks of the body, one line per paragraph or list item. The site's menus, the breadcrumb, the sidebar with the
    office's contact block and the footer sit outside it and are not read."""
    block = hr.find(hr.parse(raw), _is_main_content)
    if block is None:
        raise ValueError("Nevada page has no main-content block: the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    return "\n".join(hr.render(block, skip=skip)) + "\n"


# ---- the Legislature's chapter pages ---------------------------------------------------------------------------------------------

# The chapter pages print a table of contents before the body (`COLeadline`, `COHead2`, `COHead4`, `MsoToc1` to `MsoToc3`); its rows repeat each section's number and
# leadline, so a slice that began at "NAC 390.018 " would begin in the contents. They are not read.
_CONTENTS = {"COLeadline", "COHead2", "COHead4", "MsoToc1", "MsoToc2", "MsoToc3"}


def _is_contents(node) -> bool:
    return bool(node.classes & _CONTENTS)


def leg_html_to_text(raw: bytes, slice_: dict | None = None) -> str:
    """The page's body as lines, one per paragraph, the contents rows left out. With a slice: the page's first lines (the revision stamp and the chapter heading) and the
    lines from the first that begins with `section_start` up to the first later line that begins with `section_end_before`."""
    body = hr.find(hr.parse(raw), lambda n: n.tag == "body")
    if body is None:
        raise ValueError("the page has no body: not a Legislature chapter page")
    lines = hr.render(body, skip=_is_contents)
    if slice_:
        first = next((i for i, l in enumerate(lines) if l.startswith(slice_["section_start"])), None)
        if first is None:
            raise ValueError(f"section_start {slice_['section_start']!r} begins no line of the page")
        stop = next((i for i in range(first + 1, len(lines)) if lines[i].startswith(slice_["section_end_before"])), None)
        if stop is None:
            raise ValueError(f"section_end_before {slice_['section_end_before']!r} begins no line after {slice_['section_start']!r}")
        head = [l for l in lines[:first] if l.startswith("[Rev.") or l.startswith("CHAPTER ")]
        lines = head + lines[first:stop]
    return "\n".join(lines) + "\n"


_HEADING = re.compile(r"^(NRS|NAC) (\d+[A-Z]?\.\d+[A-Z]?)(?:\s|$)")
_CITE = re.compile(r"(NRS|NAC) (\d+[A-Z]?\.\d+[A-Z]?)(?: - (\d+[A-Z]?\.\d+[A-Z]?))?")


def _check_sections(src, text, what_is):
    """A one-section entry is the text with that one `NRS n.n` (or `NAC n.n`) heading line; a range opens on its first section and its last heading is its last."""
    cite = src["citation"]
    found = [m.groups() for l in text.splitlines() if (m := _HEADING.match(l))]
    heads = [number for _, number in found]
    if not heads:
        raise ValueError(f"{src['id']}: {what_is} prints no section heading (`NRS n.n` or `NAC n.n`): the page layout changed or it is not a Legislature chapter page")
    kind, first, last = _CITE.fullmatch(cite).groups()
    if heads[0] != first or heads[-1] != (last or first) or (last is None and len(heads) != 1) or any(k != kind for k, _ in found):
        raise ValueError(f"{src['id']}: {what_is} is not {cite}: it prints sections {heads[0]}..{heads[-1]} ({len(heads)} headings)")


# ---- hooks (see src/states/__init__.py) ------------------------------------------------------------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return nevada_page_to_text(raw)
    if fmt == "html" and host in LEG_HOSTS and doc_type in ("statute", "rule"):
        return leg_html_to_text(raw, slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] in ("statute", "rule") and (src.get("format") or "html") == "html" and _CITE.fullmatch(src["citation"]):
        _check_sections(src, text, what_is)
    return False


_REVISION = re.compile(r"^\[(Rev\. [^\]]+)\]$")


def effective_date(text, doc_type):
    """A section's history line prints the dates of its amendments, not the section's own; a page prints none."""
    if doc_type in ("statute", "rule", "policy", "title_ii_plan"):
        return None
    return UNHANDLED


def source_version(text, doc_type, fmt):
    """A Legislature chapter page's revision stamp on its first line, as printed; a plan item's cycle."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if fmt == "html" and doc_type in ("statute", "rule") and (m := _REVISION.match(text.splitlines()[0] if text.strip() else "")):
        return m.group(1)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] in ("statute", "rule"):
        return ("Text taken from the Nevada Legislature's chapter page, cut to the section range the seed entry names (the whole chapter where the entry names no range): the "
                "revision stamp and chapter heading the page prints first, then the lines from the first line that begins with the entry's section_start to the line before the "
                "first that begins with its section_end_before. One line per paragraph; markup and links removed, runs of white space collapsed. The page's table-of-contents "
                "rows are not read. The page declares Windows-1252 and is read as such. The revision stamp is the page's own; it is held as source_version. No effective date is "
                "read: a section's history line prints the dates of its amendments.")
    if fmt == "html":
        return ("Text taken from the page's main-content block (its heading and the blocks of the body, one line per paragraph or list item, a table row on one line with its cells "
                "separated by a vertical bar). The site's header, menus, breadcrumb, search form, the sidebar with the office's contact block and the footer are not read. Links are "
                "read as their text; the address a link goes to is not in the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.bundle_note(src)
    if fmt == "html" and src["doc_type"] in ("statute", "rule") and version:
        return f" source_version is the page's revision stamp ({version})."
    return ""

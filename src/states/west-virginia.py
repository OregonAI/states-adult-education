"""West Virginia: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`) and a
section of the West Virginia Code on the Legislature's code site (read here). The Department of Education's site (wvde.us) prints Terms of Use that
allow downloading "for non-commercial purposes only", so nothing from it is held (the seed list stubs its instruments with the printed words, the
notices rule of corpus 2). Hooks are described in src/states/__init__.py. The notes are docs/research/west-virginia-adult-education-and-sources.md."""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from src import dol_portal
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render

MARKER = "wv-node"
CODE_HOST = "code.wvlegislature.gov"


def code_section_to_text(raw: bytes) -> str:
    """A section of the West Virginia Code: the lines of the page's `entry-content` from the article's heading through the section's last line,
    one line per heading and paragraph by the shared tree reader. The chapter heading, the article menu (`Article 2A`, `All Articles`, `Article 2C`),
    the `Previous` and `Next` links to the neighbouring sections and the page loader sit outside that run and are not read."""
    body = find(parse(raw), lambda n: "entry-content" in n.classes)
    lines = render(body) if body is not None else []
    section = next((i for i, l in enumerate(lines) if l.startswith("§")), None)
    if section is None or section == 0 or not lines[section - 1].startswith("ARTICLE "):
        raise ValueError("the page prints no section under an article heading: not a section page of the code site, or its layout changed")
    end = next((i for i in range(section + 1, len(lines)) if lines[i].startswith("Previous")), len(lines))
    if end == section + 1:
        raise ValueError("the section has no text")
    return "\n".join(lines[section - 1:end]) + "\n"


def _is_code_page(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == CODE_HOST


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == CODE_HOST and doc_type == "statute" and not slice_:
        return code_section_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_code_page(src):
        # the section is the cited one when the page's section heading begins with the number the citation gives
        number = src["citation"].rsplit("§", 1)[-1]
        heading = next((l for l in text.splitlines() if l.startswith("§")), "")
        if not re.match(re.escape("§" + number) + r"\. ", heading):
            raise ValueError(f"{src['id']}: {what_is} is not the cited section: its heading is {heading[:80]!r}, not §{number}")
        return True
    return False


def effective_date(text, doc_type):
    """A plan item and a section of the code print no effective date of their own (a statute never gets one: shared rule)."""
    return None


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "statute":
        return ("Text taken from the section's own page on code.wvlegislature.gov: the article's heading, the section's heading and every paragraph of the "
                "section, one line each, up to the Previous and Next links to the neighbouring sections. The Legislature's menus, the chapter and article "
                "menus, the page loader and the footer are not read. The page prints the date it was served in its header, which is not an effective date "
                "and is not read; the section's text is the code as the site printed it that day.")
    return None

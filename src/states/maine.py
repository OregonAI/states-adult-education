"""Maine: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), the Department of Education's adult education pages on
www.maine.gov (a Drupal theme whose page is the block `<div id="maincontent2">` with the section menu beside it), the Legislature's PDF of Title 20-A chapter 315 (read whole by the shared PDF
reader) and the Secretary of State's Word files of the Department's rule chapters (read whole by the toolkit's Word reader). Written for this corpus: corpus 1's Maine module reads other
sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "me-node"
PAGE_HOSTS = ("www.maine.gov",)


def _is_main(node) -> bool:
    return node.attrs.get("id") == "maincontent2"


def maine_page_to_text(raw: bytes) -> str:
    """The page's `<div id="maincontent2">`: its heading, the kicker, and the blocks of the body, one line per paragraph or list item. The section menu beside it, the site's header, search
    form and footer and the "Back to top" link are not read; an image prints as its alternative text."""
    main = hr.find(hr.parse(raw), _is_main)
    if main is None:
        raise ValueError("Maine page has no main block (<div id=\"maincontent2\">): the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript") or (n.tag == "a" and n.text().strip() == "Back to top")
    return "\n".join(hr.render(main, skip=skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return maine_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a rule chapter prints its history (the original emergency and permanent dates, the electronic conversion and each amendment),
    not one date for the text in force; the statute chapter prints the day the PDF was made; a page prints none. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. Nothing else Maine holds prints a version."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's main block (its heading, the kicker printed under it and the blocks of the body, one line per paragraph or list item, a table row on one line with "
                "its cells separated by a vertical bar). The site's header, menus, search form and footer, the section menu beside the block and the \"Back to top\" link are not read, and an "
                "image prints as its alternative text. Links are read as their text; the address a link goes to is not in the text. The page prints no effective date.")
    return None


def extra_notes(src, fmt, text, eff, version):
    if fmt == "pdf" and src["doc_type"] == "statute":
        return (" The Legislature's PDF prints the Revisor's notice after the last section (the State's claim of copyright in the codified statutes and the disclaimer it requires of a "
                "republication, which is part of the text below) and a line at the foot of the last page that names the day the PDF was generated; those lines are kept as printed.")
    if fmt == "docx" and src["doc_type"] == "rule":
        return (" The Secretary of State's Word file prints the rule's history (the original effective dates, the electronic conversion and each amendment) at its end; no single effective "
                "date is recorded for the chapter.")
    return t2.bundle_note(src)

"""Utah: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`) and pages of the Utah State Board of Education's site
(schools.utah.gov: an Adult Education page, whose content is the page's `<div id="main-content">`, and a rule page of the Utah Administrative Code, whose rule text is the page's first,
active tab). The Policies and Procedures Guide, the guidance documents and the competition documents are PDFs read whole by the shared reader. The Legislature's site (le.utah.gov)
prints terms of use that bar commercial use without attribution; the owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15) holds statutes despite such a notice, but the Utah Code
addresses seeded answer with a script shell that holds no text and prints no address that serves it, so the sections are stubs. Written for this corpus: corpus 1's Utah module reads other sources. Hooks are described in
src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "ut-node"
BOARD_HOSTS = ("schools.utah.gov", "www.schools.utah.gov")
_SKIP_IDS = ("ou-hidden", "sidebar")


def _skip(n) -> bool:
    return n.tag in ("script", "style", "noscript") or n.attrs.get("id") in _SKIP_IDS


def board_page_to_text(raw: bytes) -> str:
    """The page's `<div id="main-content">`: the breadcrumb, the headings, paragraphs, lists and the tab panes the browser folds (their text is in the markup), one line per paragraph
    or list item. The site's menus, the page's sidebar and the footer lie outside that block."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "div" and n.attrs.get("id") == "main-content")
    if main is None:
        raise ValueError("Board page has no content (<div id=\"main-content\">): the page layout changed or it is not a page of the site")
    return "\n".join(hr.render(main, skip=_skip)) + "\n"


def rule_page_to_text(raw: bytes) -> str:
    """A rule page's first tab (the active `tab-pane`, headed Rule Text): the rule, then the related rules, the federal law and resources lists and the contact block the page prints
    under it. The History tab (the list of earlier effective files) and the About tab are other tabs and are not the rule."""
    pane = hr.find(hr.parse(raw), lambda n: "tab-pane" in n.classes and "active" in n.classes)
    if pane is None:
        raise ValueError("rule page has no rule text (an active tab-pane): the page layout changed or it is not a rule page of the site")
    return "\n".join(hr.render(pane, skip=_skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in BOARD_HOSTS and doc_type in ("policy", "grant_competition"):
        return board_page_to_text(raw)
    if fmt == "html" and host in BOARD_HOSTS and doc_type == "rule":
        return rule_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`). The rule pages print the rule without its effective date (it is in the name of the PDF the page links), the guides
    print the month they were issued. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "rule":
        return ("Text taken from the Board's rule page: its first tab (Rule Text), whole, with the related rules, federal law and resources lists and the contact block the page prints under the rule. "
                "The page's History tab (the list of earlier effective files) and About tab are not read; the page prints no effective date for the rule (the PDF it links carries one in its name).")
    if fmt == "html" and src["doc_type"] in ("policy", "grant_competition"):
        return ("Text taken from the page's own content block (the breadcrumb, headings, paragraphs and list items, one line each; the tab panes the browser folds are in the page's markup). "
                "The site's menus, sidebar and footer are not read; link targets are not part of the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

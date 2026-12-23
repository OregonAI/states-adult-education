"""Iowa: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of Iowa Workforce Development
(workforce.iowa.gov) and of the Department of Education (educate.iowa.gov), which share one Drupal theme whose page is the `<article class="node">` with a sidebar beside it,
and the Legislature's PDFs of a chapter of the Iowa Administrative Code and of the Iowa Code (read whole by the shared PDF reader; the page headers and footers they print
name the supplement or edition). Written for this corpus: corpus 1's Iowa module reads other sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.states import UNHANDLED

MARKER = "ia-node"
PAGE_HOSTS = ("workforce.iowa.gov", "educate.iowa.gov")


def _is_page_article(node) -> bool:
    return node.tag == "article" and "node" in node.classes


def iowa_page_to_text(raw: bytes) -> str:
    """The page's `<article class="node">`: its heading, date line, topic labels and body blocks, one line per paragraph or list item. The sidebar the theme sets
    beside the body (the section's menu and the contact block) and the site's header, search form and footer are not read."""
    article = hr.find(hr.parse(raw), _is_page_article)
    if article is None:
        raise ValueError("Iowa page has no article (<article class=\"node\">): the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript") or "node__sidebar" in n.classes
    return "\n".join(hr.render(article, skip=skip)) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return iowa_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a chapter of the Code prints the effective date of each of its rules in the history notes under them, not one date for
    the chapter; a page prints the day it was shown. None for all of them."""
    return None


_IAC = re.compile(r"^IAC (\d{1,2}/\d{1,2}/\d{2})\b", re.M)
_CODE = re.compile(r"\bIowa Code (\d{4}), (?:Chapter|Section) \S+")


def source_version(text, doc_type, fmt):
    """A plan item: its cycle. A chapter of the Administrative Code: the supplement date its running header prints (`IAC 5/14/25`). The Code: the edition its page footer prints
    (`Iowa Code 2026, Chapter 259A`)."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if fmt == "pdf" and doc_type == "rule" and (m := _IAC.search(text)):
        return f"IAC {m.group(1)}"
    if fmt == "pdf" and doc_type == "statute" and (m := _CODE.search(text)):
        return f"Iowa Code {m.group(1)}"
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's article (its heading, the date line the site prints under it, the topic labels and the blocks of the body, one line per paragraph or list item, "
                "a table row on one line with its cells separated by a vertical bar). The site's header, menus, search form and footer and the sidebar beside the article (the section's menu "
                "and the contact block) are not read, and an image prints as its alternative text. Links are read as their text; the address a link goes to is not in the text. The date the site "
                "prints under the heading is the day the page was shown, not an effective date of the page.")
    return None


def extra_notes(src, fmt, text, eff, version):
    if fmt == "pdf" and src["doc_type"] == "statute":
        return (" The Legislature's PDF prints a line at the foot of each page that names the edition and the day it was made (\"Iowa Code 2026, ...\"); those lines stay between the "
                "paragraphs where the pages break." + (f" source_version is the edition the footer names ({version})." if version else ""))
    if fmt == "pdf" and src["doc_type"] == "rule":
        return (" The Legislature's PDF prints a running header on each page that names the Administrative Code supplement (\"IAC 5/14/25\") and the chapter's page; those lines stay between "
                "the paragraphs where the pages break. source_version is the supplement date the header names" + (f" ({version})" if version else "")
                + "; each rule's effective date is in the history note printed under it, so no single effective date is recorded for the chapter.")
    return t2.bundle_note(src)

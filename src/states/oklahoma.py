"""Oklahoma: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), pages of the Department of Career and Technology
Education's site (oklahoma.gov, an Adobe Experience Manager site whose page body is its `<main>` element), and chapter 35 of the Department's rules, cut from the PDF of the whole of
Title 780. Other PDFs and the Word files are read whole by the shared readers. Written for this corpus: corpus 1's Oklahoma module reads other sources. Hooks are described in
src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import pdf_to_text
from src.perkins_pdf import cut_lines

MARKER = "ok-node"
PAGE_HOSTS = ("oklahoma.gov",)
END_OF_FILE = "END OF FILE"      # the seed's `section_end_before` for a cut that runs to the last line of the file


def page_to_text(raw: bytes) -> str:
    """The page's `<main>` element: its headings and the blocks of the body, one line per paragraph or list item. The site's header with its menus and the footer sit outside it."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "main")
    if main is None:
        raise ValueError("Oklahoma page has no main element: the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript")
    return "\n".join(hr.render(main, skip=skip)) + "\n"


def rule_to_text(raw: bytes, slice_: dict) -> str:
    """One chapter of the title's PDF: from the line that is the chapter's heading (a contents row, which carries dot leaders and a page number, is not that line) to the line before the
    next marker, or to the last line of the file. A marker the file does not print refuses the cut."""
    lines = pdf_to_text(raw).splitlines()
    a, b = cut_lines(lines, slice_, end_of_file=END_OF_FILE)
    return "\n".join(lines[a:b]).rstrip() + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host in PAGE_HOSTS and doc_type in ("policy", "procedure", "grant_competition"):
        return page_to_text(raw)
    if fmt == "pdf" and slice_ and host in PAGE_HOSTS and doc_type == "rule":
        return rule_to_text(raw, slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`); a page prints none; a rule prints its dates in its history notes. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page's main element (its headings and the blocks of the body, one line per paragraph or list item, a table row on one line with its cells "
                "separated by a vertical bar). The site's header and footer, which sit outside the main element, are not read; the section menu the site prints inside the main element is kept as printed, and an image prints as its alternative text. Links are read as "
                "their text; the address a link goes to is not in the text.")
    if fmt == "pdf" and src.get("slice"):
        return ("Text of one chapter of the Department's Title 780 PDF, cut from the line that is the chapter's heading to the end of the file, as `pdftotext -layout` prints it "
                "(page numbers and running heads of the pages it spans are printed where they fall).")
    return None


DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text where the file has one: the toolkit's reader prints the two run together with no "
                      "space, in the table's place (corpus-toolkit #266).")


def extra_notes(src, fmt, text, eff, version):
    if src["doc_type"] == "title_ii_plan":
        return t2.bundle_note(src)
    return DOCX_ALT_TEXT_NOTE if fmt == "docx" else ""

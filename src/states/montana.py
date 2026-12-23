"""Montana: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`), a page of the Office of Public Instruction
(opi.mt.gov, whose content is the page's `<main>` without its navigation and the site's link cards), and the section pages of the Montana Code Annotated (mca.legmt.gov).
The handbooks, the assessment standards and the competition notices are PDFs read whole by the shared reader. Written for this corpus: corpus 1's Montana module reads other
sources. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2

MARKER = "mt-node"
OPI_HOST = "opi.mt.gov"
MCA_HOST = "mca.legmt.gov"


def opi_page_to_text(raw: bytes) -> str:
    """The page's `<main id="siteContent">`: its heading, intro, the accordion blocks (their text is in the page's markup though the browser folds them), the lists and the
    staff blocks, one line per paragraph or list item. The breadcrumb and other navigation (`nav`) and the row of link cards the site sets at the foot of the content
    (`autocardnav`) are not read; the site's header, menus and footer lie outside `<main>`."""
    main = hr.find(hr.parse(raw), lambda n: n.tag == "main" and n.attrs.get("id") == "siteContent")
    if main is None:
        raise ValueError("OPI page has no content (<main id=\"siteContent\">): the page layout changed or it is not a page of the site")
    skip = lambda n: n.tag in ("script", "style", "noscript", "nav") or "autocardnav" in n.classes
    return "\n".join(hr.render(main, skip=skip)) + "\n"


def mca_section_to_text(raw: bytes) -> str:
    """A Code section's page: the section text (`div.section-content`: the catchline and the paragraphs) and its History (`div.history-content`), one line per paragraph.
    The navigation bar, the title, chapter and part headings above the section and the disclaimer under it are not the section."""
    tree = hr.parse(raw)
    section = hr.find(tree, lambda n: "section-content" in n.classes)
    history = hr.find(tree, lambda n: "history-content" in n.classes)
    if section is None or history is None:
        raise ValueError("the page has no section text (section-content) and history (history-content): not a Montana Code Annotated section page, or its layout changed")
    lines = hr.render(section) + hr.render(history)
    if not any(line.strip() for line in lines):
        raise ValueError("the page has no section text: its section-content block is empty")
    return "\n".join(lines) + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == OPI_HOST and doc_type in ("policy", "procedure"):
        return opi_page_to_text(raw)
    if fmt == "html" and host == MCA_HOST and doc_type == "statute":
        return mca_section_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints none (its cycle is `source_version`). The Code's pages print a History of the acts that made the section, not a date for it; the handbooks, the
    assessment standards and the notices print the month they were issued or updated, not an effective date. None for all of them."""
    return None


def source_version(text, doc_type, fmt):
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "statute":
        return ("Text taken from the section's page on the Legislature's Montana Code Annotated site (the catchline and the paragraphs of the section, then its History, one line per paragraph). "
                "The site's navigation, the title, chapter and part headings and the disclaimer under the section are not read. The History is the list of acts that enacted and amended the "
                "section, as printed; the page prints no effective date for the section as a whole.")
    if fmt == "html":
        return ("Text taken from the page's content area (its heading, intro, the blocks the page folds in accordions, the lists and the staff contacts, one line per paragraph or list item). "
                "The breadcrumb and menus, the row of link cards at the foot of the content, and the site's header and footer are not read. A link is read as its text; the address "
                "a link goes to is not in the text.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

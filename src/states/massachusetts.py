# Adapted from OregonAI/states-career-technical-education src/states/massachusetts.py at a4bc969 (DESE's page reader, the regulation page reader, the Legislature's section reader, the identity checks and printed dates); what changed and why: docs/research/massachusetts-adult-education-and-sources.md
"""Massachusetts: DESE's pages (the Adult and Community Learning Services pages, the High School Equivalency pages, the grant
competition pages and the policy memos), DESE's page of 603 CMR 47.00, the Legislature's page of G.L. c. 69 s. 1H, and the Title II
(AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`). Word files are
the toolkit's reader (`corpus_toolkit.docx_to_text`), PDFs the shared one (`ingest_common`). Hooks are described in
src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "ma-node"


def _class_has(node, name: str) -> bool:
    return name in node.classes


def _main_column(raw: bytes):
    """DESE's template: the page's own content is the `col-md-9` column of `<main>`; the menus, the side navigation, the
    header and the footer are around it. Two older templates are read too: the High School Equivalency home page, whose
    content is the `col-md-6` column of `<main>` (the `col-md-3` beside it holds contacts), and a `news.aspx` page, whose
    content is the `container` section of `<main>` under the site banner (the `h1` program name, left out)."""
    root = hr.parse(raw)
    main = hr.find(root, lambda n: n.tag == "main")
    col = hr.find(main, lambda n: n.tag == "div" and (_class_has(n, "col-md-9") or _class_has(n, "col-lg-9"))) if main is not None else None
    if col is None and main is not None:
        col = hr.find(main, lambda n: n.tag == "div" and "col-md-6" in n.classes and "col-lg-3" not in n.classes)
    if col is None and main is not None:
        sec = hr.find(main, lambda n: n.tag == "section" and _class_has(n, "container"))
        if sec is not None and sec.children and hr.find(sec, lambda n: n.tag == "h1") is not None:
            sec.children = [c for c in sec.children if not (hasattr(c, "tag") and c.tag == "h1")]
            col = sec
    if col is None:
        raise ValueError("Massachusetts DESE page has no main content column: the page layout changed or it is not a "
                         "DESE page")
    return col


def _plain_lists(node) -> None:
    """A list whose class is `list-none` or `list-unstyled` prints its own labels ((a), (b), or a section number) in
    the item text: it is rendered as paragraphs, so the reader adds no marker of its own."""
    for c in node.children:
        if hasattr(c, "children"):
            if c.tag in ("ol", "ul") and (_class_has(c, "list-none") or _class_has(c, "list-unstyled")):
                c.tag = "div"
                for li in c.children:
                    if hasattr(li, "tag") and li.tag == "li":
                        li.tag = "div"
            _plain_lists(c)


def _hidden_from_view(n) -> bool:
    """DESE sets an abbreviation's expansion in a screen-reader-only span before the `<abbr>`: the page shows the
    abbreviation alone, and that is what is read."""
    return n.tag == "span" and bool({"visually-hidden", "sr-only"} & n.classes)


def _is_regulation_furniture(n) -> bool:
    if n.tag in ("meta", "hr") or _hidden_from_view(n):
        return True
    if n.tag == "p" and n.text().startswith("Disclaimer"):
        return True
    if n.tag == "p" and n.attrs.get("id") == "last-updated-date":
        return True
    if n.tag in ("li", "div") and n.text() == "View All Sections":      # the page's own link, not a section
        return True
    return False


def _is_page_furniture(n) -> bool:
    return n.tag in ("meta", "hr") or _hidden_from_view(n)


def cmr_html_to_text(raw: bytes) -> str:
    col = _main_column(raw)
    _plain_lists(col)
    return "\n".join(hr.render(col, skip=_is_regulation_furniture)) + "\n"


def page_html_to_text(raw: bytes) -> str:
    """A DESE page: its title and content, and the `Last Updated:` line the page prints for itself."""
    col = _main_column(raw)
    _plain_lists(col)
    return "\n".join(hr.render(col, skip=_is_page_furniture)) + "\n"


# ---- the Legislature's General Laws pages ---------------------------------------------------------

def _law_heading(raw: bytes):
    """The page's heading (`<h2 id="skipTo">`): `Section 1F: <small>title</small>` or `Chapter 74: <small>title</small>`;
    and the node that holds it, whose later children are the section's paragraphs or the chapter's list of sections."""
    root = hr.parse(raw)
    h2 = hr.find(root, lambda n: n.tag == "h2" and n.attrs.get("id") == "skipTo")
    if h2 is None:
        raise ValueError("Massachusetts General Laws page has no section or chapter heading: the page layout changed or it "
                         "is not a General Laws page")
    parent = hr.find(root, lambda n: h2 in n.children)
    return h2, parent


def law_section_lines(raw: bytes) -> list[str]:
    """One line for the heading, then one per paragraph of the section."""
    h2, parent = _law_heading(raw)
    lines = hr.render(h2)
    after = parent.children[parent.children.index(h2) + 1:]
    holder = hr.Node("div", {})
    holder.children = after
    return lines + hr.render(holder)


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "rule":
        return cmr_html_to_text(raw)
    if fmt == "html" and doc_type in ("policy", "procedure", "grant_competition"):
        return page_html_to_text(raw)
    if fmt == "html" and doc_type == "statute":
        return "\n".join(law_section_lines(raw)) + "\n"
    return None


_AMENDED = re.compile(r"^Most Recently [Aa]mended by the Board of Education[^\n]*$|^Most Recently [Aa]mended by the Board of Elementary and Secondary Education: .+$", flags=re.M)
_MGL = re.compile(r"M\.G\.L\. c\. (\d+[A-Z]?)(?:, § (\d+[A-Z]?))?")
_LAST_UPDATED = re.compile(r"^Last Updated: .+$", flags=re.M)


def source_version(text, doc_type, fmt):
    """A plan item is its cycle; a regulation's page prints its last amendment on a line of its own; a DESE page, the date it
    was last updated."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if doc_type == "rule" and (m := _AMENDED.search(text)):
        return m.group(0).strip()
    if doc_type in ("policy", "procedure", "grant_competition") and fmt == "html" and (m := _LAST_UPDATED.search(text)):
        return m.group(0).strip()
    return None


def effective_date(text, doc_type):
    """No DESE page, regulation, memo or grant page prints its effective date in a label (read 2026-12-15): a date in
    their prose is not read as one. A plan item has none."""
    return None if doc_type in ("rule", "policy", "procedure", "grant_competition", "title_ii_plan") else UNHANDLED


def check_identity(src, text, what_is):
    """A DESE page is the cited page when it opens on its title: the title is the first line, so a page that only
    mentions another page's title is refused. A plan item is the cited one when it prints the plan's name and its heading."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and (m := _MGL.fullmatch(src["citation"])):
        first = text.splitlines()[0] if text.strip() else ""
        chapter, section = m.group(1), m.group(2)
        want = f"Section {section}:" if section else f"Chapter {chapter}:"
        if not first.startswith(want):
            raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: it opens {first[:60]!r}, not {want!r}")
        return False                # the shared check then needs the title or identity_text in the text
    if src.get("format", "html") == "html" and src["doc_type"] in ("policy", "procedure", "grant_competition"):
        first = text.splitlines()[0] if text.strip() else ""
        want = src.get("identity_text") or src["title"]
        if _squash(first) != _squash(want):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {first[:60]!r}, not {want!r}")
        return True
    return False


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)



DOCX_ALT_TEXT = frozenset({
    "ma-abe-teacher-professional-standards",
    "ma-acls-assessment-best-plus-fy27",
    "ma-acls-assessment-clas-e-fy27",
    "ma-acls-assessment-mapt-ccr-fy27",
    "ma-acls-assessment-policies-fy27",
    "ma-acls-assessment-tabe-fy27",
    "ma-acls-policies-calc-aeci",
    "ma-acls-policies-massstep",
    "ma-acls-policies-piv",
    "ma-fair-share-esol-policies",
})

# Word files whose tables carry alt text that the toolkit's reader prints (tests/test_docx_table_alt_text_note.py derives this
# set from the snapshots). The note below goes in each one's conversion notes.
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space (for example 'Correlation' followed at once by 'This table shows'), in the table's place.")


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else "")


def notes(src, fmt, text):
    dese = ("The page's main content column only (the site menus, side navigation, header and footer are not read), one "
            "line per paragraph, heading, list item and table row (a table row's cells are joined by ' | '; an ordered "
            "list item carries the marker the page prints for it: 1., a., A., i. or I.; a list that prints its own (a), (b) "
            "labels gets none added). The "
            "screen-reader-only expansion DESE sets before an abbreviation is hidden on the page and is not read; the "
            "abbreviation is. Links are read as their text: their targets are not kept.")
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "rule":
        return ("Text taken from DESE's page for the whole regulation, the `?section=all` page. " + dese +
                " The page's own 'View All Sections' link, its disclaimer about official copies and its 'Last Updated' line "
                "are left out; the regulation's table of contents and its 'Most Recently amended' line are kept.")
    if src["doc_type"] == "statute":
        return ("Text taken from the Legislature's page for the section: its heading and paragraphs, one line per "
                "paragraph. The site's menus, search form, buttons and footer are not read.")
    if src["doc_type"] in ("policy", "procedure", "grant_competition") and fmt == "html":
        return ("Text taken from DESE's page. " + dese + " The page's own 'Last Updated' line is kept. A page of DESE's older "
                "templates is read from its own content column the same way (the High School Equivalency home page's third "
                "column of contacts is not read; on a news page the banner heading above the memo's title, the program "
                "name 'Adult and Community Learning Services (ACLS)', is not read).")
    return None

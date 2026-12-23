"""District of Columbia: the Title II (AEFLA) items of the District's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), the
pages of the Office of the State Superintendent of Education on osse.dc.gov (read here) and its PDFs (the shared PDF reader). The D.C. Code (code.dccouncil.gov)
prints "Please do not scrape. Instead, bulk download the HTML or XML.", so no page of it is requested: the code section is read from the Council's bulk XML
(one file per section, pinned to a commit) by the shared `src/open_law_xml.py`, by the owner's ruling of 2026-12-16 (docs/spec.md, Corpus rules 15). Hooks are described in src/states/__init__.py. The notes are docs/research/district-of-columbia-adult-education-and-sources.md."""
from __future__ import annotations

import re
from urllib.parse import urlsplit

from src import dol_portal
from src import open_law_xml as olx
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "dc-node"
OSSE = "osse.dc.gov"
TAIL = ("Related Content:", "Related Services:", "Attachment(s):")
LICENCE = ("The District's Terms and Conditions of Use (https://dc.gov/page/terms-and-conditions-use) license the content of its sites under a Creative Commons "
           "Attribution 3.0 License, except third-party content and content otherwise noted.")


# ---- the Council's bulk XML: one file per section of the Code ------------------------------------------------
# `code_xml_to_text` and `_check_statute` below are adapted from OregonAI/states-career-technical-education `src/states/district-of-columbia.py` on branch
# feat/official-bulk-copies at e71e4d0 (see src/COPIED.md).

_SECTION_HEAD = re.compile(r"^§ (\d+)[–-](\d+(?:\.\d+)?)\.")
_CITED_SECTION = re.compile(r"D\.C\. (?:Official )?Code § (\d+-\d+(?:\.\d+)?)")
_PINNED = re.compile(r"https://raw\.githubusercontent\.com/DCCouncil/law-xml-codified/([0-9a-f]{40})/"
                     r"(us/dc/council/code/titles/(\d+)/sections/(\d+-\d+(?:\.\d+)?)\.xml)")
_BRANCHES = {"16f4863fb21ba899769dd630c2f2c3747a599c16": "publication/2026-05-23.2026-12-15"}
# The words the Council's site prints in its footer, as corpus 1 recorded them when it read the site on 2026-12-04 (this corpus has not read the site).
_SITE_NOTICE = ("The codes and laws on this website are in the public domain. Please do not scrape. Instead, bulk download the "
                "HTML or XML.")


def code_xml_to_text(raw: bytes, slice_: dict | None = None) -> str:
    """The section's heading (`§ <number>. <heading>`), its paragraphs (one line each, the numbering joined to its text,
    `src/open_law_xml.py`) and the credit line: the History annotations the file shows, in parentheses and joined by
    semicolons, as the Law Library's page printed them. The editors' annotations (section references, effect of
    amendments, emergency and temporary legislation and the like) are not read.
    A slice (a paragraph or subsection of a long section) is the heading and the printed paragraphs from the first
    line that begins with `section_start` to the line before the first one after it that begins with
    `section_end_before`; the credit line belongs to the whole section and is left out of a slice."""
    sec = olx.read_section(raw, olx.sole_number(raw))
    heading = f"§ {sec.number}. {sec.heading}"
    paragraphs = sec.lines
    if any(a.kind != "History" for a in sec.annotations):
        raise ValueError("a section file carries an annotation the reader shows that is not History: no ruling for it")
    credit = "(" + "; ".join(a.text for a in sec.annotations) + ")" if sec.annotations else ""
    if slice_:
        starts = [i for i, l in enumerate(paragraphs) if _squash(l).startswith(_squash(slice_["section_start"]))]
        if not starts:
            raise ValueError(f"section_start {slice_['section_start']!r} is not printed in the section")
        ends = [i for i, l in enumerate(paragraphs) if i > starts[0]
                and _squash(l).startswith(_squash(slice_["section_end_before"]))]
        if not ends:
            raise ValueError(f"section_end_before {slice_['section_end_before']!r} is not printed after the section "
                             f"start {slice_['section_start']!r}")
        return "\n".join([heading] + paragraphs[starts[0]:ends[0]]) + "\n"
    return "\n".join([heading] + paragraphs + ([credit] if credit else [])) + "\n"


def _check_statute(src, text, what_is):
    """The heading is the section the entry cites (`§ 38-2612.` is § 38-2612 and not § 38-2612.01), and the file's address
    in the repository is that section's."""
    m = _CITED_SECTION.match(src["citation"])
    first = text.splitlines()[0] if text.strip() else ""
    printed = _SECTION_HEAD.match(first)
    if (not m or not printed or f"{printed.group(1)}-{printed.group(2)}" != m.group(1)
            or not (src.get("url") or "").endswith(f"/titles/{printed.group(1)}/sections/{m.group(1)}.xml")):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its heading is {first[:60]!r} "
                         f"and its address {src.get('url')!r}")
    return False                  # the shared check then needs the title or identity_text in the text


def _code_notes(src) -> str:
    m = _PINNED.fullmatch(src.get("url") or "")
    if not m or m.group(1) not in _BRANCHES:
        raise ValueError(f"{src['id']}: the url is not a file pinned to a commit of the Council's repository that the curator "
                         f"note knows: {src.get('url')!r}")
    commit, path, _, number = m.groups()
    read = (f"Text read from the Council's XML of the section in the repository github.com/DCCouncil/law-xml-codified, the file {path} "
            f"at commit {commit} (the repository's branch {_BRANCHES[commit]}), which is this document's source_url. Read with the Open Law "
            "XML reader (src/open_law_xml.py): the section heading, one line per paragraph, with the numbering joined to its text as the "
            "file has it (whitespace squashed)")
    credit = ("The credit line is the file's History annotations that the page showed (those the file does not mark display=\"false\"), "
              "in parentheses and joined by semicolons; the section sign, the parentheses and the semicolons are the Law Library page's way of "
              "printing them and are not in the file. An amendment the file records only as the attributes of an empty History annotation is "
              "written from them as the file has them (the words, then the date, the law and the section), and the volume and page of its "
              "D.C. Register cite, which the file does not hold, are not supplied. ")
    unwritten = src.get("unwritten_history") or []
    if unwritten:
        credit += ("The file has " + ("one more History annotation" if len(unwritten) == 1 else f"{len(unwritten)} more History annotations")
                   + " that is empty and has no prefix, which the reader cannot write, so " + ("it is" if len(unwritten) == 1 else "they are")
                   + " not in the credit line: " + "; ".join(unwritten) + ". ")
    left_out = ("The editors' annotations the file holds after the credit (Section References, Effect of Amendments, Emergency Legislation, "
                "Temporary Legislation and the like) are not read.")
    if src.get("slice"):
        sl = src["slice"]
        body = (f"{read}, here only the heading and the printed lines from the first printed paragraph beginning "
                f"'{sl['section_start']}' to the line before the first beginning '{sl['section_end_before']}'. The credit line, which belongs to "
                f"the whole section, is left out. {left_out}")
    else:
        body = f"{read}, and the credit line (the session-law history in parentheses) that follows the text. {credit}{left_out}"
    return (f"{body} The Law Library's official page for the section is https://code.dccouncil.gov/us/dc/council/code/sections/{number} "
            "(not requested: the site asks not to be scraped and points to the bulk download; the address is given as text for a reader "
            f"to open). The site prints, as corpus 1 recorded it on reading the site on 2026-12-04 (this corpus has not read it): '{_SITE_NOTICE}' "
            "The repository holds no licence file at this commit; the notice above is the Council's statement.")


def osse_page_to_text(raw: bytes) -> str:
    """A page of osse.dc.gov: the page's title (the `h1` with the id `page-title`), then the lines of its `article`, one line per paragraph, list item and
    heading by the shared tree reader, up to the first line of the links the page ends with (`Related Content:`, `Related Services:` or `Attachment(s):`).
    The District's menus, the agency's navigation and its footer sit outside the article and are not read."""
    tree = parse(raw)
    title = find(tree, lambda n: n.tag == "h1" and n.attrs.get("id") == "page-title")
    if title is None or not title.text().strip():
        raise ValueError("the page has no title (an h1 with the id page-title): not a page of osse.dc.gov, or its layout changed")
    article = find(tree, lambda n: n.tag == "article")
    if article is None:
        raise ValueError("the page has no article: not a page of osse.dc.gov, or its layout changed")
    lines = render(article)
    end = next((i for i, l in enumerate(lines) if l.startswith(TAIL)), len(lines))
    body = lines[:end]
    if not body:
        raise ValueError("the page's article is empty")
    return "\n".join([" ".join(title.text().split()), *body]) + "\n"


def _is_osse_page(src) -> bool:
    return (src.get("format") or "html") == "html" and urlsplit(src.get("url") or "").hostname == OSSE


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "xml" and doc_type == "statute":
        return code_xml_to_text(raw, slice_)
    if fmt == "html" and host == OSSE and not slice_:
        return osse_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "statute" and (src.get("format") or "html") == "xml":
        return _check_statute(src, text, what_is)
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if _is_osse_page(src):
        # a page is the cited one when its title (the first line) is the seed title; a page that only mentions the title is not
        if _squash(text.split("\n", 1)[0]) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: its title is {text.split(chr(10), 1)[0][:80]!r}, not {src['title']!r}")
        return True
    return False


def effective_date(text, doc_type):
    """A plan item prints no effective date; every other source is read by the shared label reader (`Effective Date`, `Effective:`)."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def extra_notes(src, fmt, text, eff, version):
    note = t2.bundle_note(src)
    if fmt == "pdf" and urlsplit(src.get("url") or "").hostname == OSSE:
        note += " File served from osse.dc.gov. " + LICENCE
    return note


def notes(src, fmt, text):
    if fmt == "xml" and src["doc_type"] == "statute":
        return _code_notes(src)
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html":
        return ("Text taken from the page on osse.dc.gov: the page's title, then every paragraph, list item and heading of the page's article, one line each, "
                "up to the links the page ends with (the lines that begin `Related Content:`, `Related Services:` or `Attachment(s):`). The District's menus, "
                "the agency's navigation and its footer sit outside the article and are not read. The host obscures e-mail addresses in the page's bytes, so "
                "they read `[email protected]` here. " + LICENCE)
    return None

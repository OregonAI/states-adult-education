"""South Carolina: the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared `src/title_ii_plan.py`), Title 59 chapter 43 of the Code of Laws
and Regulations 43-237.1 and 43-259 of the State Board of Education, all from the General Assembly's site (www.scstatehouse.gov). That site's disclaimer page prints "This information
is intended for personal, not commercial, uses."; by the owner's ruling of 2026-12-15 (docs/spec.md, Corpus rules 15) statutes and rules are held and each document's curator notes print
the sentence and name the page. The Department of Education's site (ed.sc.gov, adulted.ed.sc.gov) prints a user agreement that forbids copying its materials; that is not decided, and
the seed list stubs its instruments with the printed words. The regulations are cut from the chapter's one PDF, as corpus 1's South Carolina module cuts them (written for this corpus).
Hooks are described in src/states/__init__.py. The notes are docs/research/south-carolina-adult-education-and-sources.md."""
from __future__ import annotations

import datetime
import re
import urllib.parse

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import perkins_pdf
from src import title_ii_plan as t2
from src.ingest_common import _MONTHS, _squash
from src.states import UNHANDLED

MARKER = "sc-node"
LEGISLATURE_HOST = "www.scstatehouse.gov"
_SECTION = re.compile(r"^SECTION (\d+-\d+-[\d.]+)\.")


def _statute_lines(raw: bytes) -> list[str]:
    """The page's `contentsection` block, one line per paragraph: the Title and chapter headings, then each section (`SECTION 59-43-10. Title`, its paragraphs, HISTORY and any
    Effect of Amendment note). The menus, the footer and the scripts around it are not the law."""
    block = hr.find(hr.parse(raw), lambda n: n.attrs.get("id") == "contentsection")
    if block is None:
        raise ValueError("South Carolina Code page has no content block: the page layout changed or it is not a Code of Laws page")
    lines = hr.render(block)
    if not any(_SECTION.match(l) for l in lines):
        raise ValueError("South Carolina Code page has no section heading: the page layout changed or it is not a chapter page")
    return lines


def statute_to_text(raw: bytes) -> str:
    return "\n".join(_statute_lines(raw)) + "\n"


_REGS_IDENTITY = "CHAPTER 43 State Board of Education"


def regulation_slice_to_text(raw: bytes, slice_: dict) -> str:
    """The printed lines of the chapter PDF (`pdftotext -layout`, pages joined) from the line or lines `section_start` names to the line before the ones `section_end_before`
    names. A marker is whole printed lines (spacing, case and dash style ignored), so a contents row or a mention inside other text is not a heading. A page with no text layer
    is refused, as is a first page that does not print the chapter's title: the text must be the instrument the entry cites. Page furniture and line breaks stay as the PDF prints them."""
    pages = perkins_pdf.layout_pages(raw)
    empty = [n for n, page in enumerate(pages, 1) if not page.split()]
    if empty:
        raise ValueError(f"PDF page(s) {empty} have no text layer (a scan): needs OCR, or make the entry a stub")
    if _squash(_REGS_IDENTITY) not in _squash(" ".join(pages[0].split())):
        raise ValueError(f"PDF is not the State Board of Education regulations (Chapter 43): its first page does not print {_REGS_IDENTITY!r}")
    lines = [line.rstrip() for line in "\n".join(pages).split("\n")]
    a, b = perkins_pdf.cut_lines(lines, slice_)
    return "\n".join(lines[a:b]).rstrip("\n") + "\n"


def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == LEGISLATURE_HOST and doc_type == "statute" and not slice_:
        return statute_to_text(raw)
    if fmt == "pdf" and host == LEGISLATURE_HOST and doc_type == "rule" and slice_:
        return regulation_slice_to_text(raw, slice_)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


_CHAPTER_CITE = re.compile(r"S\.C\. Code Ann\. Title (\d+), Chapter (\d+)\b")
_RULE_CITE = re.compile(r"S\.C\. Code Regs\. (\d+-\d+(?:\.\d+)?)\b")
_RULE_HEAD = re.compile(r"^\s*(\d+)[–-](\d+(?:\.\d+)?)\.\s+\S")


def _check_statute(src, text, what_is):
    """A chapter page prints `CHAPTER n` and only sections numbered `title-n-`."""
    m = _CHAPTER_CITE.match(src["citation"])
    if not m:
        raise ValueError(f"{src['id']}: cannot check {what_is} against the citation {src['citation']!r}: not a chapter form this state's hook knows")
    prefix = f"{m.group(1)}-{m.group(2)}-"
    heads = [h.group(1) for l in text.splitlines() if (h := _SECTION.match(l))]
    if not (f"CHAPTER {m.group(2)}" in text.splitlines() and heads and all(h.startswith(prefix) for h in heads)):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: it prints sections {heads[:1]}..{heads[-1:]} ({len(heads)} headings)")


def _check_rule(src, text, what_is):
    """A regulation is the cut that prints that one heading (`43-259.`, printed with an en dash)."""
    m = _RULE_CITE.match(src["citation"])
    if not m:
        raise ValueError(f"{src['id']}: cannot check {what_is} against the citation {src['citation']!r}: not a rule form this state's hook knows")
    heads = [f"{h.group(1)}-{h.group(2)}" for l in text.splitlines() if (h := _RULE_HEAD.match(l))]
    if heads != [m.group(1)]:
        raise ValueError(f"{src['id']}: {what_is} is not S.C. Code Regs. {m.group(1)}: it prints rules {heads[:1]}..{heads[-1:]} ({len(heads)} headings)")


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute":
        _check_statute(src, text, what_is)
        return True
    if src["doc_type"] == "rule" and (src.get("format") or "html") == "pdf":
        _check_rule(src, text, what_is)
        return True
    return False


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def effective_date(text, doc_type):
    """A regulation's HISTORY note ends `eff June 26, 2015.`: the last such date after the last `HISTORY:`. A statute gets none (a chapter's `eff` dates belong to its amending acts)."""
    if doc_type == "rule":
        note = text[text.rfind("HISTORY:"):] if "HISTORY:" in text else ""
        dates = re.findall(rf"\beff\.?\s+({_MONTHS})\s+(\d{{1,2}}),\s+(\d{{4}})", " ".join(note.split()))
        if not dates:
            return None
        mon, day, year = dates[-1]
        return datetime.date(int(year), _MONTHS.split("|").index(mon) + 1, int(day)).isoformat()
    if doc_type == "statute":
        return None
    return UNHANDLED


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "html" and src["doc_type"] == "statute":
        return ("Text taken from the page's content block (the Title and chapter headings and the sections under them); the General Assembly's menus, footer and scripts around it are not read. "
                "One line per paragraph or heading; markup and spacing are removed. HISTORY lines and Effect of Amendment notes are printed under their sections and are kept.")
    return None


def _legislature_notice(src, fmt):
    """Owner ruling 2026-12-15: statutes and rules are held and the state's notice is printed on the document. The Legislature's disclaimer page (read 2026-12-15) prints the sentence;
    the held code page only links that page ('Disclaimer' in its footer) and the regulations PDF prints nothing of it. Only the Legislature's own site: the Department of Education's
    documents (ed.sc.gov) are not decided and get no sentence."""
    if urllib.parse.urlsplit(src.get("url") or "").hostname != LEGISLATURE_HOST:
        return ""
    own = "its footer links the disclaimer page and the page does not print the sentence" if fmt == "html" else "the PDF does not print the sentence"
    return (" The Legislature's disclaimer page (https://www.scstatehouse.gov/disclaimer.php, read 2026-12-15) prints: "
            f"'This information is intended for personal, not commercial, uses.' In this document's source, {own}.")


def extra_notes(src, fmt, text, eff, version):
    """For a slice: the two printed markers it was cut between, and that what is outside them is not part of the document. For the Legislature's documents: its disclaimer sentence."""
    out = t2.bundle_note(src)
    if sl := src.get("slice"):
        end = f"the line before {sl['section_end_before']!r}"
        out += f" Cut from the first line that begins {sl['section_start']!r} to {end}; the rest of the file at the source url is not part of this document."
    return out + _legislature_notice(src, fmt)

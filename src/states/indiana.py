# Adapted from OregonAI/states-career-technical-education src/states/indiana.py at a4bc969 (the Indiana Code title-file reader, the statute identity check and the printed memo dates); what changed and why: docs/research/indiana-adult-education-and-sources.md
"""Indiana: Indiana Code title files (iga.in.gov/ic/2026/Title_<n>.html) cut into sections, pages of the Department of Workforce
Development's site (www.in.gov/dwd), DWD policy memos and guidance (PDF, Word and Excel: the shared readers in `ingest_common` and
the toolkit), and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by the shared
`src/title_ii_plan.py`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "in-node"

# ---- Indiana Code: one title per file, headings and paragraphs in source order ------------------

_HEADING = re.compile(r'<div class="(section|chapter|article|title)" id="([^"]+)"[^>]*>(.*?)<div style="clear: both;"></div></div>',
                      re.S)
_PARAGRAPH = re.compile(r"<p[^>]*>(.*?)</p>", re.S)
_BLOCK = re.compile(_HEADING.pattern + "|" + _PARAGRAPH.pattern, re.S)
_SPAN = re.compile(r'<span id="(ic_number|shortdescription)"[^>]*>(.*?)</span>', re.S)


def _blocks(raw: bytes) -> list[tuple[str, str, str]]:
    """(kind, id, line) of every heading and paragraph of a title file, in order. The contents lists the file
    prints under each article and chapter are neither (they repeat the headings), and are not read. A kind is
    section, chapter, article, title or `p`; a heading's line is `IC <number> <title>`."""
    page = hr.decode(raw)
    page = page[page.lower().find("<body"):]
    out = []
    for m in _BLOCK.finditer(page):
        if m.group(1):
            parts = {k: hr.line(v) for k, v in _SPAN.findall(m.group(3))}
            out.append((m.group(1), m.group(2), f"{parts.get('ic_number', '')} {parts.get('shortdescription', '')}".strip()))
        elif line := hr.line(m.group(4)):
            out.append(("p", "", line))
    return out


def statute_html_to_text(raw: bytes, slice_: dict | None) -> str:
    """The sections from `section_start` to the line before `section_end_before` (printed section numbers: the
    file prints each section under a heading `IC <number> <title>`, and a section amended twice in one session
    under two headings with the same number). The slice ends at the first chapter or article heading after its
    start if that comes before `section_end_before`: a repealed chapter or the next chapter's heading is not part of it. A whole title is never a document."""
    if not slice_:
        raise ValueError("an Indiana Code title file is 8 MB of every chapter: a seed entry must slice it "
                         "(section_start, section_end_before)")
    blocks = _blocks(raw)
    start, end = slice_["section_start"], slice_["section_end_before"]
    first = [i for i, (kind, ident, _) in enumerate(blocks) if kind == "section" and ident == start]
    if len(first) != 1:
        raise ValueError(f"section {start} is printed {len(first)} times as a heading in the title file "
                         f"(the layout changed, the section was renumbered, or the slice is wrong)")
    stop = next((i for i, (kind, ident, _) in enumerate(blocks) if i > first[0] and kind == "section" and ident == end), None)
    if stop is None:
        raise ValueError(f"heading {end} does not follow section {start} in the title file: the slice would be a guess")
    taken = blocks[first[0]:stop]
    for i, (kind, _, _) in enumerate(taken[1:], 1):
        if kind in ("chapter", "article", "title"):          # a chapter's end: what follows (a repealed chapter's
            taken = taken[:i]                                # heading and note, the next chapter's heading) is not its text
            break
    lines: list[str] = []
    for kind, _, line in taken:
        if kind != "p" and lines:
            lines.append("")
        lines.append(line)
    return "\n".join(lines) + "\n"


# ---- a page of the DWD site -------------------------------------------------------------------------

def dwd_page_to_text(raw: bytes) -> str:
    """A page of www.in.gov/dwd: the `h1` and the content of the `article` inside `<main>`; the menus, header, footer and the
    'Ask DWD' overlay are around it. Images print as `[Image: <alt text>]`, as the reader writes an image's alternative text."""
    root = hr.parse(raw)
    main = hr.find(root, lambda n: n.tag == "main")
    art = hr.find(main, lambda n: n.tag == "article") if main is not None else None
    if art is None or hr.find(art, lambda n: n.tag == "h1") is None:
        raise ValueError("Indiana DWD page has no main article with a heading: the page layout changed or it is not a DWD page")
    return "\n".join(hr.render(art, skip=lambda n: n.tag in ("meta", "hr", "script", "style", "noscript") or
                                (n.tag == "span" and bool({"visually-hidden", "sr-only"} & n.classes)))) + "\n"


_NUM = r"\d+(?:\.\d+)?"
_CHAPTER = re.compile(rf"IC ({_NUM}-{_NUM}-{_NUM})")
_SECTION = re.compile(rf"IC ({_NUM}-{_NUM}-{_NUM}-{_NUM})")
_RANGE = re.compile(rf"IC ({_NUM}-{_NUM}-{_NUM}-{_NUM}) to IC ({_NUM}-{_NUM}-{_NUM}-{_NUM})")
_SECTION_HEADING = re.compile(rf"IC ({_NUM}-{_NUM}-{_NUM}-{_NUM}) (.*)")


def _section_headings(text: str) -> list[tuple[str, str]]:
    """(number, title) of each section the text prints: the first line of each blank-line separated group."""
    return [m.groups() for g in text.split("\n\n") if (m := _SECTION_HEADING.match(g.split("\n", 1)[0]))]


def _check_statute(src, text, what_is):
    """The slice is the cited provision: a chapter citation (`IC 20-37-3`) when every section it prints is in that
    chapter, a section (`IC 20-34-3-19`) when it prints only that section (twice if the file prints two versions), a range
    (`IC 20-19-2-17 to IC 20-19-2-19`) when it opens on the first and ends on the last section. A slice of nothing but
    repealed or expired sections is not in force."""
    cite = src["citation"]
    heads = _section_headings(text)
    nums = [n for n, _ in heads]
    wrong = f"{src['id']}: {what_is} is not {cite}"
    if (m := _RANGE.fullmatch(cite)):
        first, last = m.groups()
        ok = bool(nums) and nums[0] == first and nums[-1] == last
    elif _SECTION.fullmatch(cite):
        ok = bool(nums) and set(nums) == {_SECTION.fullmatch(cite).group(1)}
    elif _CHAPTER.fullmatch(cite):
        chapter = _CHAPTER.fullmatch(cite).group(1)
        ok = bool(nums) and all(n.startswith(chapter + "-") for n in nums) and \
            (src.get("slice") or {}).get("section_start", "").startswith(chapter + "-")
    else:
        raise ValueError(f"{wrong}: its citation is not an Indiana Code chapter, section or range of sections")
    if not ok:
        raise ValueError(f"{wrong}: it prints sections {', '.join(nums[:3]) or 'none'}"
                         f"{' ...' if len(nums) > 3 else ''} (last {nums[-1] if nums else None})")
    if all(title in ("Repealed", "Expired") for _, title in heads):
        raise ValueError(f"{wrong}: every section it prints is repealed or expired, so it is not in force")
    return False                       # the shared check then finds the seed entry's identity_text in the text


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "statute":
        return statute_html_to_text(raw, slice_)
    if fmt == "html" and doc_type in ("policy", "procedure"):
        return dwd_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading; a statute slice is the cited
    provision; a DWD page is the cited page when it opens on its title."""
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and (src.get("format") or "html") == "html":
        return _check_statute(src, text, what_is)
    if src.get("format", "html") == "html" and src["doc_type"] in ("policy", "procedure"):
        first = text.splitlines()[0] if text.strip() else ""
        want = src.get("identity_text") or src["title"]
        if _squash(first) != _squash(want):
            raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {first[:60]!r}, not {want!r}")
        return True
    return False


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute" and fmt == "html":
        sl = src["slice"]
        out = (f"The source serves the whole of an Indiana Code title as one page; this document is {src['citation']}, the sections from the "
               f"heading of section {sl['section_start']} to the section before {sl['section_end_before']}, as the file prints "
               "them: heading, text, history line and any Note lines. HTML paragraphs unwrapped to one line per source "
               "paragraph, with a blank line before each section heading; markup, the contents list the file prints under "
               "each chapter, spacing paragraphs and non-breaking spaces removed.")
        numbers = [n for n, _ in _section_headings(text)]
        if len(numbers) != len(set(numbers)):
            out += (" The file prints at least one section twice, as two versions with a Note line each (one in force "
                    "until a later date, or amended by two acts of the same session); both are kept as printed.")
        return out
    if fmt == "html" and src["doc_type"] in ("policy", "procedure"):
        return ("Text taken from the page's main article only: its heading, paragraphs, lists, tables and image descriptions "
                "(an image is written as `[Image: <its alternative text>]`); the site's menus, header, footer and the 'Ask DWD' overlay are "
                "not read. Links are read as their text: their targets are not kept.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def effective_date(text, doc_type):
    """No DWD policy, guidance file or statute file prints an effective date in a label this reader can take: a date in
    a memo's header is the memo's date, which `source_version` keeps as printed. A plan item has none."""
    return None if doc_type in ("policy", "procedure", "statute", "title_ii_plan") else UNHANDLED


_HEADER_DATE = re.compile(r"^\s*(Date\s*:\s+\S.*?)\s*$", flags=re.M)


def source_version(text, doc_type, fmt):
    """A plan item is its cycle. A DWD memo prints `Date: <date>` in its header block: the date it prints about itself,
    as printed (whitespace collapsed; not an effective date). Only the first 15 lines are read, so a date in the body is not
    taken for it."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if fmt == "pdf" and (m := _HEADER_DATE.search("\n".join(text.splitlines()[:15]))):
        return " ".join(m.group(1).split())
    return None

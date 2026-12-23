# Adapted from OregonAI/states-career-technical-education src/states/washington.py at a4bc969 (the Legislature's RCW and WAC reader, the SBCTC policy reader, the identity checks and printed dates); what changed and why: docs/research/washington-adult-education-and-sources.md
"""Washington: the Legislature's RCW and WAC chapter pages (`full=true`), the SBCTC Policy Manual chapter pages, the SBCTC Basic
Education for Adults handbook pages, and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (read by
the shared `src/title_ii_plan.py`), with the identity checks and printed dates for each. PDFs are the shared reader's
(`ingest_common`), Word files the toolkit's (`corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import datetime
import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "wa-node"

# ---- every page is read by the shared HTML reader ------------------------------------------------

def _lines(fragment: str, markers: bool = True) -> list[str]:
    """HTML to lines, read by the shared reader (`html_reader`): one line per block element or <br>, a list item opening
    with the marker the page prints for it (`- `, `1. `, `a. `; none when `markers` is false), a table row one line with
    its cells joined by ' | ' (an empty first cell leaves its pipe, `| b`, as in every other state). Links
    keep their text and lose their address."""
    return hr.render(hr.parse_text(fragment), marker=(lambda lst, text: text) if markers else (lambda lst, text: ""))


def _inline(fragment: str) -> str:
    return " ".join(_lines(fragment, markers=False))


# ---- the Legislature's RCW and WAC chapter pages -------------------------------------------------

CHAPTER_END = "Legislative questions or comments"       # what the page prints after the last section of a chapter

_REGION_START = "ContentPlaceHolder1_dlSectionContent"
_ANCHOR = re.compile(r"<a name='([^']+)' ></a>")
_H3 = re.compile(r"<h3[^>]*>(.*?)</h3>", flags=re.S | re.I)
_LAST_UPDATE = re.compile(r"Last update:\s*(\d{1,2}/\d{1,2}/\d{2,4})")


def _sections(page: str) -> list[dict]:
    """The page's section region as [{number, caption, group, body}]: `group` is the lines a rule chapter prints
    between sections (a part heading such as `ENROLLMENT`) that precede this section, `body` the lines after the
    caption (paragraphs, the history note in brackets and any NOTES). The contents list at the top of the page
    repeats the numbers and captions and is not read."""
    start = page.find(_REGION_START)
    if start < 0:
        raise ValueError("chapter page has no section region: the page layout changed")
    ends = [i for i in (page.find("block-dark-green", start), page.find("<footer", start)) if i >= 0]
    region = page[start:min(ends) if ends else len(page)]
    marks = list(_ANCHOR.finditer(region))
    out = []
    for n, m in enumerate(marks):
        chunk = region[m.end():marks[n + 1].start() if n + 1 < len(marks) else len(region)]
        heads = list(_H3.finditer(chunk))
        if len(heads) < 2:
            raise ValueError(f"section {m.group(1)} has no number and caption headings: the page layout changed")
        out.append({"number": m.group(1), "caption": _inline(heads[1].group(1)),
                    "group": _lines(chunk[:heads[0].start()]), "body": _lines(chunk[heads[1].end():])})
    return out


def _section_lines(sec: dict, with_group: bool) -> list[str]:
    return (sec["group"] if with_group else []) + [f"{sec['number']} {sec['caption']}".rstrip()] + sec["body"]


_SECTION_PAGE = "id='contentWrapper' class='section-page'>"
_SECTION_PAGE_END = "ContentPlaceHolder1_pnlExpanded"


def _section_page(page: str) -> dict:
    """The one section of a section page (`default.aspx?cite=28A.630.145`): the number in the `h1` (`RCW  28A.630.145`),
    the caption in the `h2` (with its `(Expires ...)` span), the body in the `contentWrapper` region."""
    start = page.find(_SECTION_PAGE)
    end = page.find(_SECTION_PAGE_END, start)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S | re.I)
    h2 = re.search(r"<h2[^>]*>(.*?)</h2>", page[h1.end():start], flags=re.S | re.I) if h1 and start >= 0 else None
    number = re.search(rf"RCW\s+({_NUM})\s*$", _inline(h1.group(1))) if h1 else None
    if end < 0 or not h2 or not number:
        raise ValueError("section page has no number, caption and text regions: the page layout changed")
    return {"number": number.group(1), "caption": _inline(h2.group(1)), "group": [],
            "body": _lines(page[start + len(_SECTION_PAGE):end])}


def legislature_html_to_text(raw: bytes, slice_: dict | None = None) -> str:
    """A whole chapter (`Chapter N RCW — CAPTION`, then `Last update: ...` where the page prints it, then every
    section), or the sections of a slice: from the heading of `section_start` to the section before `section_end_before`
    (a printed section number, or the text the page prints after the chapter for the last section)."""
    page = hr.decode(raw)
    if not slice_ and _SECTION_PAGE in page and _REGION_START not in page:
        return "\n".join(_section_lines(_section_page(page), False)) + "\n"
    secs = _sections(page)
    if slice_:
        start, end = slice_["section_start"], slice_["section_end_before"]
        first = [i for i, s in enumerate(secs) if s["number"] == start]
        if len(first) != 1:
            raise ValueError(f"section {start} is printed {len(first)} times in the chapter page "
                             f"(the layout changed, the section was renumbered, or the slice is wrong)")
        if end == CHAPTER_END:
            stop = len(secs)
        else:
            stop = next((i for i, s in enumerate(secs) if s["number"] == end and i > first[0]), None)
            if stop is None:
                raise ValueError(f"heading {end} does not follow section {start} in the chapter page: "
                                 f"the slice would be a guess")
        chosen = secs[first[0]:stop]
        blocks = [_section_lines(s, with_group=n > 0) for n, s in enumerate(chosen)]
        return "\n\n".join("\n".join(b) for b in blocks) + "\n"
    head_end = page.find(_REGION_START)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S | re.I)
    h2 = re.search(r"<h2[^>]*>(.*?)</h2>", page[h1.end():head_end], flags=re.S | re.I) if h1 else None
    if not h1 or not h2:
        raise ValueError("chapter page has no chapter heading: the page layout changed")
    lines = [f"{_inline(h1.group(1))} — {_inline(h2.group(1))}"]
    if m := _LAST_UPDATE.search(_inline(page[h1.end():head_end])):
        lines.append(f"Last update: {m.group(1)}")
    body = "\n\n".join("\n".join(_section_lines(s, True)) for s in secs)
    return "\n".join(lines) + "\n\n" + body + "\n"


# ---- the SBCTC Policy Manual: one page per chapter, one accordion item per policy -------------------

_ACCORDION = '<div class="accordion my-4"'


def sbctc_policy_to_text(raw: bytes, slice_: dict) -> str:
    """The text of the chapter page's policy accordion (the headings, paragraphs, lists and the policy history
    tables), cut from the line of the `section_start` heading to the line before the `section_end_before` heading.
    The page's navigation, search form and print button sit outside the accordion and are not read. Each marker
    is a whole line (`4.40 Professional-Technical Programs`) that must be printed exactly once."""
    page = hr.decode(raw)
    start = page.find(_ACCORDION)
    if start < 0:
        raise ValueError("policy page has no accordion of policies: the page layout changed")
    end = page.find("</main>", start)
    lines = _lines(page[start:end if end >= 0 else len(page)])
    first = [i for i, l in enumerate(lines) if l == slice_["section_start"]]
    if len(first) != 1:
        raise ValueError(f"heading {slice_['section_start']!r} is printed {len(first)} times in the policy page "
                         f"(the layout changed, the policy was renumbered, or the slice is wrong)")
    stop = next((i for i, l in enumerate(lines) if l == slice_["section_end_before"] and i > first[0]), None)
    if stop is None:
        raise ValueError(f"heading {slice_['section_end_before']!r} does not follow {slice_['section_start']!r} in the "
                         f"policy page: the slice would be a guess")
    return "\n".join(lines[first[0]:stop]) + "\n"



# ---- identity: is this the cited chapter or section? ----------------------------------------------

_NUM = r"\d{1,3}[A-Z]?\.\d{1,3}[A-Z]?\.\d{3}[A-Z]?|\d{1,3}[A-Z]?-\d{1,3}[A-Z]?-\d{3,4}[A-Z]?"       # RCW 28A.700.010, WAC 392-121-138
_CHAPTER_CITE = re.compile(r"(RCW|WAC) chapter (\d{1,3}[A-Z]?\.\d{1,3}[A-Z]?|\d{1,3}[A-Z]?-\d{1,3}[A-Z]?)")
_SECTION_CITE = re.compile(rf"(RCW|WAC) ({_NUM})(?: to ({_NUM}))?")
_HEADING = re.compile(rf"^({_NUM}) ?(.*)$")
_NOT_IN_FORCE = re.compile(r"^(?:Repealed|Decodified|Recodified|Expired|Reenacted)\b", flags=re.I)


def _headings(lines: list[str]) -> list[tuple[int, str, str]]:
    """(line index, number, caption) of each section heading of a slice: a line that opens on a section number,
    after a blank line, the start, or a part heading in capitals."""
    out = []
    for i, line in enumerate(lines):
        m = _HEADING.match(line)
        if m and (i == 0 or not lines[i - 1].strip() or lines[i - 1].isupper()):
            out.append((i, m.group(1), m.group(2)))
    return out


def _check_leg_chapter(src, text, what_is, chapter):
    first = text.splitlines()[0] if text.strip() else ""
    if (not re.match(rf"Chapter {re.escape(chapter.group(2))} {chapter.group(1)} — ", first)
            or _squash(first) != _squash(src["title"])):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its first line is {first[:70]!r}")
    return True


def _check_leg_slice(src, text, what_is, cite):
    lines = text.splitlines()
    first, last = cite.group(2), cite.group(3) or cite.group(2)
    heads = _headings(lines)
    sl = src.get("slice") or {}
    if not sl and not cite.group(3):          # a section's own page: no slice, the text is that one section
        sl = {"section_start": first}
    if (not lines or sl.get("section_start") != first or not heads or heads[0][:2] != (0, first)
            or heads[-1][1] != last):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: the slice opens on "
                         f"{lines[0].split(' ')[0] if lines else None!r} and its last section is "
                         f"{heads[-1][1] if heads else None!r}")
    caption = heads[0][2]
    if _NOT_IN_FORCE.match(caption):
        raise ValueError(f"{src['id']}: {src['citation']} is printed as repealed or decodified ({caption!r}): not in force")
    if caption and _squash(caption) not in _squash(src["title"]):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its caption {caption!r} "
                         f"is not in the seed title")
    return True


_POLICY_CITE = re.compile(r"SBCTC Policy Manual (\d\.\d\d(?:\.\d\d)?)(?: to (\d\.\d\d(?:\.\d\d)?))?")
_POLICY_TITLE = re.compile(r"(\d\.\d\d(?:\.\d\d)?) ([^;]+)")


def _check_policy(src, text, what_is, cite):
    """The slice opens on the first cited policy's heading, a heading for each policy the seed title names is a line of
    it, and the last cited number is a heading of it."""
    lines = text.splitlines()
    first, last = cite.group(1), cite.group(2) or cite.group(1)
    named = [f"{n} {c.strip()}" for n, c in _POLICY_TITLE.findall(src["title"].partition(": ")[2])]
    if (not lines or not lines[0].startswith(first + " ") or not named
            or not any(l.startswith(last + " ") for l in lines)
            or [h for h in named if _squash(h) not in {_squash(l) for l in lines}]):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: it opens on "
                         f"{lines[0][:60] if lines else None!r} and a heading the seed title names is missing")
    return True


def check_identity(src, text, what_is):
    cite = src["citation"]
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "policy" and (m := _POLICY_CITE.fullmatch(cite)):
        return _check_policy(src, text, what_is, m)
    if src["doc_type"] in ("statute", "rule"):
        if m := _CHAPTER_CITE.fullmatch(cite):
            return _check_leg_chapter(src, text, what_is, m)
        if m := _SECTION_CITE.fullmatch(cite):
            return _check_leg_slice(src, text, what_is, m)
    return False                                  # any other citation: the shared title check


# ---- the SBCTC Basic Education for Adults pages (new in this corpus) ---------------------------------------------------

def sbctc_page_to_text(raw: bytes) -> str:
    """A page of the SBCTC site (www.sbctc.edu): the page's heading (`<h1>`), then its content column (`div.col-lg-8`), read by
    the shared tree reader. The site's navigation, breadcrumb, side menu, search form and footer sit outside both."""
    page = hr.decode(raw)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", page, flags=re.S | re.I)
    start = page.find('<div class="col-lg-8 mb-5">')
    end = page.find("</main>", start)
    if not h1 or start < 0 or end < 0:
        raise ValueError("no content region on the page (its heading, its content column or the end of <main> is missing): "
                         "the layout changed, or this is not a page of the site")
    return "\n".join([hr.line(h1.group(1))] + _lines(page[start:end])) + "\n"




# ---- printed dates ---------------------------------------------------------------------------------

# ---- printed dates ---------------------------------------------------------------------------------

_WSR_ENTRY = re.compile(r"WSR \d{2}-\d{2}-\d{3}")
_EFFECTIVE = re.compile(r"\beffective (\d{1,2})/(\d{1,2})/(\d{2}|\d{4})\b")


def _rule_effective_date(text):
    """A single rule's history note lists its filings newest first (`WSR 20-03-162, § 180-18-010, filed 1/21/20,
    effective 2/21/20.`); the newest entry's `effective` date is the day its current text took effect. An entry that
    prints none gives none (an older entry's date would be the wrong text's). A chapter or a range has no one date."""
    lines = text.splitlines()
    if len([l for l in lines if _HEADING.match(l) and re.match(_NUM, l)]) != 1:
        return None
    history = next((l for l in reversed(lines) if l.startswith("[")), "")
    entries = list(_WSR_ENTRY.finditer(history))
    if not entries:
        return None
    entry = history[entries[0].start():entries[1].start() if len(entries) > 1 else len(history)]
    m = _EFFECTIVE.search(entry)
    if not m:
        return None
    month, day, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
    year = y if y > 99 else (2000 + y if y < 70 else 1900 + y)
    try:
        return datetime.date(year, month, day).isoformat()
    except ValueError:
        return None


def effective_date(text, doc_type):
    if doc_type in ("policy", "title_ii_plan"):
        return None                                # a policy history prints revision dates, a plan node none
    if doc_type == "rule":
        return _rule_effective_date(text)          # never the label reader: rule text says "effective date" in prose
    return UNHANDLED


def source_version(text, doc_type, fmt):
    """A rule chapter page prints `Last update: 1/20/17` in its header, kept as the source prints it (no day is printed, so
    none is an effective date); a Title II node prints its plan cycle."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    lines = text.splitlines()
    if doc_type == "rule" and len(lines) > 1 and lines[1].startswith("Last update: "):
        return lines[1]
    return None


# ---- hooks (see src/states/__init__.py) ----------------------------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt != "html":
        return None
    if host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if host == "app.leg.wa.gov" and doc_type in ("statute", "rule"):
        return legislature_html_to_text(raw, slice_)
    if host == "www.sbctc.edu" and doc_type == "policy" and slice_:
        return sbctc_policy_to_text(raw, slice_)
    if host == "www.sbctc.edu" and doc_type == "procedure" and not slice_:
        return sbctc_page_to_text(raw)
    return None


_LEG_READING = ("HTML paragraphs unwrapped to one line per source paragraph, a table row to one line with its cells joined by ' | '; "
                "markup, spacing, the page's navigation, scripts and footer, and the contents list at the top of the page "
                "(which repeats each section's number and caption, and for a rule chapter lists the sections formerly codified there: "
                "repealed or recodified, not in force) removed. Each section is its number and caption, its text, "
                "its history note in brackets and any notes the page prints under it, with a blank line between sections.")




def notes(src, fmt, text):
    sl = src.get("slice")
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] in ("statute", "rule"):
        if sl and sl["section_end_before"] == CHAPTER_END:
            cut = (f"The source serves the whole chapter as one page; this document is the provision {src['citation']}, from the "
                   f"heading of section {sl['section_start']} to the last section of the chapter. ")
        elif sl:
            cut = (f"The source serves the whole chapter as one page; this document is the provision {src['citation']}, from the "
                   f"heading of section {sl['section_start']} to the line before the heading of section {sl['section_end_before']}. ")
        else:
            cut = (f"The source serves the whole chapter as one page, so this document is the whole chapter, "
                   f"{src['citation']}. ")
        extra = (" The first lines are the chapter heading and, for a rule chapter, the page's `Last update:` line (kept as the "
                 "source version)." if not sl else "")
        if src["doc_type"] == "rule":
            extra = (" A single rule's effective date is the `effective` date of the newest filing in its history note; a range "
                     "of rules or a chapter has none." if sl else extra + " A chapter has no one effective date. The first line "
                     "joins the page's two headings, the chapter number and the chapter title, with ' \u2014 ': the page "
                     "prints no dash, the reader writes it.")
        if sl and src["doc_type"] == "rule":
            extra += (" A part heading in capitals that a rule chapter prints between sections is kept above the section it "
                      "precedes; the one printed before the first section of this document is not part of it.")
        return cut + _LEG_READING + extra
    if src["doc_type"] == "policy":
        return (f"The source serves each chapter of the Policy Manual as one page; this document is the policy text from the "
                f"line '{sl['section_start']}' to the line before '{sl['section_end_before']}', as the page's policy accordion "
                "prints it: headings, paragraphs, lists and the policy history table that follows the policies. One line per "
                "block element or list item (a list item opens with the marker a browser draws for it: `- `, a number or a letter), "
                "a table row on one line with its cells joined by ' | '; links keep their text and "
                "lose their address; the page's navigation, search form and print button are not read. The policy history "
                "table is the page's table for the whole section it ends, so a row can concern a neighbouring policy outside the "
                "slice; it prints revision dates, not an effective date, so none is recorded.")
    if fmt == "html" and src["doc_type"] == "procedure":
        return ("Text taken from the page: its heading (the page's `h1`), then its content column, one line per paragraph, "
                "list item and table row (a table row's cells are joined by ' | '; a list item opens with the marker a browser "
                "draws for it). Links are read as their text: a link's address is not text of the page and is not mirrored. The "
                "site's navigation, breadcrumb, side menu of the handbook's sections, search form and footer are not read.")
    return None


def snapshot(src, fetcher, dest, refetch):
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)



DOCX_ALT_TEXT = frozenset({
    "wa-assessment-policy-2026-27",
    "wa-assessment-policy-user-guide-2026-27",
})

# Word files whose tables carry alt text that the toolkit's reader prints (tests/test_docx_table_alt_text_note.py derives this
# set from the snapshots). The note below goes in each one's conversion notes.
DOCX_ALT_TEXT_NOTE = (" A table's alt text (the caption and the description Word stores with it, which Word does not show on "
                      "the page) is read as the file's own text: the toolkit's reader prints the two run together with no "
                      "space (for example 'Correlation' followed at once by 'This table shows'), in the table's place.")


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src) + (DOCX_ALT_TEXT_NOTE if fmt == "docx" and src["id"] in DOCX_ALT_TEXT else "")

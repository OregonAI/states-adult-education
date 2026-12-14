# Adapted from OregonAI/states-career-technical-education src/states/oregon.py at a4bc969; what changed and why: docs/research/oregon-title-ii-and-sources.md
"""Oregon: ORS chapter pages (a whole chapter, or one section of it), OAR rule and division pages, and the
identity checks and printed dates for both. PDFs are the shared reader's (`ingest_common`), Word files the toolkit's
(`corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py. The ORS paragraph reader and the OAR page
reader are adapted from OregonAI/states-government-it `src/ingest_common.py` and `src/states/oregon.py`."""
from __future__ import annotations

import datetime
import re

from src import dol_portal
from src import html_reader as hr
from src.ingest_common import _squash
from src.states import UNHANDLED


# ---- ORS: the Legislative Counsel's chapter page -------------------------------------------

def ors_html_to_text(raw: bytes) -> str:
    """The Legislative Counsel's ORS chapter page (Word-exported HTML): one source paragraph per <p>, wrapped
    across several HTML lines and indented with &nbsp; runs. Each paragraph becomes one line; empty
    paragraphs (spacing) are dropped. Nothing else is removed."""
    body = hr.decode(raw)
    body = body[body.lower().find("<body"):]
    lines = []
    for p in hr.find_all(hr.parse_text(body), lambda n: n.tag == "p"):      # the shared tree reader (#116)
        line = hr.line(p)
        if line:
            lines.append(line)
    return "\n".join(lines) + "\n"


# The page serves a whole chapter. A document may be one provision: `slice: {section_start, section_end_before}`,
# printed section numbers; the end section is not in it.

_HEADING = re.compile(r"^(\d{1,3}[A-Z]?\.\d{3}[A-Z]?)(?: |$)")


def _body_headings(lines: list[str]) -> list[tuple[int, str]]:
    """(line index, section number) of every heading in the chapter's body. The page prints a contents list
    first, whose entries are `291.034 Title` with nothing after the title; the body prints the same number and
    title, then `.` and the text. A bracketed entry (`291.035 [2014 c.77 ...; renumbered 276A.223 in 2017]`) is
    in the body only, and is a heading too: it ends the section above it."""
    heads = [(i, m.group(1)) for i, line in enumerate(lines) if (m := _HEADING.match(line))]
    return [(i, num) for i, num in heads
            if not any(later.startswith(lines[i] + ".") for later in lines[i + 1:])]


def slice_chapter(text: str, start: str, end_before: str) -> str:
    """The lines from the heading of section `start` to the line before the heading of the first `end_before`
    section after it."""
    lines = text.splitlines()
    heads = _body_headings(lines)
    first = [i for i, num in heads if num == start]
    if len(first) != 1:
        raise ValueError(f"section {start} is printed {len(first)} times as a heading in the chapter page "
                         f"(the layout changed, the section was renumbered, or the slice is wrong)")
    stop = next((i for i, num in heads if num == end_before and i > first[0]), None)
    if stop is None:
        raise ValueError(f"heading {end_before} does not follow section {start} in the chapter page: "
                         f"the slice would be a guess")
    return "\n".join(lines[first[0]:stop]) + "\n"


# ---- OAR: the Secretary of State's rule and division pages ---------------------------------

_BOOKMARK = "Please use this link to bookmark or link to this rule."


def oar_html_to_text(raw: bytes) -> str:
    """The Secretary of State's OAR page, a division or a single rule (`view.action?ruleNumber=`, which redirects
    to viewSingleRule.action). Only the `#content` region is text of the rules: the site navigation, footer and
    scripts around it are not, nor is the line under a single rule that offers a bookmark link. One line per block
    element or <br>; a blank line before each rule of a division."""
    page = hr.decode(raw)
    start = page.find('id="content"')
    end = page.find("sos-footer-wrapper")
    if start < 0 or end < start:
        raise ValueError("OAR page has no #content region: the page layout changed")
    start = page.index(">", start) + 1               # after the opening tag
    end = page.rindex("<", 0, end)                   # before the footer's opening tag
    out: list[str] = []
    for i, segment in enumerate(page[start:end].split("<div class='rule_div'>")):     # each rule of a division starts one
        if i and out:
            out.append("")                          # a blank line before each rule of a division
        for line in hr.render(hr.parse_text(segment)):          # the shared tree reader (#116): scripts and styles are not text
            line = " ".join(line.split())
            if line and line != _BOOKMARK:
                out.append(line)
    return "\n".join(out) + "\n"


_RULE_NUMBER = re.compile(r"OAR (\d{3}-\d{3}-\d{4})")
_DIVISION = re.compile(r"OAR chapter (\d{3}), division (\d{1,3})")


def _check_rule(src, text, what_is):
    """A single rule page prints the rule number on a line of its own, then its title as the next line (the seed
    title is `OAR <number>: <title>`); a division page prints `Chapter N` and `Division N` in its header, and the
    division's title (or `identity_text`) is then checked by the shared title check."""
    lines = text.splitlines()
    single = _RULE_NUMBER.fullmatch(src["citation"])
    if single:
        number = single.group(1)
        title = src["title"].partition(": ")[2]
        at = next((i for i, l in enumerate(lines) if l == number), None)
        if at is None or not title or at + 1 >= len(lines) or _squash(lines[at + 1]) != _squash(title):
            raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its number and title "
                             f"({title!r}) are not printed together")
        return True
    division = _DIVISION.fullmatch(src["citation"])
    if division:
        chapter, number = division.groups()
        if f"Chapter {int(chapter)}" not in lines[:6] or f"Division {int(number)}" not in lines[:6]:
            raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its header is "
                             f"{' / '.join(lines[:4])!r}")
        return False
    raise AssertionError(src["citation"])         # unreachable: check_identity routes only these two forms


_ENTRY_DATE = re.compile(r"\bef\. (\d{1,2})-(\d{1,2})-(\d{2})\b")                 # ODE 50-2016, f. & cert. ef. 11-1-16
_ENTRY_DATE_LONG = re.compile(r"\beffective (\d{1,2})/(\d{1,2})/(\d{4})\b")        # TSPC 19-2023, amend filed 10/23/2023, effective 11/01/2023


def _rule_effective_date(text):
    """A single rule page lists its history newest first under `History:`; the first entry's `ef.` date is the
    date the rule's current text took effect. A division page has one History per rule: no single date."""
    lines = text.splitlines()
    marks = [i for i, l in enumerate(lines) if l == "History:"]
    if len(marks) != 1 or marks[0] + 1 >= len(lines):
        return None
    entry = lines[marks[0] + 1]
    if m := _ENTRY_DATE_LONG.search(entry):
        month, day, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
    elif m := _ENTRY_DATE.search(entry):
        month, day, yy = int(m.group(1)), int(m.group(2)), int(m.group(3))
        year = 2000 + yy if yy < 70 else 1900 + yy
    else:
        return None
    try:
        return datetime.date(year, month, day).isoformat()
    except ValueError:
        return None


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and doc_type == "title_ii_plan" and host == dol_portal.PORTAL_HOST:
        return title_ii_to_text(raw)                  # new in this corpus: the plan portal's Title II nodes
    if fmt == "html" and doc_type == "procedure" and host == "www.oregon.gov":
        return oregon_gov_page_to_text(raw)           # new in this corpus: an agency page on oregon.gov (ODE's GED Option page)
    if fmt == "html" and doc_type == "statute":
        text = ors_html_to_text(raw)
        return slice_chapter(text, slice_["section_start"], slice_["section_end_before"]) if slice_ else text
    if fmt == "html" and doc_type == "rule":
        return oar_html_to_text(raw)
    return None


def effective_date(text, doc_type):
    if doc_type == "title_ii_plan":
        return None                               # a plan node prints no effective date; the plan cycle is its source_version
    if doc_type == "rule":
        return _rule_effective_date(text)          # never the label reader: rule text says "effective date" in prose
    return UNHANDLED


_EDITION = re.compile(r"^(\d{4} EDITION)$", flags=re.M)


def source_version(text, doc_type, fmt):
    """A whole ORS chapter page prints its edition on a line of its own ("2025 EDITION"); a slice starts at its
    section and prints none. A Title II plan node prints its plan cycle in its first line ("Oregon PYs 2026-2027 (Mod) -
    ..."), which is the document's version as the portal prints it (docs/spec.md, Ids and frontmatter)."""
    if doc_type == "statute" and (m := _EDITION.search(text)):
        return m.group(1)
    if doc_type == "title_ii_plan" and (m := _PLAN_CYCLE.match(text.split("\n", 1)[0])):
        return m.group(1)
    return None


_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"]
_OPERATIVE = re.compile(r"\b(?:operative|effective|takes effect)\b[^.\[\]]{0,40}?\b(" + "|".join(_MONTHS)
                        + r")\s+(\d{1,2}),\s+(\d{4})", flags=re.I)
_ORS_CITATION = re.compile(r"ORS (\d{1,3}[A-Z]?\.\d{3}[A-Z]?)(?: to (\d{1,3}[A-Z]?\.\d{3}[A-Z]?))?")
_ORS_CHAPTER = re.compile(r"ORS chapter (\d{1,3}[A-Z]?)")


def _not_yet_operative(text: str, today: datetime.date | None = None) -> list[str]:
    """ISO dates after `today` that the text prints as the day a provision becomes operative or effective."""
    today = today or datetime.date.today()
    out = []
    for mon, day, year in _OPERATIVE.findall(" ".join(text.split())):
        try:
            d = datetime.date(int(year), _MONTHS.index(mon.capitalize()) + 1, int(day))
        except ValueError:
            continue
        if d > today:
            out.append(d.isoformat())
    return out


def _check_statute_slice(src, text, what_is):
    """A slice is the cited provision when it opens on the heading of the first cited section, its last heading is
    the last cited section (bracketed entries for renumbered or repealed sections are not sections), the first
    heading is not a repeal or renumbering entry, and no date after today is printed as the day it becomes
    operative."""
    cite = _ORS_CITATION.fullmatch(src["citation"])
    lines = text.splitlines()
    if not cite or not lines:
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: no usable citation or no text")
    first, last = cite.group(1), cite.group(2) or cite.group(1)
    if lines[0].startswith(first + " ["):
        raise ValueError(f"{src['id']}: {src['citation']} is printed as repealed or renumbered: not in force")
    heads = [(i, n) for i, n in _body_headings(lines) if not re.match(rf"^{re.escape(n)} \[", lines[i])]
    sl = src.get("slice") or {}
    if sl.get("section_start") != first or not lines[0].startswith(first + " ") or not heads or heads[-1][1] != last:
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: the slice opens on "
                         f"{lines[0].split(' ')[0]!r} and its last section is {heads[-1][1] if heads else None!r}")
    if later := _not_yet_operative(text):
        raise ValueError(f"{src['id']}: {what_is} prints a date after today as the day it becomes operative "
                         f"({', '.join(sorted(set(later)))}): its text is not shown to be the law in force")
    return True


def _check_statute_chapter(src, text, what_is):
    """A whole chapter page opens on its own heading line, `Chapter 344 — Title`, and the seed title is that
    line followed by the edition in parentheses (the shared title check would not find the edition, which the page
    prints on a line of its own)."""
    chapter = _ORS_CHAPTER.fullmatch(src["citation"])
    first = text.splitlines()[0] if text.strip() else ""
    if (not chapter or not re.match(rf"Chapter {chapter.group(1)} — ", first)
            or not _squash(src["title"]).startswith(_squash(first))):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']}: its first line is {first[:60]!r}")
    in_title = re.search(r"\((\d{4} Edition)\)\s*$", src["title"])
    printed = _EDITION.search(text)
    if not in_title or not printed or in_title.group(1).upper() != printed.group(1):
        raise ValueError(f"{src['id']}: {what_is} is not {src['citation']} as titled: the seed title names edition "
                         f"{in_title.group(1) if in_title else None!r}, the page prints "
                         f"{printed.group(1) if printed else None!r} (edition mismatch)")
    return True


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return _check_title_ii(src, text, what_is)
    cite = src["citation"]
    if src["doc_type"] == "statute" and (_ORS_CITATION.fullmatch(cite) or _ORS_CHAPTER.fullmatch(cite)):
        return _check_statute_slice(src, text, what_is) if src.get("slice") else _check_statute_chapter(src, text, what_is)
    if src["doc_type"] == "rule" and (_RULE_NUMBER.fullmatch(cite) or _DIVISION.fullmatch(cite)):
        return _check_rule(src, text, what_is)
    return False                                  # any other citation: the shared title check


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return _TITLE_II_NOTES
    if fmt == "html" and src["doc_type"] == "procedure":
        return _AGENCY_PAGE_NOTES
    if src["doc_type"] == "statute" and src.get("slice"):
        sl = src["slice"]
        return (f"The source serves the whole chapter as one page; this document is the provision {src['citation']}, "
                f"the lines from the heading of section {sl['section_start']} to the line before the heading of section "
                f"{sl['section_end_before']}, as the page prints them: heading, text, history note and any Note lines under it. "
                "HTML paragraphs unwrapped to one line per source paragraph; markup, spacing paragraphs and non-breaking "
                "spaces removed.")
    if src["doc_type"] == "statute":
        return ("HTML paragraphs unwrapped to one line per source paragraph; markup, spacing "
                "paragraphs and non-breaking spaces removed. The source serves the whole "
                "chapter as one page, so this document is the whole chapter.")
    if src["doc_type"] == "rule":
        return ("Rule text taken from the page's rule region; site navigation, footer and scripts, and the line under a "
                "single rule that offers a bookmark link, removed. One line per source line; on a division page a blank "
                "line before each rule number.")
    return None


# ---- Title II items of Oregon's WIOA combined state plan (new in this corpus, docs/spec.md "State modules") ----------

_PLAN_CYCLE = re.compile(r"Oregon (PYs \d{4}-\d{4}(?: \(Mod\))?) - ")
_NOT_SAVED = "Narrative not saved yet."
_NODE = re.compile(rb"(?m)^<!-- or-node: (\S+) -->\n")          # one record of a merged document's snapshot
_TITLE_II_NOTES = (
    "Text taken from the plan-portal node for the item: the plan, section and item names the page title prints, the "
    "plan-modification label the node prints, the node's heading, then the state's answer (the node's current answer), one "
    "line per paragraph, list item and table row (a table row's cells are joined by ' | '; a bullet is written with a dot). "
    "The federal Plan Guide prompt that the portal prints above the answer in its own element, the link to the earlier "
    "cycle's narrative, the plan navigation and the footer are not read. Nothing the state typed is taken out: wording the "
    "state pasted from the prompt stays as it published it (docs/spec.md, Open table, G6).")


def _node_to_text(raw: bytes) -> str:
    """One Title II node: `dol_portal.portal_blocks_to_text` (the shared reader, unchanged), refused when the node has no
    answer or the portal's placeholder for one."""
    text = dol_portal.portal_blocks_to_text(raw)
    lines = text.splitlines()
    head = 3 if b'class="plan-mod-year"' in raw else 2                 # page title, the modification label, then the heading
    answer = lines[head:]
    if not answer or answer == [_NOT_SAVED]:
        raise ValueError("portal node has no answer: it prints nothing, or says the narrative is not saved")
    return text


def title_ii_to_text(raw: bytes) -> str:
    """A Title II item is one portal node. A document merged from several nodes (the forms group, docs/spec.md Open table,
    G4) is a snapshot of records, each behind a line `<!-- or-node: <address> -->`; its text is each node's text in that
    order, one blank line between them."""
    if not _NODE.match(raw):
        return _node_to_text(raw)
    marks = list(_NODE.finditer(raw))
    parts = [_node_to_text(raw[m.end():(marks[i + 1].start() if i + 1 < len(marks) else len(raw))])
             for i, m in enumerate(marks)]
    return "\n".join(parts)


def _check_title_ii(src, text, what_is):
    """A node is the cited item when its first line opens with the plan name the seed entry gives (`identity_text`, as
    the portal prints it: `Oregon PYs 2026-2027 (Mod)`), and a line of its own is the item's heading as the seed title
    gives it. A merged document must print one such first line for each of its nodes and each node's heading."""
    plan = src.get("identity_text") or ""
    lines = text.splitlines()
    firsts = [l for l in lines if l.startswith(f"{plan} - ")] if plan else []
    want = 1 + len(src.get("bundle_urls") or [])
    if len(firsts) != want:
        raise ValueError(f"{src['id']}: {what_is} is not the cited block: it prints {len(firsts)} node title line(s) "
                         f"opening with {plan!r}, the entry names {want}")
    if not src.get("bundle_urls") and _squash(src["title"]) not in {_squash(l) for l in lines}:
        raise ValueError(f"{src['id']}: {what_is} is not the cited block: no line is its heading {src['title']!r}")
    return True



def snapshot(src, fetcher, dest, refetch):
    """A document merged from several portal nodes (the forms group): the snapshot is every node's own bytes in the order
    the entry names them (`url`, then `bundle_urls`), each behind a line `<!-- or-node: <address> -->`, so the document is
    derived from bytes the Fetcher returned and `--check` can re-derive it offline. A node that is not served is an
    error and nothing is kept: a shorter group would pass for the whole one. An entry with no `bundle_urls` is the
    shared one-GET fetch (None)."""
    urls = src.get("bundle_urls")
    if not urls:
        return None
    if dest.is_file() and not refetch:
        return dest.read_bytes(), False
    records = []
    for address in [src["url"], *urls]:
        body = fetcher.get(address).body
        records.append(f"<!-- or-node: {address} -->\n".encode() + body + (b"" if body.endswith(b"\n") else b"\n"))
    raw = b"".join(records)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(raw)
    return raw, True


def extra_notes(src, fmt, text, eff, version):
    if held := src.get("held_whole_in"):
        # docs/spec.md, Corpus rules 4: the relationship to the other corpus's whole-chapter document, said in words because
        # the shared ingester writes `relationships` empty (docs/research/oregon-title-ii-and-sources.md, owner decision 1).
        return (f" This slice of the chapter is also held whole in corpus {held['corpus']} as {held['id']}; the two are the "
                f"same text of the same edition, fetched separately.")
    if src["doc_type"] == "title_ii_plan" and src.get("bundle_urls"):
        nodes = [src["url"], *src["bundle_urls"]]
        return (f" This document merges {len(nodes)} nodes of the plan that the portal prints as separate items of the "
                f"group, each read as above and set one after the other, a blank line between them, in the order the plan "
                f"page lists them. source_url is the first node's address, {nodes[0]}; the others are " + ", ".join(nodes[1:]) + ".")
    return ""


# ---- an agency page on oregon.gov (new in this corpus): the Department of Education's GED Option program page --------

_AGENCY_PAGE_NOTES = (
    "Text taken from the page: its heading (the page title the site prints above the content) and its content region, one "
    "line per paragraph and list item, from the placeholder where the site's page content begins to the end of the main "
    "area. Links are read as their text: a link's address is not text of the page and is not mirrored. The site's "
    "navigation, breadcrumb, footer, contact block and browser notices are not read.")


def oregon_gov_page_to_text(raw: bytes) -> str:
    """A page of the Department of Education's site (SharePoint): the page heading (`h1.or-page-title`), then the
    content between the site's placeholder comment and the closing poll block that follows the content, read by the shared
    tree reader. Everything else on the page is the site's furniture."""
    page = hr.decode(raw)
    heading = re.search(r'<h1 class="or-page-title">(.*?)</h1>', page, flags=re.S)
    start = page.find("<!--Sharepoint's placeholder-->")
    end = page.find('<div class="helpfulPoll">', start)
    if not heading or start < 0 or end < 0:
        raise ValueError("no content region on the page (its heading, the content placeholder or the closing poll block is "
                         "missing): the layout changed, or this is not a page of the site")
    return "\n".join([hr.line(heading.group(1))] + hr.render(hr.parse_text(page[start:end]))) + "\n"

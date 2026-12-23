# Adapted from OregonAI/states-career-technical-education src/states/maryland.py at a4bc969, and for the bulk-XML regulation reader from corpus 1's branch feat/official-bulk-copies at e71e4d0 (src/open_law_xml.py is that commit's file); what changed and why: docs/research/maryland-adult-education-and-sources.md
"""Maryland: the Division of State Documents' bulk XML for a COMAR regulation (read by the shared `src/open_law_xml.py`; no page of
regs.maryland.gov is requested), pages of the Department of Labor's adult education site (labor.maryland.gov/adultliteracy), and the Title II
(AEFLA) items of the state's WIOA plan on the DOL State Plan Portal (the shared `src/title_ii_plan.py`). The Department's PDFs and the General
Assembly's chapter law are read whole by the shared PDF reader, so they need no reader here. Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import datetime
import re

from src import dol_portal
from src import open_law_xml as olx
from src import title_ii_plan as t2
from corpus_toolkit.html_reader import find, parse, render
from src.states import UNHANDLED

MARKER = "md-node"


# ---- the Division of State Documents' bulk XML: one file per COMAR chapter ----------------------------------------

END_OF_FILE = "<end of file>"


def comar_xml_to_text(raw: bytes, slice_: dict | None) -> str:
    """One regulation of a chapter file. `slice` names it: `section_start` is its number (`.01`) and `section_end_before` the number of the
    section that follows it in the file, or `<end of file>` for the last; a file where another section follows is refused, so a cut is
    never a guess. The text is the chapter's heading (`Chapter 01 ...`), the regulation's number and heading, its paragraphs one per line
    (`src/open_law_xml.py`) and the regulation's own History and Authority notes under their label, if it has any (the notes of COMAR 09.37
    belong to the whole chapter and are not read)."""
    if not slice_:
        raise ValueError("a COMAR file holds many sections: the entry needs a slice naming the regulation")
    start, end = slice_["section_start"], slice_["section_end_before"]
    sec = olx.read_section(raw, start)
    following = olx.following_number(raw, start)
    if end != (following or END_OF_FILE):
        raise ValueError(f"section_end_before {end!r} is not what follows {start} in the file ({following or END_OF_FILE!r})")
    lines = ([sec.container] if sec.container else []) + [f"{sec.number} {sec.heading}"] + sec.lines
    shown = {}
    for a in sec.annotations:
        shown.setdefault(a.subtype or a.kind, []).append(a.text)
    for label, texts in shown.items():
        lines += [label] + texts
    return "\n".join(lines) + "\n"


_CITED_REGULATION = re.compile(r"COMAR (\d+[A-Z]?)\.(\d\d)\.(\d\d)\.(\d\d(?:-\d)?)")


def _check_comar(src, text, what_is):
    """The file is the chapter the citation names, by its address in the repository, and the text is the regulation it cites, by the lines the
    reader wrote."""
    cite, lines, url = src["citation"], text.splitlines(), src.get("url") or ""
    m = _CITED_REGULATION.fullmatch(cite)
    ok = bool(m) and url.endswith(f"/comar/{m.group(1)}/{m.group(2)}/{m.group(3)}.xml") \
        and any(l.startswith(f"Chapter {m.group(3)} ") for l in lines) \
        and any(l.startswith(f".{m.group(4)} ") for l in lines)
    if not ok:
        raise ValueError(f"{src['id']}: {what_is} is not the cited regulation {cite}: it prints {[l for l in lines[:6]]}")
    return False                          # the shared check then needs the title or `identity_text` in the text


_PINNED = re.compile(r"https://raw\.githubusercontent\.com/maryland-dsd/law-xml-codified/([0-9a-f]{40})/(us/md/exec/comar/.+\.xml)")
_PUBLISHED = {"24036759808448b5626880d37ff6ab49d16b06e8": "2026-06-19"}
# The files whose git blob hash was compared with the same file on publication/2026-12-10 (2026-12-16) and found equal; the note says so only of these.
_SAME_ON_NEWEST = {"us/md/exec/comar/09/37/01.xml", "us/md/exec/comar/09/37/02.xml"}
# The words of the repository's license.md at that commit, the link markup left out (tests/fixtures/maryland/law-xml-codified-license.md).
_LICENCE = ("The content in this commit is licensed under the CC-BY-SA 4.0 license with copyright held by the State of "
            "Maryland. The content in this commit will be dedicated to the public domain under the CC0 1.0 license 180 days "
            "after publication.")


def _official_address(src) -> str:
    return "https://regs.maryland.gov/us/md/exec/comar/" + src["citation"].removeprefix("COMAR ") if _CITED_REGULATION.fullmatch(src["citation"]) else ""


def _xml_notes(src) -> str:
    m = _PINNED.fullmatch(src.get("url") or "")
    if not m or m.group(1) not in _PUBLISHED:
        raise ValueError(f"{src['id']}: the url is not a file pinned to a commit of the Division of State Documents' "
                         f"repository that the curator note knows the licence of: {src.get('url')!r}")
    commit, path = m.groups()
    published = _PUBLISHED[commit]
    read = (f"Text read from the Division of State Documents' XML of the chapter in the repository github.com/maryland-dsd/law-xml-codified, "
            f"the file {path} at commit {commit} (published {published}), which is this document's source_url: "
            f"this document is the one regulation numbered {src['slice']['section_start']} in that file. "
            "Read with the Open Law XML reader (src/open_law_xml.py): the chapter's heading, the regulation's number and heading, each "
            "paragraph one line with its letter or number first and its words as the file has them (whitespace squashed). The file's notes "
            "that belong to the whole chapter (its Authority and administrative history) are not read, and the lists of cross references "
            "that the official page prints are computed by the site and are not in the file. The title and subtitle names the official page "
            "printed above the regulation are not in the chapter file and are not read.")
    licence = (f" The repository's license.md at that commit says: '{_LICENCE}' (its link markup left out). That is a promise, not yet a "
               f"dedication, on the day of publication: 180 days after {published} is "
               f"{(datetime.date.fromisoformat(published) + datetime.timedelta(days=180)).isoformat()}, the date from which, by that promise, "
               "the text of that commit passes to the public domain.")
    page = (f" The official page for it is {_official_address(src)} (not requested: the site asks not to be scraped and points to "
            "this bulk download; the address is given as text for a reader to open).")
    status = (" The file is byte-identical to the same file on the repository's newest publication branch, publication/2026-12-10 "
              "(compared by the file's git blob hash on 2026-12-16), so this text is also the current text of the regulation as of that branch."
              if path in _SAME_ON_NEWEST else "")
    return read + licence + page + status


# ---- a page of the Department of Labor's adult education site (labor.maryland.gov/adultliteracy) -----------------------

def labor_page_to_text(raw: bytes) -> str:
    """The `<main id="mdgovMain">` of a page of the Department of Labor's site: the page's heading and the blocks under it. The menus (main and
    section), the page's alert banner, the footer and the page script are around it. The site's e-mail protection prints each address as
    `[email protected]`; the text keeps it as the page serves it."""
    main = find(parse(raw), lambda n: n.tag == "main" and n.attrs.get("id") == "mdgovMain")
    if main is None or find(main, lambda n: n.tag == "h1") is None:
        raise ValueError("Maryland Department of Labor page has no main region with a heading: the page layout changed or it is not a page of that site")
    return "\n".join(render(main, skip=lambda n: n.tag in ("script", "style", "noscript"))) + "\n"


# ---- hooks (see src/states/__init__.py) ----------------------------------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "xml" and doc_type == "rule":
        return comar_xml_to_text(raw, slice_)
    if fmt == "html" and host in ("labor.maryland.gov", "www.labor.maryland.gov") and doc_type in ("policy", "procedure", "grant_competition"):
        return labor_page_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "rule" and (src.get("format") or "html") == "xml":
        return _check_comar(src, text, what_is)
    return False


def effective_date(text, doc_type):
    """A plan item prints no effective date (its cycle is `source_version`)."""
    return None if doc_type == "title_ii_plan" else UNHANDLED


def source_version(text, doc_type, fmt):
    return t2.source_version(text) if doc_type == "title_ii_plan" else None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if fmt == "xml" and src["doc_type"] == "rule":
        return _xml_notes(src)
    if fmt == "html" and src["doc_type"] in ("policy", "procedure", "grant_competition"):
        return ("Text taken from the main region of the Department of Labor's page (its heading and the blocks under it, one line per paragraph or "
                "list item). The site's menus, alert banner and footer are not read, and links are read as their text; the address a link goes to is not in "
                "the text. The site's e-mail protection prints each e-mail address as \"[email protected]\", and the text keeps it as the page serves it.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

# Adapted from OregonAI/states-career-technical-education src/states/ohio.py at a4bc969 (the codes.ohio.gov and education.ohio.gov readers and the section/rule identity check); what changed and why: docs/research/ohio-adult-education-and-sources.md
"""Ohio: the Legislative Service Commission's codes.ohio.gov pages of the Revised Code and the Administrative Code, the Department of
Education and Workforce's own pages (education.ohio.gov), and the Title II (AEFLA) items of the state's WIOA plan on the DOL State Plan
Portal (read by the shared `src/title_ii_plan.py`). PDFs and Word files are the shared readers (`ingest_common`,
`corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "oh-node"

_ORC_SECTION = re.compile(r"Ohio Revised Code section (\d+\.\d+)")
_ORC_CHAPTER = re.compile(r"Ohio Revised Code chapter (\d+)")
_OAC_RULE = re.compile(r"Ohio Administrative Code rule (\d+-\d+-\d+(?:\.\d+)?)")
_MODIFIED = re.compile(r"^Last Modified: .+$", flags=re.M)


def _classes(*names):
    return lambda n: bool(set(names) & n.classes)


def _info_lines(info) -> list[str]:
    """`Label: value` for each module of a section's info block (Effective, Latest Legislation, Promulgated
    Under), without the PDF-download module."""
    lines = []
    for module in hr.find_all(info, _classes("laws-section-info-module")):
        label = hr.find(module, _classes("label"))
        value = hr.find(module, _classes("value"))
        if label is None or value is None or "PDF:" in label.text():
            continue
        lines.append(f"{label.text()} {value.text()}")
    return lines


def _supplemental_lines(tree) -> list[str]:
    """A rule's `Supplemental Information` (Authorized By, Amplifies, Five Year Review Date, Prior Effective Dates):
    each bold label with the span after it, as `Label: value`."""
    block = hr.find(tree, _classes("laws-additional-information"))
    if block is None:
        return []
    lines, label = [], None
    for child in block.children:
        if isinstance(child, str):
            continue
        if child.tag == "strong":
            label = child.text()
        elif child.tag == "span" and label:
            lines.append(f"{label} {child.text()}")
            label = None
    return lines


def _section_lines(scope) -> list[str]:
    """The info block and the body (and a rule's supplemental information) inside `scope`."""
    info = hr.find(scope, _classes("laws-section-info"))
    body = hr.find(scope, _classes("laws-body"))
    if info is None or body is None:
        raise ValueError("the page has no section info block and body (laws-body): not a codes.ohio.gov "
                         "section, rule or chapter page, or its layout changed")
    return _info_lines(info) + hr.render(body) + _supplemental_lines(scope)


def codes_html_to_text(raw: bytes) -> str:
    """A section or rule page (its heading, its info block and its body), or a chapter page (its heading, then each
    section's heading, info block and body). The menus, search forms, pager, version list and footer are not read."""
    tree = hr.parse(raw)
    heading = hr.find(tree, lambda n: n.tag == "h1" and hr.find(n, _classes("codes-separator")) is not None)
    if heading is None:
        raise ValueError("the page has no heading with a section, rule or chapter number: not a codes.ohio.gov page")
    bodies = hr.find_all(tree, _classes("content-body"))
    if not bodies:
        return "\n".join([heading.text()] + _section_lines(tree)) + "\n"
    heads = hr.find_all(tree, _classes("content-head-text"))
    lines = [heading.text()]
    for head, body in zip(heads, bodies):
        lines += [head.text()] + _section_lines(body)
    return "\n".join(lines) + "\n"


def edu_html_to_text(raw: bytes) -> str:
    """The page's content block (`#main-content`): its title, its content (one line per paragraph, heading, list item
    and table row) and the `Last Modified` line the page prints at its foot. The menus, the sidebar of contacts and
    the footer are not read."""
    tree = hr.parse(raw)
    main = hr.find(tree, lambda n: n.attrs.get("id") == "main-content")
    if main is None or hr.find(main, lambda n: n.tag == "h1") is None:
        raise ValueError("the page has no content block with a title (#main-content > h1): not a Department page, "
                         "or its layout changed")
    return "\n".join(hr.render(main)) + "\n"


_TITLE_SITE = re.compile(r"\s*\|\s*Ohio Department of Education and Workforce\s*$")


def hub_html_to_text(raw: bytes) -> str:
    """A Department page whose content block holds no heading (the adult diploma hub): the title the page's own title
    element gives it, with the site's name taken off, then the content block as `edu_html_to_text` reads it."""
    tree = hr.parse(raw)
    main = hr.find(tree, lambda n: n.attrs.get("id") == "main-content")
    title = hr.find(tree, lambda n: n.tag == "title")
    name = _TITLE_SITE.sub("", " ".join(title.text().split())) if title is not None else ""
    if main is None or not name:
        raise ValueError("the page has no content block with a title (#main-content > h1) and no title element: "
                         "not a Department page, or its layout changed")
    return "\n".join([name, *hr.render(main)]) + "\n"


def _page_text(raw: bytes) -> str:
    try:
        return edu_html_to_text(raw)
    except ValueError:
        return hub_html_to_text(raw)


def _check_codes(src, text, what_is):
    """The page's first line is the heading of the cited section, chapter or rule: its kind, its whole number and its
    title, as the seed entry gives them (a number that only begins with the cited one is another instrument). A chapter
    page prints only sections of that chapter."""
    cite = src["citation"]
    first = text.splitlines()[0] if text.strip() else ""
    if m := _ORC_SECTION.fullmatch(cite):
        want = f"Section {m.group(1)}"
    elif m := _ORC_CHAPTER.fullmatch(cite):
        want = f"Chapter {m.group(1)}"
    else:
        m = _OAC_RULE.fullmatch(cite)
        want = f"Rule {m.group(1)}"
    number, _, title = first.partition(" | ")
    if number != want:
        raise ValueError(f"{src['id']}: {what_is} is not {cite}: its heading is {first[:70]!r}")
    if _squash(title) != _squash(src["title"]):
        raise ValueError(f"{src['id']}: {what_is} is not {src['title']!r}: its title is {title!r}")
    if want.startswith("Chapter"):
        chapter = want.split()[1]
        for line in text.splitlines()[1:]:
            if (h := re.match(r"Section (\d+)\.\d+ \| ", line)) and h.group(1) != chapter:
                raise ValueError(f"{src['id']}: {what_is} is not {cite}: it prints a section of another chapter "
                                 f"({line[:50]!r})")


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and host == "codes.ohio.gov":
        return codes_html_to_text(raw)
    if fmt == "html" and host == "education.ohio.gov":
        return _page_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    """A plan item is the cited one when it prints the plan's name and its heading; a section or rule page is the cited
    provision; a Department page opens on its own title."""
    cite = src["citation"]
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] in ("statute", "rule") and any(r.fullmatch(cite) for r in (_ORC_SECTION, _ORC_CHAPTER, _OAC_RULE)):
        _check_codes(src, text, what_is)
        return True
    if (src.get("format") or "html") == "html" and src["doc_type"] in ("procedure", "policy", "grant_competition"):
        first = text.splitlines()[0] if text.strip() else ""
        if _squash(first) != _squash(src["title"]):
            raise ValueError(f"{src['id']}: {what_is} is not the cited instrument: it opens {first[:70]!r}, "
                             f"not {src['title']!r}")
        return True
    return False


def source_version(text, doc_type, fmt):
    """A plan item is its cycle. A Department page prints `Last Modified: <date and time>` at its foot, as the version of the page."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if fmt == "html" and doc_type in ("procedure", "policy", "grant_competition") and (m := _MODIFIED.search(text)):
        return m.group(0)
    return None


def effective_date(text, doc_type):
    """A plan item and a Department page print no effective date this reader can take; a statute never gets one here."""
    return None if doc_type in ("title_ii_plan", "procedure", "policy", "grant_competition") else UNHANDLED


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] in ("statute", "rule"):
        return ("Text taken from the page's heading, its info block (Effective, Latest Legislation or Promulgated Under, "
                "as printed) and its body, one line per paragraph, from codes.ohio.gov, the Legislative Service "
                "Commission's site. A rule's Supplemental Information (Authorized By, Amplifies, review and prior "
                "effective dates) follows its text. The menus, search forms, pager and version list are not read. "
                "A link inside a paragraph is read as its words.")
    if fmt == "html" and src["doc_type"] in ("procedure", "policy", "grant_competition"):
        return ("Text taken from the page's content block (the menus, the sidebar of contacts and the footer are not "
                "read): its title, then one line per paragraph, heading, list item and table row, then the Last Modified "
                "line the page prints. A link is read as its words; a list the page marks as ordered is numbered as the "
                "page shows it. A page whose content block holds no heading opens on the title its tab gives it (its title element, "
                "without the site's name).")
    return None

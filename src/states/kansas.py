# Adapted from OregonAI/states-career-technical-education src/states/kansas.py at a4bc969 (the Revisor of Statutes' section reader, the Board of Regents' page reader and rule identity check); what changed and why: docs/research/kansas-adult-education-and-sources.md
"""Kansas: the Revisor of Statutes' pages of the Kansas Statutes Annotated (one page a section), the Board of Regents' site pages
(the GED and AO-K to Work rules, the high school equivalency pages), and the Title II (AEFLA) items of the state's WIOA plan on the DOL
State Plan Portal (read by the shared `src/title_ii_plan.py`). PDFs and Word files are the shared readers (`ingest_common`,
`corpus_toolkit.docx_to_text`). Hooks are described in src/states/__init__.py."""
from __future__ import annotations

import re

from src import dol_portal
from corpus_toolkit import html_reader as hr
from src import title_ii_plan as t2
from src.ingest_common import _squash
from src.states import UNHANDLED

MARKER = "ks-node"


# ---- the Revisor of Statutes' pages: K.S.A. ------------------------------------------------------

_STAT_NUMBER = re.compile(r"(\d+[a-z]?-\d+[a-z]?(?:,\d+[a-z]?)?)\.")


def ksa_html_to_text(raw: bytes) -> str:
    """The section as the page prints it inside `<div id="print">`: the number and caption (two spans, either of which
    may wrap over lines) joined on one line, then one line per paragraph (`ksa_stat`, the History paragraph, and each
    `ksa_8pt` note (Source or Prior Law, Revisor's Note, Attorney General's Opinions, Cross References), whose label
    paragraph is joined to its text). The
    article sub-heading the Revisor prints above the first section of an article (`lm_ksa_art_subhead`), the Previous
    and Next links and the page's menus and side bars are not the section."""
    page = hr.decode(raw)
    start = page.find('<div id="print">')
    if start < 0:
        raise ValueError("Revisor page has no section: no print block, the page layout changed or it is not a statute page")
    end = page.find('<div style="float:right', start)
    block = page[start:end if end > start else len(page)]
    number = re.search(r'<span class="stat_number">(.*?)</span>', block, flags=re.S)
    caption = re.search(r'<span class="stat_caption">(.*?)</span>', block, flags=re.S)
    if not number or not caption or not hr.line(number.group(1)):
        raise ValueError("Revisor page has no section: the print block has no section number and caption")
    block = block.replace(number.group(0), "").replace(caption.group(0), "")
    lines = [hr.line(number.group(1)) + " "
             + hr.line(caption.group(1))]
    label = ""
    for para in re.finditer(r'<p class="([^"]*)">(.*?)</p>', block, flags=re.S):
        if para.group(1) == "lm_ksa_art_subhead":
            continue
        line = hr.line(para.group(2))
        if para.group(1) == "ksa_8pt_title":      # a note's label and its text are two paragraphs: one line, as History is
            label = line
        elif line:
            lines.append((label + " " + line).strip())
            label = ""
    return "\n".join(lines) + "\n"


def _check_statute(src, text, what_is):
    """The section is the page whose first line starts with the number the citation gives, as a whole number (74-32,41 is
    not 74-32,410), and whose printed caption is the seed title's caption."""
    cite = src["citation"]
    want = cite.removeprefix("K.S.A. ")
    first = text.splitlines()[0]
    m = re.match(r"(\S+)\. (.*)$", first)
    if not m or m.group(1) != want:
        raise ValueError(f"{src['id']}: {what_is} is not {cite}: it prints {first[:70]!r}")
    title = re.sub(r"^K\.S\.A\. \S+\. ", "", src["title"])
    if _squash(title) != _squash(m.group(2).rstrip(".")):
        raise ValueError(f"{src['id']}: {what_is} is {cite} but its printed caption is {m.group(2)!r}, not {title!r}")
    return True


# ---- the Board of Regents' site (Joomla): rules and program alignment pages ---------------------------------

_SKIP_CLASSES = frozenset({"pagenavcounter", "pager"})   # "Page 6 of 9" and the Prev/Next links of a paged article


def _link_target(a) -> str | None:
    """Each link's address, in brackets after its text, as the page's rules and alignment maps are cited by them."""
    href = (a.attrs.get("href") or "").strip()
    return f" [{href}]" if href and not href.startswith(("#", "javascript:")) else None


def kbor_html_to_text(raw: bytes) -> str:
    """The page's heading (`<h1>`), the title the page prints under it when the `<h1>` is the site's category (an `<h2>` in the
    page header inside `<main>`), and its body: the article body (`<div class="com-content-article__body">`) or, on a category page,
    the category description (`<div class="category-desc">` inside `<main>`), read by the shared reader (`html_reader`): one line per
    block (paragraph, <br>, list item, table row), the cells of a row joined by ' | ', and each link's target in brackets after its
    text. The menus, breadcrumbs, article table of contents, scripts and footer around them, and the pager, are not read."""
    tree = hr.parse(raw)
    main = hr.find(tree, lambda n: n.tag == "main")
    h1 = hr.find(tree, lambda n: n.tag == "h1")
    body = hr.find(tree, lambda n: n.tag == "div" and "com-content-article__body" in n.classes)
    if body is None and main is not None:
        body = hr.find(main, lambda n: n.tag == "div" and "category-desc" in n.classes)
    h2 = None
    for header in (hr.find_all(main, lambda n: n.tag == "div" and "page-header" in n.classes) if main is not None else []):
        h2 = hr.find(header, lambda n: n.tag == "h2")
        if h2 is not None:
            break
    lines = [l for l in hr.render(body, skip=lambda n: bool(n.classes & _SKIP_CLASSES), link=_link_target)] if body else []
    if not h1 or not lines:
        raise ValueError("Board of Regents page has no article body: the page layout changed or it is not an article page")
    return "\n".join([h1.text()] + ([h2.text()] if h2 is not None else []) + lines) + "\n"


_KAR_NUMBER = re.compile(r"88-\d+-\d+[a-z]?")


def _check_rule(src, text, what_is):
    """The rule is the page that prints `<number>. <caption>.` at the start of its first paragraph, the number the
    citation gives as a whole number, and the seed title's caption."""
    cite = src["citation"]
    want = cite.removeprefix("K.A.R. ")
    heads = [l for l in text.splitlines()[1:] if re.match(r"88-\d+-\d+[a-z]?\. ", l)]
    printed = heads[0].split(". ", 1) if heads else None
    if not printed or printed[0] != want:
        raise ValueError(f"{src['id']}: {what_is} is not {cite}: it prints {(heads[0] if heads else text[:60])[:70]!r}")
    caption = re.match(r"(.*?\.) ", printed[1] + " ").group(1)
    title = re.sub(r"^K\.A\.R\. \S+\. ", "", src["title"])
    if _squash(title) != _squash(caption.rstrip(".")):
        raise ValueError(f"{src['id']}: {what_is} is {cite} but its printed caption is {caption!r}, not {title!r}")
    return True


def _check_rule_set(src, text, what_is):
    """A page that prints two or more rules of one article (the GED rules, `88-24-1` and `88-24-2`) is the cited instrument when its
    citation (`K.A.R. 88-24-1 and 88-24-2`) names exactly the rule numbers the page prints as headings, in order. A rule's number may
    be printed with or without the full stop after it."""
    cite = src["citation"]
    want = re.fullmatch(r"K\.A\.R\. (88-\S+) and (88-\S+)", cite).groups()
    printed = [m.group(1) for l in text.splitlines()[1:] if (m := re.match(r"(88-\d+-\d+[a-z]?)\.? ", l))]
    if tuple(printed) != want:
        raise ValueError(f"{src['id']}: {what_is} is not {cite}: it prints the rules {', '.join(printed) or 'none'}")
    return True


def _check_page(src, text, what_is):
    """A Board of Regents page is the cited one when the seed entry's `identity_text` is its heading or the title printed under
    the heading."""
    want = _squash(src["identity_text"])
    if want not in {_squash(l) for l in text.splitlines()[:2]}:
        raise ValueError(f"{src['id']}: {what_is} is not the cited page: it opens {text.splitlines()[0][:60]!r}, not {src['identity_text']!r}")
    return True


# ---- hooks (see src/states/__init__.py) ----------------------------------------

def to_text(raw, fmt, doc_type, slice_, host):
    if fmt == "html" and host == dol_portal.PORTAL_HOST and doc_type == "title_ii_plan":
        return t2.title_ii_to_text(raw, MARKER)
    if fmt == "html" and doc_type == "statute":
        return ksa_html_to_text(raw)
    if fmt == "html" and doc_type in ("rule", "procedure"):
        return kbor_html_to_text(raw)
    return None


def snapshot(src, fetcher, dest, refetch):
    """The merged forms document (one portal node per entry address, the others in `bundle_urls`)."""
    return t2.snapshot(src, fetcher, dest, refetch, MARKER)


def check_identity(src, text, what_is):
    if src["doc_type"] == "title_ii_plan" and (src.get("format") or "html") == "html":
        return t2.check_title_ii(src, text, what_is)
    if src["doc_type"] == "statute" and re.fullmatch(r"K\.S\.A\. \S+", src["citation"]):
        return _check_statute(src, text, what_is)
    if src["doc_type"] == "rule" and re.fullmatch(r"K\.A\.R\. 88-\S+ and 88-\S+", src["citation"]):
        return _check_rule_set(src, text, what_is)
    if src["doc_type"] == "rule" and re.fullmatch(r"K\.A\.R\. 88-\S+", src["citation"]):
        return _check_rule(src, text, what_is)
    if src["doc_type"] == "procedure" and (src.get("format") or "html") == "html" and src.get("identity_text"):
        return _check_page(src, text, what_is)
    return False


def effective_date(text, doc_type):
    if doc_type in ("statute", "rule", "title_ii_plan"):
        return None                           # a rule's print says `effective ...` after its authority, not as a label
    return UNHANDLED


_RULE_HEAD = re.compile(r"(?m)^88-\d+-\d+[a-z]?\.? ")


def source_version(text, doc_type, fmt):
    """A plan item is its cycle. A rule's print ends with its authority and history: `(Authorized by ...; effective Oct. 29, 2004;
    amended April 10, 2015.)`; the version is the `effective` clause as printed, for a page that prints one rule (a page of two
    rules prints two histories, and neither is the page's)."""
    if doc_type == "title_ii_plan":
        return t2.source_version(text)
    if doc_type == "rule" and len(_RULE_HEAD.findall(text)) == 1 and (
            m := re.search(r"; (effective [^;()]*(?:; amended [^;()]*?)*)\.\)\s*$", text, flags=re.S)):
        return m.group(1)
    return None


def notes(src, fmt, text):
    if fmt == "html" and src["doc_type"] == "title_ii_plan":
        return t2.NOTES
    if src["doc_type"] == "statute":
        return ("Text taken from the print block (`<div id=\"print\">`) of the Revisor of Statutes' page for the section: the "
                "number and caption on one line, then one line per paragraph, the History paragraph and each note (Source or "
                "Prior Law, Revisor's Note, Attorney General's Opinions, Cross References) with its label joined to its text. "
                "Markup and non-breaking spaces are removed and runs of white space collapse to one space. The article "
                "sub-heading the page prints above the first section of an article, the Previous and Next links and the "
                "page's menus and side bars are not read.")
    if src["doc_type"] in ("rule", "procedure") and fmt == "html":
        return ("Text taken from the page's heading and its body on the Board of Regents' site: the article body "
                "(`com-content-article__body`) or, on a category page, the category description; where the page's heading is the "
                "site's category, the title printed under it is the second line. One line per paragraph, <br> or list item, a table "
                "row on one line with its cells joined by ' | ', each link's target in brackets after its text, and an image as [Image: its alt text]. Menus, "
                "breadcrumbs, the page counter and the Previous and Next links of a paged article, scripts and the footer are not read.")
    return None


def extra_notes(src, fmt, text, eff, version):
    return t2.bundle_note(src)

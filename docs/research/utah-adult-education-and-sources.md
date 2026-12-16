# Utah: what `src/states/utah.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`, each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/utah.yml`.

## 1. The code

`src/states/utah.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ut-node`) and reads two kinds of page of the Board's site: an Adult Education page (`<div id="main-content">`, with the tab panes the browser folds) and a rule page (its first, active tab, headed Rule Text; the History and About tabs are not the rule). The guides, the guidance documents and the competition documents are PDFs read whole by the shared reader. Fixtures in `tests/fixtures/utah/` (real bytes): five portal nodes, one Board page and one rule page; tests in `tests/utah/`.

## 2. Counts, hosts and the reconciliation

37 seed entries: 29 documents (title_ii_plan 11, policy 9, procedure 3, rule 2, grant_competition 4), 5 stubs (4 statutes under the Legislature's terms of use, 1 reader refusal), 3 watched pages; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Montana's note) | 200 each |
| `schools.utah.gov`, `www.schools.utah.gov` | 27 (9 pages, 18 PDFs) | 200 each |
| `le.utah.gov` | 2 (a Part of the Code and the Terms of Use page) | 200 each; the host was then stopped |

**Reconciliation: fetched 45, recorded 45.**

## 3. The notice on the Legislature's site (owner decision 1)

The first page fetched from `le.utah.gov` (Title 53E chapter 10 part 2, a script shell with no code text) printed a footer link "Terms of Use". It was read before any other request to the host: "anyone may view, copy, or distribute information found on a legislative web site for personal use without owing an obligation to the Legislature. A person or entity may not use any part of the information on a legislative web site for commercial purposes or publish the information for commercial gain without proper attribution of source." That grants personal use and bars commercial use or publication for gain without attribution. It does not clearly bar a non-commercial public mirror that attributes every source (every document here prints its source URL), but it is not the open re-publication the corpus relies on, so under the notices rule the host was stopped, nothing from it is held, and the four statutes the Board's rule page prints (53E-10 part 2, 53E-10-202, 53E-10-205, 53F-2-401) are stubs quoting the words. **Decision needed:** whether the attribution wording permits a mirror (it would lift four stubs; the Utah Code is otherwise read from the Legislature's PDFs, as corpus 1 did).

The Board's own host printed only "(c) 2016-2026 Utah State Board of Education" and was not stopped.

## 4. The plan held, and who runs Title II

The newest plan the portal maps is **PYs 2026-2027 (Mod), a Combined Plan** (node 585416), held as 11 documents from 15 nodes with the `combined-plan` tag. The eligible agency is the Utah State Board of Education (the authorizing representative node names it).

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents.
- (b) Statutes: stubs only (section 3).
- (c) Rules: R277-733 (Adult Education Programs) and R277-722 (Focused Graduation Pathway, 16 to 19 year olds earning a diploma through the GED) from the Board's rule pages. The R277-733 effective-December-2026 PDF has a scanned page the reader refuses, so the page is the source. R277-735 (corrections, an April 2020 lead) was not requested: no page printed its address.
- (d) Policy and manuals: the Policies and Procedures Guide (June 2025) with its list of changes, the allowable expenditures guide, five policies and guidance documents (fees and tuition, serving 16 to 18 year olds, students with disabilities, and the Focused Graduation Pathway policy and FAQ), and four pages. The copy of the Guide the rule incorporates (fetched, March 2023) is an older edition and is not held.
- (e) Grant competition: the competition page and three documents of the 2026 competition; the Notice of Request for Proposals is a stub (the reader refuses it); the two applications are blank forms (left out).

## 6. G6, the pasted-prompt scan

Item b shares runs of 16 and 154 words with the federal prompt (the answer opens with the prompt), item a one of 15, item c runs of 49, 26 and 10, item d runs of 65, 8, 32, 8, 36, 10, 44, 12 and 37, item f runs of 11, 8, 11, 8 and 11, the Section 427 node one of 8. Every answer is mirrored whole.

## 7. Found beyond the research notes, and issue text for corpus 1

- The Notice of Request for Proposals (1 page) is refused by the shared reader because `pdftohtml` cannot read it. Issue text for corpus 1: "pdf_to_text refuses a one-page state notice (Utah State Board of Education, Notice of Request for Proposals, 2026) with 'poppler's pdftohtml or pdftotext -bbox cannot read the PDF ... returned non-zero exit status 1'. The doubled-text check should be skipped, or the page read with pdftotext alone, when pdftohtml fails."
- The R277-733 effective PDF has a page with no text layer; the Board's rule page carries the whole rule text.
- The Policies and Procedures Guide the Directors page links is June 2025; the copy the rule incorporates (and the lead) is March 2023.
- The rule pages mark the Guide revision the rule incorporates as "October 2026 Revision" in rule text; the file the Board posts is dated June 2025 in its footers. Both are mirrored as printed.

## 8. Owner decisions this state raised

1. The Legislature's terms of use (section 3).
2. Whether the rule text should be held from the Board's rule page (as here) or from the effective-dated PDF, which the reader cannot read whole.

# Utah: what `src/states/utah.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`, each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/utah.yml`.

## 1. The code

`src/states/utah.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ut-node`) and reads two kinds of page of the Board's site: an Adult Education page (`<div id="main-content">`, with the tab panes the browser folds) and a rule page (its first, active tab, headed Rule Text; the History and About tabs are not the rule). The guides, the guidance documents and the competition documents are PDFs read whole by the shared reader. Fixtures in `tests/fixtures/utah/` (real bytes): five portal nodes, one Board page and one rule page; tests in `tests/utah/`.

## 2. Counts, hosts and the reconciliation

37 seed entries: 29 documents (title_ii_plan 11, policy 9, procedure 3, rule 2, grant_competition 4), 5 stubs (4 statutes: a script shell, see section 3; 1 reader refusal), 3 watched pages; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Montana's note) | 200 each |
| `schools.utah.gov`, `www.schools.utah.gov` | 27 (9 pages, 18 PDFs) | 200 each |
| `le.utah.gov` | 6 (2 on 2026-12-16 in the first pass: a Part of the Code and the Terms of Use page; 4 more the same day for the owner's ruling: the four statute entries' addresses, once each) | 200 each |

**Reconciliation: 49 requests, 49 addresses requested, 48 distinct** (the Part's address was requested twice); every address is in `_meta/sources/utah.yml`.

## 3. The notice on the Legislature's site, and why the four Utah Code entries are still stubs

The first page fetched from `le.utah.gov` (Title 53E chapter 10 part 2, a script shell with no code text) printed a footer link "Terms of Use". It was read before any other request to the host: "anyone may view, copy, or distribute information found on a legislative web site for personal use without owing an obligation to the Legislature. A person or entity may not use any part of the information on a legislative web site for commercial purposes or publish the information for commercial gain without proper attribution of source." The first pass read that as a limit and stopped on the host. **The owner ruled on 2026-12-15 that statutes and rules are held although the official site prints a general reuse notice, with the state's notice printed on the document** (`docs/spec.md`, Corpus rules 15). The terms therefore no longer block the four entries, and the Terms of Use page was not requested again (its sentences are recorded in the seed file).

**What blocks them now is the address.** On 2026-12-16 each of the four addresses (as the Board's rule page printed them) was requested once through the Fetcher: HTTP 200, 26,586 to 26,654 bytes, the same script shell each time. The page holds no code text (its content box is empty), prints no PDF address and no address of the section, and its script (`versionArr`, `versionDefault`) names the section's version file by file name only (`C53E-10-S202_2019051420190514.html` for 53E-10-202). The shell's own address does not serve the text, and the corpus requests no composed address (docs/spec.md, Access). **Corpus 1 holds Utah Code from the Legislature's PDFs by building each address from that name: the version file's address (the page's directory and the printed name) prints the PDF's file name, and the PDF sits beside it. That is a composed address by this corpus's rule.** Whether this corpus may take corpus 1's route (two more requests per section: the version file, then the PDF) is the owner's decision (section 8). The four stubs say that the notice no longer blocks them and the script shell does.

The Board's own host printed only "(c) 2016-2026 Utah State Board of Education" and was not stopped.

## 4. The plan held, and who runs Title II

The newest plan the portal maps is **PYs 2026-2027 (Mod), a Combined Plan** (node 585416), held as 11 documents from 15 nodes with the `combined-plan` tag. The eligible agency is the Utah State Board of Education (the authorizing representative node names it).

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents.
- (b) Statutes: stubs only; the shell, not the notice, is the reason (section 3).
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

1. Whether the four Utah Code sections may be requested by corpus 1's route, an address built from the file name the shell's script prints (section 3). The terms of use are no longer a reason.
2. Whether the rule text should be held from the Board's rule page (as here) or from the effective-dated PDF, which the reader cannot read whole.

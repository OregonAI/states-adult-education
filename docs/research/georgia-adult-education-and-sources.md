# Georgia: what `src/states/georgia.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/georgia.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ga-node`) and reads a page of the Technical College System of Georgia's site (`www.tcsg.edu`, a WordPress site) as the text of its `<main>` element
(`tcsg_page_to_text`; a page with no `<main>` is refused). PDFs and Word files are read whole by the shared readers. Georgia's code and rules were not reachable (section 4), so no statute or rule reader is written. Fixtures in `tests/fixtures/georgia/` (real bytes): five portal nodes,
the GED page and one Word file; tests in `tests/georgia/`.

## 2. Counts, hosts and the reconciliation

46 seed entries: 34 documents (title_ii_plan 11, policy 11, procedure 9, grant_competition 3), 6 stubs (5 blank forms, 1 scanned manual), 6 watched pages; 12 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 17 (home page, plan page, 10 single nodes, 5 forms nodes) | 200 each |
| `www.tcsg.edu` | 30 (3 starting pages, 11 pages, 16 files) | 200 each |
| `rules.sos.ga.gov` | 2 (corpus 1's addresses for Departments 668 and 160-4) | 200 each |
| `www.lexisnexis.com` | 1 (corpus 1's address for the Official Code of Georgia Annotated) | 200, a script page |

**Reconciliation: fetched 50, recorded 50** (each address is an entry's `url` or `bundle_urls`, or is named in `left_out`). No host refused a request. No notice against copying was printed: the `tcsg.edu` footer prints "Website Terms" as a link, which no seed entry names and which was not requested; `rules.sos.ga.gov` prints an ordinary copyright footer ("Copyright (c) 2026 Fastcase, Inc").

## 3. The plan held

The portal's home page maps Georgia plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585226). Its 15 Title II nodes are held as 11 documents (the five forms nodes merged into `ga-title-ii-plan-forms`).
The Authorizing or Certifying Representative's name and e-mail are kept as published (G5).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes; the plan page is watched.
- (b) Statutes: none held. The Official Code of Georgia Annotated answers with a script page (the same as corpus 1 recorded on 2026-12-04); no fetched page printed a section address. The held manual cites O.C.G.A. 20-4-15(c) (the Office's establishment) and 36-1-50.
- (c) Rules: none held. Department 668 is the old grant rules (chapter 668-1, history ends 2004); Chapter 160-4 lists K-12 subjects, none adult education by title.
- (d) Policy, manuals and other sub-statutory documents: held (the Office's manual, assessment manual, monitoring guide, time and effort, financial, closeout, dependent care, GALIS guide, IELCE competencies, family literacy indicators, three underage youth documents, seven pages). Guidance letters, memoranda, FAQs and webinars are left out (G3).
- (e) Grant competition: held, the competition page and two guideline files (FY26-FY29); the application questions and templates are blank forms.

## 5. G6, the pasted-prompt scan

Item c (615151) shares one run of 14 words with its prompt; item d (615436) one of 13; the Section 427 node (617431) one of 8. No other Georgia node shares a run of 8 words; four nodes print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Office posts its Policy and Procedure Manual twice: without appendices (held) and with appendices (a stub: seven pages are scans, no OCR).
- The Local Program Monitoring Guide has two blank pages (2 and 4) listed in `no_text_pages`.
- The Intake and Assessment page does link the current assessment manual (FY2027, effective July 1, 2026, revised 8-12-26); the older Georgia manual files were not held.
- The 16 and 17 year old testing rules are three Word files of 2026-07-01 ("Supersedes and replaces all prior versions"); two forms that go with them are stubs.
- A TCSG page prints "Text folded under Expand" in its bytes; the reader keeps it, in order, and the notes say so.

## 7. Owner decisions this state raised

1. Where the Official Code of Georgia and the State Board of the Technical College System's rules can be read (no official text answered).
2. Whether the Re-Entry page and the guidance letters (for example the Adult Education Assessment Waiver) are in scope as policy; they are left out by G3.

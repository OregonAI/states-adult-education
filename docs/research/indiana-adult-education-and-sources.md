# Indiana: what `src/states/indiana.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15. Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). No host refused or challenged a request. Two requests answered 404 (section 5) and one host serves a script-only
shell (section 6). This note is the record the header of `src/states/indiana.py` points to.

## 1. The code

**`src/states/indiana.py`** is corpus 1's file at `a4bc969` adapted. Four functions and nine constants are corpus 1's text, byte for byte, and
are hashed by `tests/indiana/test_indiana_adapted_file.py` (computed from corpus 1's file, not from this one): the Indiana Code title-file
reader (`statute_html_to_text` with `_blocks`, `_section_headings`, `_check_statute` and the patterns they use). What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Perkins plan readers and the PDF memo `_UPDATED` pattern are not carried | no Perkins plan is held; the DWD policy PDFs are read by the shared PDF reader and their `Date:` line is the `source_version` |
| New `dwd_page_to_text` | the DWD web pages (`www.in.gov/dwd`) print their text in `main > article`, with a banner and visually hidden helper text around it |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`) and DWD pages | the sources this corpus holds |
| `_HEADER_DATE` | the `Date:` line near the top of a DWD policy PDF |

Word, Excel and PDF sources use the shared readers.

## 2. Counts

53 seed entries: 38 documents, 7 stubs, 8 watched index pages; 7 `left_out` items. Documents by type: statute 7, policy 8, procedure 10,
title_ii_plan 11, grant_competition 2. Stubs by cause: a scan with no text layer 1 (policy 2014-04), a PDF whose text layer is letter-spaced 1
(Quick Start Guide to WEIs), a link that answers 404 1 (the Indiana State Plan PDF), a script-only application 1 (511 IAC 11), blank
applications (G8) 3 (the 2025 continuation applications for ABE, IDOC and IELCE).

Hosts and requests of this state (fetch log from the plan page on): `www.in.gov` 39, `wioaplans.dol.gov` 16, `iga.in.gov` 3 (the three Code
title files), `iar.iga.in.gov` 1; 59 requests to the network, 42 further reads answered from the session's cache. HTTP 200 for all but two (404).

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Unified State Plan for PYs 2026-2027 (Mod), the newest the portal shows
  (G9); the forms are merged from 5 nodes (G4). The plan page is watched.
- (b) Statutes: IC 22-4.1-18 (the HSE program) and 22-4.1-20 (adult education), IC 20-30-8.5 (the HSE pilot program for students 16 and
  over), IC 20-43-2-6, IC 20-21-2-11 and IC 20-22-2-11 (the two state schools' adult programs), IC 11-10-5 (education of committed persons).
- (c) Rules: none held. 511 IAC 11 is a stub because the Indiana Administrative Code is a script-only application (corpus 1 issue #121); no
  page read names an administrative rule of adult education or HSE.
- (d) Policy and sub-statutory documents: 8 DWD policies (the newest change of each), 10 procedures (the HSE page and memo, program
  definitions and guidance, the testing guides, the monitoring protocol, the Programs of Excellence metrics).
- (e) Grant competitions: the two PY24 requests for application (ABE and IELCE), read as Word files. The three 2025 continuation applications
  are stubs (blank applications).

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share no sequence. Item b
shares one run of 12 words, item c runs of 11 and 8, the Section 427 assurance one run of 8; item d (IELCE) nine runs (10, 15, 19, 19, 11, 28,
10, 11 and 11 words, 71 eight-word sequences): the state's answer repeats the Guide's wording for the IELCE items it describes. The portal prints
the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- DWD's Active Policies page lists 2017-13 Change 7 (educational functioning level assessment, issued 5/21/2026); the Amplify AE policy page
  still links Change 6, and the HSE policy 2019-01 Change 8 is linked there under another file name from the Active Policies page's file (two
  different PDFs, so the Active Policies page's file is held, a text of 2,324 words). Policy 2013-07's two links are one file.
- Policy 2021-11 (EISE data collection), linked from the Amplify AE page, is rescinded: DWD Memorandum 2025-02 (7/31/2025) lists it and the
  Archived Policies page shows it. It is left out.
- Two requests answered 404: the page-printed link `../abe/files/IndianaStatePlan.pdf` (a dead link on DWD's page; a stub) and
  `.../amplifyae/program-management/grants-and-forms`, an address guessed from the section name (not on any page; the printed address is
  `.../amplifyae/grants-and-forms`).
- The Title 22 file prints chapter 19 as repealed, between the two held chapters; the first slice ends before the chapter-20 heading's first
  section (`22-4.1-20-0.5`).
- The three Code title files are 4.7 MB (Title 22), 8.2 MB (Title 20) and 1.3 MB (Title 11); the snapshots keep the whole title, as corpus 1 does.

## 6. Stubs, and what would lift each

| Stub | Why | Lift |
|---|---|---|
| `in-iac-511-11` | `iar.iga.in.gov` answered HTTP 200 with a 735-byte JavaScript shell; checked once | corpus 1 issue #121 |
| `in-dwd-policy-2014-04` | the PDF is a scan (no text layer) | OCR, or a file with a text layer |
| `in-ae-quick-start-to-weis` | the text layer puts spaces inside words | a clean file, or OCR |
| `in-adult-education-state-plan-pdf` | the page's link answers 404 | DWD repairs the link |
| the three `in-py25-*-continuation-application` | blank applications; G8 holds no blank forms | the owner decides to hold blank forms |

## 7. Owner decisions this state raised

1. Which Indiana Code sections beyond the six chapters and sections held are in scope (the passing mentions are in `left_out`).
2. Whether the blank DWD forms and the 2016-02 Attachment A monitoring template are held (stubs and left out here under G8).
3. Whether the Title II reader (`src/title_ii_plan.py`) replaces Oregon's own module (Oregon's files were not touched).

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14. The notes, the seed lists and the tests say 2026-12-15, the date of the fetch in UTC (the fetch log's first request is 2026-12-15T01:14Z, evening of 2026-12-14 on the machine's local clock). It is one fetch pass; the two dates are the two clocks.

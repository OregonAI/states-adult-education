# Illinois: what `src/states/illinois.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the documents' `retrieved` field shows the toolkit's local date, 2026-12-14). Every fetch was made through
`src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). One host refused a request
(ilga.gov, section 5) and four requests answered 404. This note is the record the header of `src/states/illinois.py` points to.

## 1. The code

**`src/states/illinois.py`** is new, not adapted from corpus 1's file (`src/COPIED.md` and an adapted-file test do not apply): corpus 1's
Illinois readers are for the Perkins plan PDFs and for ilga.gov pages, and this repo cannot reach ilga.gov. Corpus 1's seed list was used
only for leads (its addresses). The module has:

| Piece | What it does |
|---|---|
| `iccb_html_to_text`, `_check_page` | a page of iccb.org (WordPress, Divi): the `<h1>` and `<div id="main-content">`, read by the shared reader; the page is the cited one when its heading is the seed entry's `identity_text` |
| `slice_text`, `_check_rule`, `source_version`, `notes`, `extra_notes` | a Part of the Board's compilation of administrative rules, cut from its heading line (exact; the table of contents prints it with dots) to the first line of the next Part's heading block (its Title line), the running head of the next Part's page dropped; the Part is the cited one when it opens on `PART <n> <TITLE>`; the version is the compilation's month as the running heads print it |
| `to_text`, `check_identity`, `effective_date`, `snapshot`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`) | the sources this corpus holds |

PDFs and Word files use the shared readers. Tests in `tests/illinois/` use real bytes fetched on 2026-12-15: three Board pages, the
compilation (the committed snapshot) and five portal nodes of the 2024-shaped plan.

## 2. Counts

28 seed entries: 22 documents, 2 stubs, 4 watched index pages; 9 `left_out` items. Documents by type: rule 2, procedure 8, grant_competition 1,
title_ii_plan 11. Stubs by cause: refused by the host (TLS chain) 2.

Hosts and requests of this state: `wioaplans.dol.gov` 18 (the plan page and 17 nodes; the home page is counted once for the wave),
`www.iccb.org` 12 (one 404), `excellenceinadulted.org` 12, `www2.iccb.org` 3 (three 404), `www.ilga.gov` 1 (refused). 46 requests. Refusals:
ilga.gov, once, "TLS chain incomplete (server omits its intermediate)"; no challenge or script-only page.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes of the Unified State Plan for PYs 2024-2027, the newest the portal shows
  (G9); the forms are merged from 7 nodes (G4).
- (b) Statutes: none held. ilga.gov refused the request (section 5); 105 ILCS 5/3-15.12 (printed on the Board's page) and 110 ILCS 805 (corpus 1's
  address) are stubs. The adult education sections of the School Code and the Public Community College Act were not looked for.
- (c) Rules: 23 Ill. Adm. Code 1506 (high school diploma for adult learners) and 1507 (the high school equivalency testing program), cut
  from the Board's compilation of December 2026.
- (d) Policy, manuals and other sub-statutory documents: the FY2027 AEFL Provider Manual; the Board's three pages on the State of Illinois
  High School Diploma (the diploma page, students and test-takers, the constitution requirement) and the diploma for adult learners page;
  and the Board's three content standards documents (Language Arts, Mathematics, English Language Acquisition).
- (e) Grant competition: the High School Diploma for Adult Learners Program application memorandum (2019). No AEFLA or IELCE request for
  applications is posted; the Provider Manual says the next competition is in the spring of state fiscal year 2028.

## 4. G6, the pasted-prompt scan

For each of the 17 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share none. Item a
shares one run of 24 words, item b three (8, 30 and 133 words), item c seven (8 to 21 words), item d nine (8 to 29 words), the first
Section 427 node two runs of 9 words and the performance indicators node one of 8 words. The portal prints the answer apart from its
prompt and the mirror holds every answer whole. Item b's run of 133 words is the largest of this wave: the state's answer repeats the
Guide's statement of the required activities.

## 5. Found beyond the research notes

- **ilga.gov is unreachable from this repo.** Its server omits its intermediate TLS certificate and the Fetcher refuses it. Corpus 1
  reaches the host with a reviewed certificate supplement (`_meta/tls-chain`, its PR #90); this repo carries none (docs/research/12).
  No Illinois statute is held until the owner decides. This also leaves the Administrative Code pages of Parts 1506 and 1507 unread on
  ilga.gov; the Board's own compilation is held instead.
- **The Board's rules manual moved.** Corpus 1's address (`/iccb/wp-content/pdfs/manuals/ICCB_SystemRules_Manual.pdf`) answers 404. The
  Board's news page prints the compilation `Community_College_Administrative_Rules_12.26.pdf` (181 pages, December 2026), which holds Parts
  1506 and 1507.
- **The Board's site is spread over two hosts.** The old `www2.iccb.org/adult_ed` pages printed on the students and test-takers page
  answer 404 (three requested); the rest of its old addresses were not requested.
- **Content standards are on the professional development network's site, not the Board's.** `excellenceinadulted.org` is run by the
  Board's professional development contractor (its contact is a contractor address). The three standards PDFs are the Board's (the covers
  name the Board's executive director and staff and the 2012, 2014, 2021 and 2024 dates), hosted there at `/file/<n>` addresses the site
  prints. Their `issuing_body` says so. The Language Arts PDF's page 4 is blank (rendered and checked); the seed names it (`no_text_pages`).
- The authorizing representative the plan names is the Board's Executive Director; the name is kept as the plan publishes it.
- The Mathematics standards' PDF text has one line that begins with the vector norm `||cv||` (PDF page 150); the repository's test against rows that start with spaces before a pipe (`tests/test_no_leading_space_before_a_table_pipe.py`) names that document in its `KEPT` set, which that test provides for a line that is not a table row.
- Illinois differs from Kansas in plan type: Illinois's plan is Unified, so its documents carry no `combined-plan` tag.

## 6. Stubs, and what would lift each

| Stub | Why | Lift |
|---|---|---|
| il-ilcs-105-5-3-15-12 | host refused (TLS chain); not requested after the first refusal | the owner approves a reviewed certificate supplement for ilga.gov |
| il-pcca | host refused (TLS chain) | the same, and the owner names the Act's sections to hold |

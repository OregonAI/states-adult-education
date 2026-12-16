# Alabama: what `src/states/alabama.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). `www.accs.edu` challenged the Python client on every request and the
curl transport answered 200 (30 requests, two of them 404). No refusal. This note is the record the header of `src/states/alabama.py` points to.

## 1. The code

**`src/states/alabama.py`** is new in this corpus (corpus 1 holds Alabama's career and technical education sources only). It has the standard Title II hooks
(the shared `src/title_ii_plan.py`, marker `al-node`) and one reader, `accs_page_to_text`: a page of www.accs.edu (a WordPress theme) is the content of its post
(`div.post-content`), one line per paragraph, heading and list item. The menus, header, footer and sidebars are not read, nor the hidden title, author name and
last-updated stamp the theme prints inside the page for search engines (`rich-snippet-hidden`). The site hides e-mail addresses from robots: the bytes print
`[email protected]`, which is what is written. The PDFs are read by the shared PDF reader.

Tests: `tests/alabama/` (Title II fixtures from real portal nodes, real accs.edu pages, the real PDF of Program Memorandum 26-1).

## 2. Counts

39 seed entries: 30 documents, 3 stubs, 3 watched pages (and 5 `left_out` items). Documents by type: title_ii_plan 11, policy 15 (13 Program Memoranda and 2 web pages),
procedure 3, grant_competition 1, statute 0, rule 0. Stubs by cause: 1 reader refusal (Program Memorandum 26-1), 1 self-assessment form (NRS Data Quality Checklist), 1 blank form
(TIP Testing Request Form, not requested).

Hosts and requests: `www.accs.edu` 30 (HTTP 200 for 28; 404 for `/?page_id=188190` and `/ae-rfp`), `wioaplans.dol.gov` 17 (the home page, the plan page and 15 nodes),
`admincode.legislature.state.al.us` 1 and `alison.legislature.state.al.us` 1 (both 200, JavaScript shells). 49 requests, 49 distinct addresses, all recorded in the seed file
(49 fetched, 49 recorded, reconciled by a script against the file).

## 3. Notices read before holding

The first fetched page of accs.edu prints "© 2024 Alabama Community College System | P.O. Box 302130 Montgomery, AL 36130-2130 | All Rights Reserved." and links
"Privacy Policy" and "Accessibility" (not requested). That is an ordinary copyright footer, not a request not to copy, and the text is not under a licence. The Legislature's pages print
"Copyright © 2026 The Alabama Legislature. All rights reserved." (not held, shells).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), node 585171, the newest the portal shows (G9); the forms are merged from 5 nodes (G4).
- (b) Statutes: none held. The Code of Alabama page (the Legislature's) is a JavaScript shell with no section text.
- (c) Rules: none held. The Alabama Administrative Code page is a JavaScript shell with no rule text. No fetched page prints the address of an adult education rule or statute.
- (d) Agency policy, manuals and other sub-statutory documents: the Division's Program Memoranda page lists 19 rows (five Guidelines and Manuals, 14 memoranda of 2026): 16 held, 3 stubbed (below).
  The GED and High School Diploma Option pages (the 16 and 17 year old rules, the diploma option's eligibility) are held.
- (e) Grant competition: the RFP guidelines for FY 2024 to FY 2028 (grant period October 1, 2024 to September 30, 2028) are held (G8). The competition's own page is dead (404).

## 5. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Ten nodes share no sequence. Item b shares a run of 11 words, item c runs of 18, 9, 12 and 14, item d runs of
44 and 37, and the second Section 427 assurance node one run of 8. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- accs.edu serves two Adult Education sites: `/adult-education/` (the Division's own pages: GED, High School Diploma Option, Program Memoranda, with a 2026-12-14 stamp) and `/adulteducation/` (a second set of pages, linked with `/adultedstaging/` addresses, with the 2024 footer). They word the same topics differently (the diploma option is "at least 19 and 10 credits" on the held GED page and "18 and older" on the HSDO page and the second site). The main-site pages are held; the second site's two are in `left_out`.
- The Division's Program Memoranda page prints the 2026 memoranda only (14) and states they are "official statewide policy"; local providers "shall comply ... as a condition of participation".
- Program Memorandum 26-8 (AI work product standards for Division staff) is held because the page lists it as official policy; its subject is the Division's own work product. Owner decision.
- Program Memorandum 26-13 prints "Effective December 31, 2026": the shared label reader gives 2026-12-31.

## 7. Stubs and what lifts them

- `al-accs-ae-memo-26-1`: the shared PDF reader refuses the file (an unmapped ligature glyph prints as U+FFFD in "Preparation", "Distribution", "Education"). Lift: a reader fix (issue text in the build report) or another copy from the Division.
- `al-accs-ae-nrs-data-quality-checklist`: a self-assessment form with a cover sheet and an improvement plan to complete (G3). Lift: the owner rules it a data manual.
- `al-accs-ae-tip-testing-request-form`: a blank form. No lift needed.

## 8. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC.

# Arkansas: what `src/states/arkansas.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). `dws.arkansas.gov` challenged the Python client on every request and the
curl transport answered 200. No refusal. This note is the record the header of `src/states/arkansas.py` points to.

## 1. The code

**`src/states/arkansas.py`** is new in this corpus (corpus 1 holds Arkansas's career and technical education sources only). It has the standard Title II hooks (the shared
`src/title_ii_plan.py`, marker `ar-node`) and one reader, `dws_page_to_text`: a page of dws.arkansas.gov (WordPress with Elementor) is its content widget
(`elementor-widget-theme-post-content`), one line per paragraph, heading and list item; menus, header, footer and the language links are not read, nor the page title (the
site prints it in another widget). `extra_notes` labels a state repost of a federal file (the `repost` tag) and carries the Word alt-text note (`DOCX_ALT_TEXT`, empty: none
of the four Word files prints alt text). Tests: `tests/arkansas/`.

## 2. Counts

41 seed entries: 34 documents, 1 stub, 6 watched pages (and 7 `left_out` items). Documents by type: title_ii_plan 11, procedure 18, policy 4, grant_competition 1, statute 0, rule 0.
The stub is a blank form (the early post-test waiver).

Hosts and requests: `dws.arkansas.gov` 35 (HTTP 200 for every request), `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Alabama's note),
`www.sos.arkansas.gov` 1, `www.lexisnexis.com` 1. 53 requests, 53 distinct addresses, all recorded in the seed file (53 fetched, 53 recorded, reconciled by a script against the file).

## 3. Notices read before holding

The first fetched page prints "Copyright © 2026 - All Rights Reserved. Arkansas.gov" and links "Privacy Policy" and "Security Policy" on portal.arkansas.gov (not requested). That is an
ordinary copyright footer, not a request not to copy. The English Language Proficiency Standards print "This report is in the public domain. Authorization to reproduce it in whole or
in part is granted."

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), node 585191, the newest the portal shows (G9); the forms are merged from 5 nodes (G4).
- (b) Statutes: none held. The Arkansas Code is published on LexisNexis's site, whose address in corpus 1's seed list answers with a script and cookie shell with no section text.
- (c) Rules: none held. No fetched page prints the address of an adult education rule in the Code of Arkansas Rules. The Program Policies are held as a procedure (see section 6).
- (d) Agency policy, manuals and other sub-statutory documents: the Policies page (six rows), the Information/Forms page (50 rows), the Educational Standards page (17 rows) and the
  GED pages are reconciled row by row in the seed file's `left_out`. Held: 18 procedures, the GED steps document and three GED pages. The blank forms are left out by type.
- (e) Grant competition: the 2024-2028 request for proposal is held (grant period July 1, 2024 to June 30, 2028; G8).

## 5. G6, the pasted-prompt scan

Eleven of the 15 nodes share no eight-word sequence with the node's federal prompt. Item b shares runs of 9 and 8 words, item d runs of 65, 32, 44 and 37, item f one of 11, and the second Section 427 node one of 8.
The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- The Office's program policies are filed as rules in the Arkansas Register (the research leads cite 172.00.18-003 and earlier numbers). The Secretary of State's Register PDF of 2015 was fetched
  and is the 2015 edition of the same Program Policies; the 2018 edition the Office's page links is held, as a procedure. Whether it is the text of rule 172.00.18-003 is not stated on any fetched page.
- Two standards files are the State's reposts of federal publications (the College and Career Readiness Standards for Adult Education, 2013, and the English Language Proficiency Standards for Adult Education, 2016,
  both prepared for the U.S. Department of Education): tagged `repost`, held from the State's address and labelled in the notes (owner decision 7).
- The English Language Proficiency Standards PDF has one page with no text layer, page 96, the back cover with the publisher's logo (read as an image); it is listed in `no_text_pages`.
- The "ELA (CCRS) Official Standards" link on the Educational Standards page is a file titled "ELA Resource Tool for CCR Standards", arranged by TABE level; held under the page's name with the file's title in the entry.
- The LACES Data Dictionary (57,707 words, a 2017 table and column listing of the vendor's system) is fetched and not held: the vendor's schema, not a state instrument.
- The Distance Learning Resources file (PY 2024-2025) is a list of instructional products; fetched and not held.

## 7. Stubs and what lifts them

`ar-oae-early-post-test-waiver-2025-26`: a blank waiver form (no lift needed; not requested).

## 8. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC.

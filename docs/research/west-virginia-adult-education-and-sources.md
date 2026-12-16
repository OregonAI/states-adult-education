# West Virginia: what `src/states/west-virginia.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher`; every request answered 200 and none was refused or challenged. The Title II plan and one section of the code are held: the Department of Education's site prints a notice that stops this corpus from holding its text.

## 1. The code

**`src/states/west-virginia.py`** is new in this corpus. It has the standard Title II hooks (the shared `src/title_ii_plan.py`, marker `wv-node`) and one reader of its own: `code_section_to_text`, a section page of the Legislature's code site
(`code.wvlegislature.gov`), cut from the article's heading to the line before the `Previous` link. Tests: `tests/west-virginia/` (the plan nodes, the section page from a real snapshot, the seed list, and the rule that nothing from the notice host has a snapshot or a document). No Word file is held, so there is no alt-text note.

## 2. Counts

17 seed entries: 12 documents (11 Title II plan items, 1 statute), 4 stubs (all under the Department of Education's notice), 1 watched page, and 7 `left_out` items.

Hosts and requests: `wioaplans.dol.gov` 17 (the home page, the plan page and 15 nodes), `wvde.us` 4 (the Adult Education landing page, the Terms of Use, the Staff Information page and the Student Information page), `code.wvlegislature.gov` 4 (the article's table of contents, the article PDF, the section PDF and the section's own page). 25 requests, 25 distinct addresses, all recorded in the seed file (reconciled by a script against the file).

## 3. Notices

- Department of Education (wvde.us): the Terms of Use (footer link "Terms of Use") print "You may download material displayed on this site for non-commercial purposes only, provided you also retain all copyright and other proprietary notices contained on the materials. You may not use the contents of this site for commercial purposes, without written permission from the West Virginia Department of Education." A non-commercial limit on the text itself: under the notices rule, stop, hold nothing, stub. The first page of the host printed only the link text and an ordinary copyright line.
- Process lapse, disclosed: the Terms page, the Staff Information page and the Student Information page were requested in one call, so the last two were requested before the Terms text had been read. Nothing from them is committed; the bytes are kept outside the repository.
- Legislature (code.wvlegislature.gov): the article page's footer prints only "Copyright © 2026 West Virginia Code" and a note that the sections are updated regularly. An ordinary notice; not a limit on re-publication. The site's pages are held.
- wioaplans.dol.gov: the page footer prints a disclaimer that the content "does not necessarily reflect the views or policies" of the Departments; no limit on copying.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from the Combined State Plan for PYs 2026-2027 (Mod), node 585441 (15 portal nodes, 11 documents; forms merged from 5).
- (b) Statute: held, W. Va. Code §18B-2B-2 (the definition of "Adult basic education"). The article's other sections name adult education in passing and are left out (owner decision: section 6). Chapter 18's adult education provisions have no printed address among the pages fetched (the code site's chapter list is a drop-down menu); not requested.
- (c) Rules: none held. The lead for rule 126 CSR 57 returned only a republisher's addresses; no fetched official page prints an address.
- (d) Agency policy and manuals: stubs, the GED page, the high school equivalency diploma page, the diploma copy request page and the PY 2025 expected performance measures (notice). The distance education and assessment policies and the handbook were not found at an address (the handbook is on Schoology behind a login).
- (e) Grant competition: none held. Three press releases announce Title II funding; no fetched page prints an address for the request for applications.

## 5. G6

Items c (8 words), d (12 and 13) and the Section 427 node (8) share runs of 8 to 13 words with the node's federal prompt. The portal prints the answer apart from the prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- The article's PDFs (`/pdf/18B-2B/`, `/pdf/18B-2B-2/`) carry the Legislature's watermark "WV Legislature" in 108-point letters at 10 percent opacity (the PDF's `pdftohtml` XML declares the font with `opacity="0.098039"`). `pdftotext -layout` writes its letters as stray one- and two-letter lines among the section's lines (`e`, `ur`, `at`, `sl`, `gi`, `Le`, `V`, `W` on page 1 of the section PDF). The shared PDF reader does not drop them, so the sections are held from their own HTML pages (the section's page prints the same words with no watermark), not from the PDFs. Issue text for corpus 1 is in the build report: a PDF whose text layer carries a low-opacity watermark.
- The article's table-of-contents page (`/18B-2B/`) loads its section text by script ("Loading Articles"); it prints each section's address.

## 7. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC. Section 18B-2B-2's page prints the date it was served in its header ("Wednesday, December 16, 2026"), which is not an effective date and is not read.

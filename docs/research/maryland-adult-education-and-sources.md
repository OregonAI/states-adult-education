# Maryland: what `src/states/maryland.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a
challenge), each address once. The state was built across a machine restart; see section 2 for what that does to the fetch log.

## 1. The code

`src/states/maryland.py` is adapted from `OregonAI/states-career-technical-education` `src/states/maryland.py` at a4bc969. The regulations are no longer read from the Library of Maryland Regulations' pages: by the owner's ruling of 2026-12-16 (section 8) they are read from the Division of State Documents' bulk XML by the shared reader `src/open_law_xml.py` (copied unchanged from corpus 1, `src/COPIED.md`), with the checks and the curator note adapted from corpus 1's branch `feat/official-bulk-copies` at `e71e4d0` (`comar_xml_to_text`, `_check_comar`, `_xml_notes`; the chapter's notes are left out, and the order and the `<end of file>` rule carry over). Changed: the hooks also route the portal's Title II nodes to the shared `src/title_ii_plan.py`
(marker `md-node`); `effective_date` and `source_version` return nothing for anything but a plan item; and `labor_page_to_text` is new: it reads the `main` region
(`#mdgovMain`) of a page of the Department of Labor's adult education site, leaving out the menus, the alert banner, the footer and the page script. Corpus 1's
Perkins plan reader is not carried: this corpus holds no Perkins plan. The Department's PDFs and the General Assembly's chapter law are read whole by the shared PDF reader.

Each held Department page was checked against its own main region word by word. Two pages (`gedprep.shtml`, `gedcbteduc.shtml`) print an unclosed paragraph and no
closing `main` tag; their text is complete in the rendered document. The site's e-mail protection prints each e-mail address as "[email protected]"; the text keeps that as served.
Fixtures in `tests/fixtures/maryland/` (real bytes, each equal to a committed snapshot, except that the Title II forms fixtures are single nodes inside the merged forms snapshot):
five portal nodes, two regulations and two Department pages; tests in `tests/maryland/`.

## 2. Counts, hosts and the reconciliation

67 seed entries: 59 documents (title_ii_plan 11, rule 28, policy 15, procedure 1, grant_competition 3, statute 1), 4 stubs (blank forms, procedure), 4 watched pages; 11 `left_out` items.

Addresses recorded in the seed file (entries, bundle nodes, watch entries) by host: `regs.maryland.gov` 31 (28 regulations, the subtitle page and its two chapter pages),
`labor.maryland.gov` 22 plus `www.labor.maryland.gov` 1 (the landing page, requested by the brief's first address), `wioaplans.dol.gov` 18 (the plan page and 17 Title II nodes),
`mgaleg.maryland.gov` 1 (Chapter 608, Acts of 2017). Four of the labor addresses are blank-form stubs that were printed on fetched pages and not requested. `left_out` records, with
status, the addresses requested and not held: `https://labor.maryland.gov/adultliteracy/standards.shtml` (HTTP 404), the brief's second starting point
`https://labor.maryland.gov/gedmd/` (HTTP 200, redirected to the landing page), `https://labor.maryland.gov/aehs/aehshb1406T.pdf` (200, a bill file),
the General Assembly's Education Article section index (200, JSON) and the portal home page (requested once in the New York pass).
No refusal from any host.

**The fetch log for the first part of this state was lost.** The machine was rebooted mid-build and the scratch folder, where the log was kept, was wiped. No request count
is reconstructed here. A new log was started at the resume (`c2-wave3-fetchlog.jsonl` in the run's reports folder, outside this repository). It records 13 requests for Maryland, all HTTP 200,
all made by `src/ingest.py` for addresses the seed file already named: the 13 sources that had no snapshot at the resume (eleven Department pages and PDFs, the continuation grant
page, and Chapter 608). The fetch-and-record reconciliation ("fetched N, recorded N") is therefore proven only for those 13 requests. The address recorded by the pre-restart pass
is each seed entry's `url`, and the committed snapshot of each entry is the page as fetched then. One page, `aeadulthsproposals.shtml`, was requested twice (once before the restart, once at the resume
because its snapshot had not been written); the committed fixture and snapshot are the second copy (the page's script nonce and e-mail tokens differ per request).

## 3. The plan held

The portal's home page maps Maryland plans for 2016, 2018, 2020, 2022 and 2024 and no 2026 plan; the newest is **PYs 2024-2027, a Combined Plan** (plan node 451996). Its 17 Title II
nodes are held as 11 documents (the seven forms nodes merged into `md-title-ii-plan-forms`). The plan's answers print no address of an official Maryland page.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes; the plan page is watched.
- (b) Statutes: Chapter 608, Acts of 2017 (House Bill 1381) held. The Labor and Employment Article sections that COMAR names as authority were not reached (no fetched page printed an address for the Annotated Code); House Bill 1406 of 2016 is a bill file, not held (owner decision below).
- (c) Rules: all of COMAR 09.37.01 (20 regulations) and 09.37.02 (8 regulations) held; chapters 03 to 05 (apprenticeship and reentry grants) judged by title and not fetched.
- (d) Policy, manuals, sub-statutory: 14 Department pages, the assessment practices manual (FY 2026) and the diploma options brochure held; four blank forms are stubs.
- (e) Title II grant competition: the continuation grant notice, the adult high school pilot solicitation page and its solicitation for proposals (sixth release, 2026) held; the FY 26 continuation application is not on the site.

## 5. G6, the pasted-prompt scan

Item b (490476) shares runs of 12, 11, 13, 8, 42 and 84 words with its prompt; item c (490761) one run of 49 words; item d (491046) one of 8; the indicators node 493326 one of 8.
No other Maryland node shares a run of 8 words. Every answer is mirrored whole; no removal rule was written.

## 6. Found beyond the research notes

- The Library of Maryland Regulations publishes one regulation per page, and its chapter pages print every regulation's address.
- The Department's instructional standards link (`standards.shtml`), printed on every page of its section menu, answers 404.
- The Education Article's section index is JSON with 1,931 section numbers and no titles, so adult education provisions cannot be found by scanning it.

## 7. Owner decisions this state raised

1. Whether a bill file (House Bill 1406 of 2016, the task force and standards for adult high schools, printed with its committee amendments and a blank chapter number) belongs in the corpus.
2. Whether to name an address for the Annotated Code's Labor and Employment Article (Sections 11-807, 11-808, 11-902(b), 11-903), the authority of COMAR 09.37.
3. Whether blank forms (four stubs) and the State Board of Education's COMAR 13A.03.02.09D (a script-only search page) are to be held.

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, which may be 2026-12-14 (the machine's local clock) for pages fetched before the restart and
2026-12-15 for the 13 fetched after it.

## 8. The ruling of 2026-12-16: the 28 regulations from the official bulk download

`regs.maryland.gov` prints "Please do not scrape. Instead, bulk download the CC BY-NC-SA 4.0 HTML or XML or CC0 HTML or XML". The owner ruled that such a site is read from the bulk
download it points to and that no page of it is requested again. COMAR 09.37.01 (20 regulations) and 09.37.02 (8) are now the two files `us/md/exec/comar/09/37/01.xml` and `02.xml` of
github.com/maryland-dsd/law-xml-codified at commit 24036759808448b5626880d37ff6ab49d16b06e8 (published 2026-06-19; its `license.md` says the content "will be dedicated to the public domain under the CC0 1.0 license 180 days
after publication", that is from 2026-12-16 by that promise, which the owner's ruling relies on), each regulation a document made as a slice of its chapter file. Fetched once each through the Fetcher with the licence file (4 requests).
The two files are byte-identical (git blob hash) on the repository's branch `publication/2026-12-10`, so the text is also the current text.

What changed from the earlier branch's documents: nothing in the law's words. The 28 texts were compared line by line with the earlier texts: after the three lines the page printed above
the chapter (the Code, the title, the subtitle) and the computed lists of cross references (8 regulations had one) are set aside, all 28 are identical. The chapter-level Authority and
Administrative History notes of the XML are not read, as the pages did not print them. The 31 other documents (the 11 Title II items, 19 Department of Labor pages and PDFs, Chapter 608)
are taken over byte for byte; the forms document's title was the placeholder `FORMS-TITLE` and is now the portal's headings (as in the four states whose Section 427 nodes are questions).
No snapshot, text or fixture from `regs.maryland.gov` is in this repository, and the three watch entries on the site are gone.

Reuse terms of `labor.maryland.gov` (read offline in the held pages): the 16 held pages (and the text of the 3 PDFs) print no copyright, reuse or terms-of-use statement for their own words; their footer links are About Us, Privacy Notice, Posters
and MPIA. The only copying words are in the assessment practices manual (`md-assessment-practices-manual-fy26`): "Assessment materials are copyrighted and shall not be duplicated", which is about the published
tests (CASAS, TABE) that programs buy, not the manual. No term forbids copying these documents, so none was stubbed. The General Assembly's chapter law prints no notice that this corpus holds.

# District of Columbia: what `src/states/district-of-columbia.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher`; every request answered 200 and none was refused or challenged. The District's Title II agency is the Office of the State Superintendent of Education (OSSE); its plan is a Unified plan.

## 1. The code

**`src/states/district-of-columbia.py`** is new in this corpus. It has the standard Title II hooks (the shared `src/title_ii_plan.py`, marker `dc-node`) and one reader of its own: `osse_page_to_text`, a page of osse.dc.gov, read as the page's title (the `h1` with the id `page-title`) and the lines of its `article`, up to the links the page ends with (`Related Content:`, `Related Services:`, `Attachment(s):`). Its PDFs go through the shared PDF reader. Tests: `tests/district-of-columbia/` (the plan nodes, three real pages as fixtures, the seed list, the notices rule, and a check that no held text has a word with its ligature letters dropped). No Word file is held, so there is no alt-text note.

## 2. Counts

41 seed entries: 26 documents (11 Title II plan items, 1 rule, 5 policies, 7 procedures, 2 grant competition documents), 12 stubs, 3 watched pages, and 6 `left_out` items. Stubs by cause: reader defect or refusal 3 (the assessment policy v. 6.0 and guidance letter OGL-AFE 1-2025 write `ti` as a space; the distance education policy is refused by the ligature check), blank forms and templates 8 (the competition's application form, evidence tables and three workbooks; two screening forms; the GED letter of endorsement), notice of the Council's code site 1 (not requested).

Hosts and requests: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in West Virginia's note), `osse.dc.gov` 28, `dc.gov` 1 (the District's Terms and Conditions). 45 requests, 45 distinct addresses, all recorded in the seed file (reconciled by a script against the file).

## 3. Notices

- Council of the District of Columbia (code.dccouncil.gov): prints "Please do not scrape. Instead, bulk download the HTML or XML." (recorded in corpus 1's notes and in the instructions for this pass). No page of the host was requested; the section is a stub. The bulk download is the route the host offers; whether to use it is the owner's decision.
- The District's portal (dc.gov, osse.dc.gov): the Terms and Conditions of Use print "Except for third party content that is copyright protected or for content otherwise noted, content on this site is licensed under a Creative Commons Attribution 3.0 License." An open licence that allows re-publication with attribution; each document cites its source address, and the notes of each page document and of each PDF served from osse.dc.gov name the licence. The Terms speak of the content of the site; whether a PDF attachment is covered by that sentence, or is content "otherwise noted", is not stated on the page: an owner decision (the notes say only that the file is served from osse.dc.gov and quote the Terms). Read before any page of the Office beyond its first.
- Federal-source content (wioaplans.dol.gov): no limit on copying.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from the Unified State Plan for PYs 2026-2027 (Mod), node 585216 (15 portal nodes, 11 documents; forms merged from 5).
- (b) Statute: held, D.C. Official Code § 38-2608, from the Council's bulk XML (section 7).
- (c) Rules: held, 5-A DCMR chapter 84 (GED testing), from the Office's own copy of its 2016 Notice of Final Rulemaking: no fetched page prints the Register's address, and a later amendment would not be in the file. Left out: 5-E DCMR 2203 (K-12 graduation units).
- (d) Agency policy and manuals: held, the data collection and reporting policy, guidance letter OGL-AFE 1-20, the digital literacy chart, the three IET standards documents (2018), the GED exceptions guidance (PDF and page), the GED pages and the online proctoring memo. Stubbed: the assessment policy v. 6.0 and OGL-AFE 1-2025 (reader defect), the distance education policy (refusal), the blank forms.
- (e) Grant competition: held, the FY26 request for applications (110 pages) and the reference guide v. 2.0; stubbed, its five blank forms.

## 5. G6

The District pastes the federal prompt into its answers more than the other states of this wave: item b shares seven runs of 8 to 17 words with the node's prompt, item d seven runs of 8 to 24 words, item c two (8 and 10), and the Section 427 pointer one (8). The portal prints the answer apart from the prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- The assessment policy in force is v. 6.0 (effective July 1, 2025), not the v. 4.0 of the lead, and the providers' page lists the distance education policy of August 2019 (v. 1.1) as current. A guidance letter (OGL-AFE 1-2025) updates the assessment policy.
- Two PDFs lose letters in the shared reader: in `OGL-AFE 1-2025` and in the assessment policy v. 6.0 a ligature glyph with no mapped letters is written as a space (`Educa on`, `Le er`). The ligature check of the copied reader does not catch it (it tests glyphs that are mapped to a letter). Issue text for corpus 1 is in the build report.
- The host obscures e-mail addresses in its pages' bytes (`[email protected]`); the mirror holds what the bytes print.
- OSSE's pages repeat their content under two addresses (a node number and a path); the seed addresses are the ones the fetched pages print.

## 7. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC. The GED exceptions guidance prints "Issued Oct. 1, 2024"; the age waiver page says the guidance "takes effect on this day" without a label the shared reader reads, so its `effective_date` is empty and the date is in its text.

## 7. The ruling of 2026-12-16: § 38-2608 from the Council's bulk download

`code.dccouncil.gov` prints "The codes and laws on this website are in the public domain. Please do not scrape. Instead, bulk download the HTML or XML." (recorded by corpus 1; this corpus
read no page of the host). The owner ruled that such a site is read from the bulk download it points to. The stub `dc-code-38-2608` is lifted: the section is the file
`us/dc/council/code/titles/38/sections/38-2608.xml` of github.com/DCCouncil/law-xml-codified at commit 16f4863fb21ba899769dd630c2f2c3747a599c16 (the branch
`publication/2026-05-23.2026-12-15`; the plain `law-xml` repository is the 2016 base text, not the code in force), one request through the Fetcher, read by `src/open_law_xml.py` (corpus 1's reader,
unchanged). `code_xml_to_text` and `_check_statute` in `src/states/district-of-columbia.py` are adapted from corpus 1's same file on branch `feat/official-bulk-copies` at `e71e4d0`. The file is identical, by git blob hash, to the branch's; the repository holds no licence file at that commit, so the note quotes the site's notice and says the repository has none.

**A defect of the shared reader, found here.** The file ends its annotations with `<annotation app="2016-10-08" doc="D.C. Law 21-160" eff="2016-10-08" path="§4042" target-path="§7b" type="History"/>`:
empty, with no `prefix` attribute. The reader (corpus 1's `_annotation`) writes an empty History annotation only when it has a `prefix`, and otherwise returns nothing, silently. So the credit line lacks this
amendment (the Law Library page printed it as an amendment of 2016 with a register cite the file does not hold). The reader is not forked: the seed entry names the annotation
(`unwritten_history`), the curator note says the credit line lacks it, and a test finds every such annotation in the file by another path and fails if the seed does not name each. The fix is
corpus 1's: an empty History annotation with no words and no prefix should be written from its attributes, or refused.

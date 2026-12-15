# Connecticut: what `src/states/connecticut.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the toolkit stamps `retrieved: 2026-12-14`, see section 7). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's
User-Agent, per-host rate limit, curl transport on a challenge). Two hosts refused the Fetcher (section 5); every other request answered 200. This note is the
record the header of `src/states/connecticut.py` points to.

## 1. The code

**`src/states/connecticut.py`** is a new file, modelled on corpus 1's file at `a4bc969`, none of whose functions is carried: corpus 1's statute-page reader
and Perkins plan reader serve sources this corpus cannot read (the General Assembly's host refuses the Fetcher) or does not hold. So there is no adapted-file test.

| Part | Why |
|---|---|
| `portal_page_to_text` | the Department's task pages on portal.ct.gov are a page title and a block of tabs; each tab is a page at its own address: the reader keeps the page title and the tab's block, one line per paragraph, heading, list item and table row, and names a tab other than Overview `<page title>: <tab>` |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes` | the `title_ii_plan` branches (the shared `src/title_ii_plan.py`, marker `ct-node`) and the Department pages |

PDF, Word and Excel sources use the shared readers. Tests: `tests/connecticut/` (Title II plan fixtures from real portal nodes; three real task pages; a scan of every
held Connecticut page for the reader defect of corpus 1 issue #145, text set directly inside a list, which found none).

## 2. Counts

78 seed entries: 53 documents, 20 stubs, 5 watched index pages; 8 `left_out` items. Documents by type: title_ii_plan 11, policy 1, procedure 40, grant_competition 1.
Stubs by cause: the General Assembly's host refuses the Fetcher (TLS chain incomplete) 8 (the General Statutes sections the Department cites), scanned pages with no text
layer 8 (the policy forum files), blank forms 4. Left out by reason: index pages, short link-list tabs, lists and data reports, other agencies' and federal pages.

Hosts and requests (fetch log from the plan page on): `portal.ct.gov` 85, `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Ohio's note),
`www.cga.ct.gov` 1 (refused), `eregulations.ct.gov` 1 (refused): 103 requests, 103 distinct addresses, all recorded in the seed file (103 fetched, 103 recorded,
reconciled by a script against the file).

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Unified State Plan for PYs 2026-2027 (Mod), the newest the portal shows (G9); the forms are merged from 5
  nodes (G4). The plan page is watched.
- (b) Statutes: eight General Statutes sections (10-5, 10-67, 10-69, 10-70, 10-71, 10-71a, 10-73a, 10-73b) are stubs: the host refuses the Fetcher.
- (c) Rules: none held; the Regulations site refuses the Fetcher (403) and no regulation is printed on any page fetched.
- (d) Agency policy and sub-statutory documents: the CCS Assessment Policies and Guidelines (fiscal year 2026-2027); 40 procedures; the state grant, monitoring, GED and diploma pathway pages.
- (e) Grant competition: the PEP eligibility page held; no request for proposal is printed on any page fetched.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share no sequence. Item b shares eight runs (8, 9, 10, 10, 13, 8, 49 and 84
words), item c three (8, 14 and 10), item d eleven (66, 10, 20, 8, 14, 8, 34, 37, 11, 47 and 38), the first Section 427 node one of 8. The portal prints the answer apart from its prompt and the mirror
holds every answer whole.

## 5. Found beyond the research notes

- `www.cga.ct.gov` answers the Fetcher with a TLS error (the server omits its intermediate certificate). The toolkit's remedy is a reviewed chain supplement at
  `_meta/tls-chain/www.cga.ct.gov.pem`; corpus 1 holds one, this corpus does not, and adding one is the owner's decision (it is also a file outside this wave's list). Nothing was done to get past the refusal.
- `eregulations.ct.gov` answers HTTP 403.
- The Department's adult education section is `portal.ct.gov/sde/services/adult-education`, reached from the Department's home page; corpus 1's career and technical education page prints no link to it.
- Operational memoranda number themselves oddly: the September 2018 and September 2017 memoranda both print `01-18`, the January 2017 one prints `03-17`, and the page lists dates that differ from
  the memoranda's (the page's March 30, 2020, June 12, 2020 and January 7, 2016 are the memoranda's March 20, 2020, June 3, 2020 and October 7, 2015). The documents are titled with their printed subject and printed date.
- The PEP grants (multi-year, by request for proposal, plan node 600026) have no request for proposal on any page fetched.
- Connecticut's authorizing representative node prints a name, title and email, kept as published (G5).

## 6. Stubs and what lifts them

All 20 are in the seed file with `stub_reason`. General Statutes: a reviewed TLS chain supplement. Scanned forum files: OCR the owner approves, or a text copy. Blank forms: lifted only if the owner decides to hold blank forms.

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14 (its own date for the fetch); the first requests of this wave were logged at
2026-12-15T06:09Z, so the stamp and the note's date differ by one day.

# Iowa: what `src/states/iowa.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/iowa.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ia-node`), reads a page of Iowa Workforce Development (`workforce.iowa.gov`) or the Department of Education (`educate.iowa.gov`),
which share one Drupal theme, as the `<article class="node">` without the theme's sidebar (`iowa_page_to_text`; a page with no article is refused), and reads the version of a Legislature PDF: the running header of an Administrative Code chapter names the supplement ("IAC 5/14/25"), the page footer of the Iowa Code
names the edition ("Iowa Code 2026"). PDFs are read whole by the shared reader. Fixtures in `tests/fixtures/iowa/` (real bytes): five portal nodes, two pages, two Code PDFs and one Administrative Code chapter; tests in `tests/iowa/`.

## 2. Counts, hosts and the reconciliation

23 seed entries: 22 documents (title_ii_plan 11, policy 4, statute 2, rule 2, grant_competition 2, procedure 1), no stubs, 1 watched page; 11 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 10 single nodes, 5 forms nodes; the home page is counted in Georgia's note) | 200 each |
| `workforce.iowa.gov` | 8 (3 starting pages, 5 pages they link) | 200 each |
| `educate.iowa.gov` | 2 (the HSED page, the alternative pathways guide) | 200 each |
| `www.legis.iowa.gov` | 6 (five rule and Code PDFs and the dated 281-32 lead) | 200 each |

**Reconciliation: fetched 32, recorded 32.** No host refused a request. No notice against copying was found in the page bytes.

## 3. The plan held

The portal's home page maps Iowa plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Unified Plan** (plan node 585256; no `combined-plan` tag). Its 15 Title II nodes are held as 11 documents.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: Iowa Code chapter 259A (HSE diplomas) and 84A.19 (adult education and literacy programs).
- (c) Rules: 871-76 and 281-32, both whole. **The brief's 877-32 is replaced**: the Workforce Department's own page still prints the 877-32 address (IAC 8/23/23), but the chapter now in force is 871-76 (IAC 5/14/25), which prints "[Prior to 5/14/25, see Workforce Development Board, State[877] Ch 32]". Chapter 877-32 was requested, read and not held.
- (d) Policy and manuals: three Workforce Department pages, the Education Department's HSED page and its alternative pathways Implementation Guide. The assessment policy, Coordinator Handbook and standards are on an "Employment and Training Hub" that no fetched page links: recorded in `left_out`, not stubs (no address exists).
- (e) Grant competition: the grants page and the FY 2026 competition page (July 1, 2025 to June 30, 2027); the Notice of Funding Opportunity is on the Hub (no address) and the application site is iowagrants.gov (not requested).

## 5. G6, the pasted-prompt scan

Item c (615181) shares one run of 17 words with its prompt; item d (615466) runs of 14, 11 and 13; the Section 427 node (617461) one of 8. No other Iowa node shares a run of 8 words; four nodes print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The dated 281-32 address in the brief and the undated one the Workforce Department prints serve the same bytes ("IAC 12/10/25"); one is held, at the printed address.
- The Education Department's HSED page lists its alternative pathways forms as a series of PDF files; all are blank forms and left out.
- The 281-32 text still refers to "877-Chapter 32" for the definition of an adult education and literacy program, as published.

## 7. Owner decisions this state raised

1. Whether the Department of Workforce Development will publish an address for its Assessment Policy, Coordinator Handbook, standards and Notice of Funding Opportunity (they are on the Employment and Training Hub).
2. Whether the brief's 877-32 reference should be corrected to 871-76 in any ticket that names it.

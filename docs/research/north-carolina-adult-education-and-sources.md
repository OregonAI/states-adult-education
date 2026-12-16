# North Carolina: what `src/states/north-carolina.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/north-carolina.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `nc-node`) and cuts a rule of the State Board of Community Colleges Code from the System's one PDF of the whole Code (546 pages) by section range
(`slice: {section_start, section_end_before}`): the hook finds each heading on a line of its own, so the table of contents (whose entries end in dot leaders) is never mistaken for the section, and refuses a range the Code does not print. The guides and manuals are PDF or Word files read whole by the shared readers.
The module reads no page of the System's site (section 5). Fixtures in `tests/fixtures/north-carolina/` (real bytes): five portal nodes, the Code PDF, a one-page memo PDF, a Word file and a page with accordions; tests in `tests/north-carolina/`.

## 2. Counts, hosts and the reconciliation

28 seed entries: 20 documents (title_ii_plan 11, rule 2, policy 3, procedure 4), 7 stubs (6 pages, 1 PDF), 1 watched page; 10 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 10 single nodes, 7 forms nodes; the home page is counted in Georgia's note) | 200 each |
| `www.nccommunitycolleges.edu` | 6 (home, numbered memo page, Academics, State Board Code, Title II, Providers' Hub) | 200 each |
| `nccommunitycolleges.edu` | 4 (the four pages the Title II page links) | 200 each |
| `wordpress.nccommunitycolleges.edu` | 10 requested by hand, plus 9 repeat requests by the ingester (below) | 200 each |

**Reconciliation: 38 distinct addresses fetched, 38 recorded** (47 requests). The nine extra requests are a lapse of mine: I fetched the Code and the eight guides into scratch to read them, and then ran the ingester before copying the bytes into `_meta/snapshots/`, so it requested each again (the Code twice, once per slice). Every extra answered 200 and returned the same size; the repeat is in the log marked `"via": "ingest"`. No host refused a request and none printed a notice against copying.

## 3. The plan held

The portal maps North Carolina plans for 2016 to 2024; the newest is **PYs 2024-2027, a Unified Plan** (node 452061; no `combined-plan` tag). Its 17 Title II nodes are held as 11 documents: the Section 427 statement is four nodes, so the forms document merges seven nodes, and there is no separate compliance pointer.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes.
- (b) Statutes: none. The Code cites G.S. 115D (the community colleges' whole statute); no chapter is adult education by title and no fetched page links one.
- (c) Rules: 1D SBCCC subchapter 200 (Basic Skills) and 1E SBCCC subchapter 500 (Adult High School Equivalency Test Fees), as slices. 1A SBCCC subchapter 400 (appeal of the 2018-2021 Title II awards) is printed as REPEALED eff. May 1, 2025 and not held.
- (d) Policy and manuals: seven documents held (Providers' Guide, Assessment Manual, release memo, Adult High School guide, MPHSE guidelines, Transition manual, monitoring guide). Stubs: the IET Playbook and six site pages.
- (e) Grant competition: none held; no fetched page prints the 2025-2029 request for proposals by address.

## 5. What could not be read

- **The System's pages keep the body of every accordion only in embedded JSON** that the browser draws; the rendered text omits it. The Title II page, the Providers' Hub, Adult Secondary Education, Performance and Accountability, Professional Development and Federal Programs Monitoring are stubs, not partial mirrors. The fixture `ase-page-with-accordions.html` shows an accordion heading and its body only in the block.
- **The IET Playbook** (41 pages, 9.4 MB): the shared PDF reader refuses it for a character no font maps (U+FFFD near "The IET has curren").
- The Assessment Manual's page 3 is blank (rendered and checked) and is listed in `no_text_pages`.

## 6. G6, the pasted-prompt scan

Item b runs of 9 and 8 words; item c one of 15; item d five runs (65, 32, 36, 44 and 37 words); the first Section 427 question and the indicators one of 8 each. The other nodes share none. Every answer is mirrored whole.

## 7. Owner decisions this state raised

1. Whether corpus 1 or the shared reader should read the System site's embedded accordion JSON; until then six pages stay stubs.
2. The IET Playbook needs a shared PDF reader fix (a glyph map) or a Word copy.
3. Two 2.4 MB snapshots of the same Code PDF are committed (one per slice), as the slice design requires one snapshot per id.

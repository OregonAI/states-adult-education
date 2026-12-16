# Alaska: what `src/states/alaska.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/alaska.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ak-node`) and nothing else. There is no page, PDF or rule reader because nothing else is held (section 3). Fixtures in `tests/fixtures/alaska-state/` (real bytes): five portal nodes; tests in `tests/alaska/`.

## 2. Counts, hosts and the reconciliation

23 seed entries: 11 documents (all title_ii_plan, from 15 nodes; the plan is a Combined Plan, so each carries the `combined-plan` tag), 11 stubs (all on the Department of Labor and Workforce Development's hosts), 1 watched page; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page and 15 nodes; the home page is counted in Nevada's note) | 200 each |
| `jobs.alaska.gov` | 1 (the landing page) | 200 |
| `labor.alaska.gov` | 2 (the copyright and terms pages that the landing page's footer links) | 200 each |

**Reconciliation: fetched 19, recorded 19.** No host refused a request.

## 3. The notice, and why nothing from the Department's hosts is held

The first page of the adult education site (`jobs.alaska.gov/aae/`) prints a footer with "Terms of Use" and "Copyright Info". The Copyright Statement (`https://labor.alaska.gov/copyright.htm`) says: "Documents distributed in an electronic manner (e.g., Adobe Acrobat documents .pdf; ... hypertext markup language .htm, .html; etc.) are not to be altered or manipulated (largely or in part) and then republished or reposted through any medium without department approval. Non-approved alteration of our original materials beyond "fair use" under the Copyright Act and reposting or duplication of our electronic documents or files is expressly prohibited." The brief's rule for a host that puts its text under terms that are not open for re-publication is to stop at once, hold nothing from it, stub the instruments with the printed words quoted, and list it as an owner decision. That is what was done: 11 stubs, each quoting the statement, and nothing more requested from `jobs.alaska.gov`, `labor.alaska.gov` or `dol.alaska.gov`. The bodies of the three pages fetched are kept outside the repository with the fetch log and are not committed as snapshots.

## 4. The plan held

The portal maps Alaska plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585176). Its 15 Title II nodes are held as 11 documents. Four later nodes (641891 and following) are Vocational Rehabilitation forms and were not requested.

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes and (c) rules: none held. The starting list found no adult education statute or rule at the legislature's site; corpus 1's `akleg.gov` addresses are career and technical education law.
- (d) Policy and manuals: 10 stubs on the Department's hosts (the notice).
- (e) Grant competitions: the grant resources page is a stub (the notice).

## 6. G6, the pasted-prompt scan

Counting method: a run is a stretch of whitespace-separated tokens with their punctuation attached, so a count by words alone can differ.

Item b (614816) shares runs of 9, 8, 12, 39, 13 and 36 words with its prompt; item c (615101) 8, 8 and 15; item d (615386) 8, 8, 13, 19, 24, 18, 10 and 12; the Section 427 node (617381) 8. The other nodes share no run of 8 words. Every answer is mirrored whole.

## 7. Owner decisions this state raised

1. Whether the Department's Copyright Statement bars an unaltered text mirror (its first sentence bars altered republication; its second joins alteration with reposting or duplication), and whether to ask the Department for approval. Eleven stubs wait on it, among them the program's policies, the HSE page, the content standards and the grant resources page.
2. The Alaska Statutes and Administrative Code sections on adult education and the GED are not identified: the pages that would name them are the Department's own.
8. Not an owner decision but a snag for later waves: `tests/test_copied_readers.py` lists `tests/fixtures/alaska` as a directory of corpus 1's copied fixtures (`COPIED_FIXTURE_DIRS`), so a state fixture folder of that name fails the shared test. Alaska's fixtures are in `tests/fixtures/alaska-state/`. The shared test was not edited.

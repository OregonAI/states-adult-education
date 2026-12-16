# Delaware: what `src/states/delaware.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log and every fetched body were kept from the first request, outside this repository.

## 1. The code

`src/states/delaware.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `de-node`) and reads a chapter of the Delaware Code Online from its title block (`<div id="TitleHead">`) and code body (`<div id="CodeBody">`); a page with no code body is refused. The chapter's list of section links, the navigation, the search form and the footer are not read. The request for proposals is a PDF read whole by the shared reader. No effective date or version is recorded for the Code or the request. Fixtures in `tests/fixtures/delaware/` (real bytes): five portal nodes and the chapter; tests in `tests/delaware/`.

## 2. Counts, hosts and the reconciliation

22 seed entries: 13 documents (title_ii_plan 11, statute 1, grant_competition 1), 7 stubs (policy 3, rule 1, grant_competition 3), 2 watched pages; the `left_out` list records every fetched address.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Maine's note) | 200 each |
| `delcode.delaware.gov` | 3 (chapter 1 subchapter III, the Title 14 index, chapter 24) | 200 each |
| `bidcondocs.delaware.gov` | 1 (the request for proposals) | 200 |
| `education.delaware.gov` | 1 (the Adult Education landing page, a lead) | **403, Cloudflare managed challenge** (curl transport challenged too) |

**Reconciliation: fetched 21, recorded 21** (Delaware's own addresses). Nothing was requested from `archive.regulations.delaware.gov`.

## 3. The plan held

The portal's home page maps Delaware plans for 2016 to 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585211; `combined-plan` tag). Its 15 Title II nodes are held as 11 documents.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: 14 Del. C. chapter 24 (Prison Educational Unit). Chapter 1 subchapter III (the state's assessment and diploma sections) was fetched and left out as general K-12 (G13).
- (c) Rules: none held as in force; rule 915 (James H. Groves High School) is a stub because its only address is the archive's.
- (d) Policy and manuals: three stubs on the Department's challenged host (ABE and GED, Groves, prison education).
- (e) Grant competition: the request for proposals DOE26008-ABE held (contract term July 1, 2026 to June 30, 2030); three blank appendices stubbed by type.

## 5. G6, the pasted-prompt scan

Item d (615421) shares runs of 10, 8 and 8 words with its prompt, the Section 427 statement (617416) and its pointer (617701) one of 8 each. No other Delaware node shares a run of 8 words; four print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Code's Title 14 index lists no chapter on adult education or equivalency by title; the one chapter on the education of adults in custody is chapter 24.
- The request's contents list names Appendices A to C (blank subgrant forms); the leads' addresses for them were not requested.

## 7. Owner decisions this state raised

1. Whether the Department's host (Cloudflare managed challenge on every request, as in corpus 1) may be fetched another way, or the Department asked how it wants an automated reader to reach its adult education pages.
2. Whether rule 915 may be held from the archive copy (this build holds nothing from the archive as current) or the live address of the rule be supplied.
3. Whether the three blank subgrant appendices should be held (stubbed by type under G8).

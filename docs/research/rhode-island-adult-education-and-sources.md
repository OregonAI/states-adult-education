# Rhode Island: what `src/states/rhode-island.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log and every fetched body were kept from the first request, outside this repository.

## 1. The code

`src/states/rhode-island.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ri-node`) and reads a section of the General Laws on the General Assembly's server (a LexisNexis export whose head holds the XML namespace declarations) from its `<body>` (`section_page_to_text`; a page with no body is refused). No effective date or version is recorded for a section: the page prints its history, no edition. Fixtures in `tests/fixtures/rhode-island/` (real bytes): five portal nodes and two sections; tests in `tests/rhode-island/`.

## 2. Counts, hosts and the reconciliation

32 seed entries: 29 documents (title_ii_plan 11, statute 18), 1 stub (policy), 2 watched pages; the `left_out` list records every fetched address.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 17 nodes; the home page is counted in Maine's note) | 200 each |
| `webserver.rilegislature.gov` | 19 (chapter index, 18 sections) | 200 each |
| `ride.ri.gov` | 1 (the Adult Education and GED page, a lead) | **403, Cloudflare managed challenge** (curl transport challenged too) |

**Reconciliation: fetched 38, recorded 38.** Corpus 1 recorded the same challenge from the Department's other host name; nothing more was requested from it.

## 3. The plan held

The portal's home page maps Rhode Island plans for 2016, 2018, 2022 and 2024 (no 2020 and no 2026 map entry); the newest is **PYs 2024-2027, a Combined Plan** (plan node 452106; `combined-plan` tag). Its 17 Title II nodes are held as 11 documents (the forms group is seven nodes).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes.
- (b) Statutes: all 18 sections of the Adult Education Act (16-63-1 to 16-63-18), one document per section.
- (c) Rules: none held; no printed address.
- (d) Policy and manuals: one stub, the Department's Adult Education and GED page (challenged).
- (e) Grant competition: none found at a printed address.

## 5. G6, the pasted-prompt scan

Item c (490871) shares one run of 46 words with its prompt, item f (492011) one of 9, the indicators (493436) one of 8. No other Rhode Island node shares a run of 8 words; four print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The leads' lowercase `statutes` path for section 16-63-8 is not used; the chapter index prints `Statutes` for every section and those addresses are the ones requested.
- 16-63-18(b) directs the Board to adopt a rule waiving the fees for the equivalency tests; no rule address is known.

## 7. Owner decisions this state raised

1. Whether the Department's host (Cloudflare managed challenge, as in corpus 1) may be fetched another way, or the Department asked how it wants an automated reader to reach its Adult Education and GED page, assessment, enrollment and goal-setting policies, and grant competition documents.

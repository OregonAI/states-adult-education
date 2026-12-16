# New Hampshire: what `src/states/new-hampshire.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log and every fetched body were kept from the first request, outside this repository.

## 1. The code

`src/states/new-hampshire.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `nh-node`) and reads a page of the General Court (`gc.nh.gov`, `www.gc.nh.gov`), a statute section or the Word-exported rule chapter, from its `<body>` (`gc_page_to_text`; a page with no body is refused). No effective date is recorded for a statute section or a rule: each provision prints its own history. Fixtures in `tests/fixtures/new-hampshire/` (real bytes): five portal nodes, one statute section and the rule chapter; tests in `tests/new-hampshire/`.

## 2. Counts, hosts and the reconciliation

24 seed entries: 14 documents (title_ii_plan 11, statute 2, rule 1), 7 stubs (all on the Department of Education's host: 2 policy, 1 procedure, 4 grant competition), 3 watched pages; the `left_out` list records every fetched address.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Maine's note) | 200 each |
| `gc.nh.gov`, `www.gc.nh.gov` | 5 (rule chapter, two statute sections, two tables of contents) | 200 each |
| `www.education.nh.gov` | 1 (the Bureau of Adult Education landing page, a lead) | **403, refused** |

**Reconciliation: fetched 22, recorded 22.** The 403 is the only refusal; corpus 1 recorded the same refusal on 2026-12-04, so, as this build's rule is one request to a host that refuses or challenges it, nothing more was requested from the Department.

## 3. The plan held

The portal's home page maps New Hampshire plans for 2016 to 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585326; `combined-plan` tag). Its 15 Title II nodes are held as 11 documents.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: RSA 186:61 and 186:62. No other adult education, equivalency or literacy section is listed by title in Title XV.
- (c) Rules: Ed 700 whole (Ed 701 to Ed 704; the lead's "Ed 704 (GED)" is a part of this chapter).
- (d) Policy and manuals: stubs for the Department's two equivalency pages and the 2023 data and assessment appendix (host refused).
- (e) Grant competition: four stubs at the leads' addresses (host refused).

## 5. G6, the pasted-prompt scan

Item d (615536) shares runs of 8, 10 and 12 words with its prompt, the Section 427 statement (617531) one of 8. No other New Hampshire node shares a run of 8 words; four print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The rule chapter's page is a Word export: the document properties (author, dates) sit in the head, and spaces inside headings are non-breaking spaces; the reader takes the body only.
- The lead's host `gencourt.state.nh.us` is the older name of `gc.nh.gov`; the held pages are the `gc.nh.gov` ones.

## 7. Owner decisions this state raised

1. Whether the Department of Education's host (`education.nh.gov`, 403 to the fetcher in this run and in corpus 1's) may be fetched with another approach, or the Department asked how it wants an automated reader to reach its equivalency pages, data and assessment policy and grant competition documents. Until then the Department's instruments are stubs.

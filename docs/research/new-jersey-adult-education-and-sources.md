# New Jersey: what `src/states/new-jersey.py` is, what was found beyond the research notes, what could not be found

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit). The fetch log was kept from
the first request and reconciled against `_meta/sources/new-jersey.yml` by address (section 2).

## 1. The code

`src/states/new-jersey.py` holds: the Title II hooks (the shared reader `src/title_ii_plan.py`, marker `nj-node`); and a reader for the pages of the Department of
Education's Adult Education section on `www.nj.gov` (inside `main`, the row that holds the page and its first column, which is the text column whose width class differs from
page to page; the aside beside it, the State's menus, the side menu, the breadcrumb and the footer are not read; the identity check is that the first line is the seed title).
The PDF and Word documents go through the shared readers. Tests: `tests/new-jersey/` (the Title II fixture the spec requires is five real portal nodes in
`tests/fixtures/new-jersey-title-ii/`; two real pages in `tests/fixtures/new-jersey/`; neither Word file prints a table's alt text, checked by a test).

## 2. Counts, hosts and the reconciliation

28 seed entries: 22 documents (title_ii_plan 11, policy 2, rule 1, grant_competition 2, procedure 6), 2 stubs (a form, a 2011 statute printout), 4 watched pages; 8 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 Title II nodes) | 200 each |
| `www.nj.gov` | 17 | 200 each |
| `nj.gov` | 1 | 200 (the grant questions and answers) |

**Reconciliation: fetched 34, recorded 34.**

## 3. The plan held

The portal's home page maps New Jersey plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (node 585331). The 15 Title II nodes
were copied from the plan page. Its Section 427 pointer node says compliance is described in the Notice of Grant Opportunity, Section XI, pages 11 and 12, which is held.

## 4. Done-check, the five classes

(a) 11 documents from 15 nodes. (b) None held: no fetched page prints an address for the New Jersey Statutes; N.J.S.A. 34:15C is a stub (a LexisNexis printout of 2011). (c) N.J.A.C. 6A:20 held whole.
(d) The FY27 assessment policy, notice WD-PY25-5 and six Unit of Adult Education pages held; the blank forms are listed by address. (e) The FY26 Notice of Grant Opportunity (state fiscal years 2026 to 2030) and its questions and answers held.

## 5. G6 (prompt text pasted into the answers)

Item b a run of 41 words, item c runs of 15 and 10, item d runs of 8 and 21, the first Section 427 node a run of 8.

## 6. Notices

`www.nj.gov` prints "Copyright (c) State of New Jersey, 1996-" beside a Legal Statement and Disclaimers link that was not requested: an ordinary copyright footer, recorded.

## Beside-column text

The reader keeps a page's first column, and also the "Advisory" card of a beside-column when a page holds one: on `nj-njdoe-pathways-overview` it prints that no state-authorized test vendor or the Department recognizes online correspondence testing programs, held nowhere else. The rest of the beside-column (the GED Testing Service vendor box) is not read.

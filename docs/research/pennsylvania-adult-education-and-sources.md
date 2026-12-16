# Pennsylvania: what `src/states/pennsylvania.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`; the fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/pennsylvania.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `pa-node`) and reads a page of the Department of Education on pa.gov (Adobe Experience Manager theme): the page's heading (`cmp-hero__title`) and its content section (`section.agencypage-content`), so the menu, search script, modal and footer are left out; a page with no content section is refused. PDFs (the policy manual sections, the guidelines, the grant documents, the Act) are read whole by the shared reader. Fixtures in `tests/fixtures/pennsylvania/` (real bytes); tests in `tests/pennsylvania/`.

## 2. Counts, hosts and the reconciliation

59 seed entries: 54 documents (policy 29, grant_competition 12, title_ii_plan 11, statute 1, procedure 1), 1 stub (22 Pa. Code section 4.72), 4 watched pages; 11 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 10 single nodes, 5 forms nodes; the home page is counted in Georgia's note) | 200 each |
| `www.pa.gov` | 45 (11 pages, 34 PDFs) | 200 each |
| `www.pacodeandbulletin.gov` | 2 | 200 each (see the notice below) |
| `www.legis.state.pa.us` | 1 (redirected to the General Assembly's page for Act 143) | 200 |
| `www.palegis.us` | 1 (the Act's PDF) | 200 |

**Reconciliation: 65 fetched, 65 recorded.**

## 3. The notice on the Pennsylvania Code host

`www.pacodeandbulletin.gov` prints on each page: "No part of the information on this site may be reproduced for profit or sold for profit." That is a non-commercial restriction. Per the wave rule, nothing is held from the host and 22 Pa. Code section 4.72 is a stub quoting the words. **I requested two pages (the chapter 4 table of contents and section 4.72) before reading the footer**, a lapse: the bytes are in my scratch folder only, never committed. Owner decision: whether "for profit" permits a free corpus to hold the text, or the Legislative Reference Bureau's permission is sought.

## 4. The plan held

The portal maps Pennsylvania plans for 2016 to 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (node 585381; `combined-plan` tag). 15 Title II nodes held as 11 documents.

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: Act 143 of 1986 (Pennsylvania Adult and Family Literacy Education Act) from the General Assembly's PDF.
- (c) Rules: 22 Pa. Code section 4.72 is a stub (notice). No other rule is adult education by title and none was requested.
- (d) Policy and manuals: the 2026-27 guidelines, the IELCE content guide, 19 policy manual sections (C.100, C.130 as pages; 17 as PDFs), the monitoring tool and rubric, competencies, indicators of program quality, the IELCE checklist and four Department pages.
- (e) Grant competitions: 12 PDFs of the competitions in force (see the seed for the cycles). The Grants page labels four competitions "Closed" (applications closed); whether the top-level Tutoring and Section 243 competitions' grant periods have begun could not be decided from the page.

## 6. G6, the pasted-prompt scan

Item b runs of 10, 11 and 9 words; item c one of 10; item d runs of 14, 11 and 9; the Section 427 assurance node one of 8. Others none. Every answer is mirrored whole.

## 7. Owner decisions this state raised

1. The Pennsylvania Code notice (section 3).
2. Whether to hold the older cycles of the Tutoring, Section 243 and Federal State Leadership competitions (ended grant periods, left out under G8).
3. The Division's policy manual A, B and E series and the 2025-26 guidelines are not on any fetched page or are an earlier edition; none was requested.

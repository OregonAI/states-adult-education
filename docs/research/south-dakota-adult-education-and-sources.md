# South Dakota: what `src/states/south-dakota.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`, each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/south-dakota.yml`.

## 1. The code

`src/states/south-dakota.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `sd-node`) and reads two kinds of page: the Department of Labor and Regulation's (`<article id="secondarycontent">`) and the Department of Education's GED page (`<section id="content">`, which includes the accordion blocks the browser folds). The PDFs are read whole by the shared reader. Fixtures in `tests/fixtures/south-dakota/` (real bytes): five portal nodes and the two pages; tests in `tests/south-dakota/`.

## 2. Counts, hosts and the reconciliation

30 seed entries: 24 documents (title_ii_plan 11, policy 8, procedure 2, grant_competition 3), 2 stubs (SDCL 13-27-1.4 and 13-27-3), 4 watched pages; 11 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Montana's note) | 200 each |
| `dlr.sd.gov` | 13 | 200 x 11; 404 x 2 (an HSE page and a fact sheet, both leads) |
| `www.sd.gov` | 1 (the state portal's Disclaimer article) | 200 (script-built, title only) |
| `doe.sd.gov` | 8 (GED page, Online Disclaimer page, six PDFs) | 200 each |
| `sdlegislature.gov` | 3 | 200 each (two script shells, one print form of an unrelated chapter) |
| `boardsandcommissions.sd.gov` | 1 | 200 |

**Reconciliation: fetched 42, recorded 42.**

## 3. Notices read

The first page of `dlr.sd.gov` printed "Copyright (c) 2016 South Dakota Department of Labor & Regulation" and a Disclaimer link; that link (an article of the state portal at `www.sd.gov`) was fetched before the second request to the host. The article is built by script, so the fetched page holds only its title ("South Dakota Online Disclaimer and Limitation of Liability"). The footer and the title name a liability disclaimer, not a restriction on copying, so the host was not stopped. The first page of `doe.sd.gov` printed "(c) 2026 South Dakota Department of Education" and an "Online Disclaimer and Limitation of Liability" link; that page was fetched before the next request and disclaims accuracy and liability only. **Owner decision:** none, but the Department of Labor's own disclaimer text could not be read by the fetcher; if the owner wants it read, it needs a script-rendering reader.

## 4. The plan held, and who runs Title II

The newest plan the portal maps is **PYs 2026-2027 (Mod), a Combined Plan** (node 585401), held as 11 documents from 15 nodes with the `combined-plan` tag. The eligible agency is the Department of Labor and Regulation (the plan's authorizing representative node, the Title II RFP and the agency's pages agree). The Department of Education runs the GED program and is the issuing body of its own documents.

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents.
- (b) Statutes: stubs only. The Legislature's section pages are script shells (HTTP 200, title "Loading"). SDCL 13-27-1.4 and 13-27-3 (GED testing at 16 and in alternative instruction) are stubs. The one print-form lead the brief gave (chapter 13-3) is the Secretary of Education's duties and mentions adult education once, so it is out by subject. No print-form address of another section was printed by an official page, so none was composed.
- (c) Rules: none found.
- (d) Policy and manuals: the agency's adult education page, the Title II annual narratives of PY2022 and PY2021, the Department of Education's GED page, the 16 or 17 year olds' flyer, the FAQ, the quick facts, the Harnessing guide and the two ordering instructions. The WIOA Manual (which holds Title I and one-stop policies) has no Title II policy; its policy 5.38 serves Title I participants pursuing the GED and is out by subject (Title I is in no corpus). The ABE/ESL standardized testing policy (a 2018 revision) was not linked as current by any page read and was not requested.
- (e) Grant competition: RFP 26RFP19640 (due May 1, 2026), its rubric and the Responses to Written Inquiries.

## 6. G6, the pasted-prompt scan

Item b shares runs of 9 and 8 words with its prompt, item c one of 14, item d runs of 10, 8, 11, 12, 12, 11, 10 and 10, the Section 427 node one of 8. The others share none; four nodes print no prompt apart from the heading. Every answer is mirrored whole.

## 7. Found beyond the research notes

- The agency's "AEL Program Providers" page is a directory of providers with telephone numbers: left out by type.
- The Legislature's print form (an address under `/api/Statutes/`) is UTF-16 without a byte-order mark; the toolkit's HTML reader would have to detect it before any such page could be held.
- The two Title II annual narratives are each a year's own report, not editions of one document.

## 8. Owner decisions this state raised

1. Whether a script-rendering or print-form reader for `sdlegislature.gov` is wanted (it would lift the two stubs and let a statute class be built for the state).
2. Whether the Title II annual narratives (reports, not instruments) belong in the corpus as policy.

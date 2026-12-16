# Colorado: what `src/states/colorado.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`; the fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/colorado.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `co-node`) and reads one Department of Education Word file with the shared reader. It adds one thing: the State Assessment Policy prints "Effective July 1st, 2024" on its title page, a form the shared label reader does not read (the ordinal day), so the module reads that line. Fixtures in `tests/fixtures/colorado/` (real bytes); tests in `tests/colorado/`.

## 2. Counts, hosts and the reconciliation

16 seed entries: 12 documents (title_ii_plan 11, policy 1), 3 stubs (2 rules, 1 page), 1 watched page; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 10 single nodes, 7 forms nodes; the home page is counted in Georgia's note) | 200 each |
| `www.cde.state.co.us` | 1 | 200 (a Word file) |
| `ed.cde.state.co.us` | 1 | 403, Cloudflare managed challenge, not retried |
| `coloradosos.gov` | 7 | 200 x6; 500 for one truncated address (below) |

**Reconciliation: 27 fetched, 27 recorded.** One of the seven Secretary of State requests went to a truncated address (`.../NumericalCCRDocList.do?deptID`) because my fetch helper split the printed address at its first equals sign; it answered 500, was not repeated, and the correct printed address was then fetched once. It is recorded in the seed as an error of mine.

## 3. The plan held

The portal maps Colorado plans for 2016 to 2024; the newest is **PYs 2024-2027, a Combined Plan** (node 451916; `combined-plan` tag). 17 Title II nodes held as 11 documents (forms: seven nodes, the Section 427 statement is four).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes.
- (b) Statutes: none; no fetched page prints an address for a chapter on an official host.
- (c) Rules: 1 CCR 301-2 (HSE examination program, current version effective 01/30/2016) and 1 CCR 301-98 (Adult Education and Literacy Grant Program, effective 12/30/2023) are stubs: the Secretary of State's pages list them, but the PDF link is a script (`OpenRuleWindow`) and prints no address; building one from the script would be a composed address.
- (d) Policy: the 2024-25 State Assessment Policy held (the address the brief gave serves a Word file). Newer editions could not be checked.
- (e) Grant competition: none; the Current Grantees page is behind a Cloudflare challenge (403).

## 5. G6, the pasted-prompt scan

Item b one run of 11 words; item c one of 49; item d five (65, 32, 35, 44, 37); the indicators one of 8. Others none. Every answer is mirrored whole.

## 6. Owner decisions this state raised

1. The Department's host `ed.cde.state.co.us` challenges the Fetcher (the same block corpus 1 met): a request to the Department to lift it, or the owner supplying its pages, would reach the handbook, policies and grant competition.
2. The Secretary of State's rule PDFs need an address a page prints; whether the script-built `GenerateRulePdf.do` address may be used is the owner's call (it was not fetched).

# Nebraska: what `src/states/nebraska.py` is, what was found beyond the research notes, what could not be found

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit; the Department of
Education's host challenges the Python client on every request and the curl transport completes it, ADR-0018). The fetch log was kept from the first
request and reconciled against `_meta/sources/nebraska.yml` by address (section 2).

## 1. The code

`src/states/nebraska.py` holds: the Title II hooks (the shared reader `src/title_ii_plan.py`, marker `ne-node`); a reader for the pages of the Department's
Adult Education and GED section (`www.education.ne.gov`: the block `primary-content`, then the "Updated <date>" line the page prints below it, which is the
`source_version`; the identity check is that the page's heading is the seed title); and a reader for a section of the Revised Statutes
(`www.nebraskalegislature.gov`: the block `statute`: the number, the heading, the text and the Source notes; the identity check is that the first line is the
section's number). A statute gets no `effective_date` from the shared reader (the `Effective Date:` its Source notes print is the amending act's). Tests:
`tests/nebraska/` (the Title II fixture the spec requires is five real portal nodes in `tests/fixtures/nebraska-title-ii/`; four real pages in
`tests/fixtures/nebraska/`).

## 2. Counts, hosts and the reconciliation

29 seed entries: 22 documents (title_ii_plan 11, statute 9, policy 1, procedure 1), 2 stubs (blank forms), 5 watched pages; 10 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 17 Title II nodes) | 200 each |
| `www.education.ne.gov` | 8 | 200 each but one 404 (the 2024-25 assessment policy lead); each challenged and completed by curl |
| `www.nebraskalegislature.gov`, `nebraskalegislature.gov` | 10 | 200 each (the Chapter 79 index is 1.1 MB, watched, not held) |
| `www.nebraska.gov` | 2 | 200, an 803-byte page of the tracker's script application (not a PDF) |
| `cap.nebraska.gov` | 1 | 200 (an agency directory entry) |

**Reconciliation: fetched 39, recorded 39.**

## 3. The plan held

The portal's home page maps Nebraska plans for 2016 and 2024; the newest is **PYs 2024-2027, a Combined Plan** (node 452031). The 17 Title II nodes were copied from
the plan page.

## 4. Done-check, the five classes

(a) 11 documents from 17 nodes. (b) Nine sections of Chapter 79 held from the Legislature's site; the section addresses are the ones its own Chapter 79 index
prints. (c) No rule: the rules site is script-loaded, the two rule-tracker leads are script pages, and no fetched page prints a rule's address. (d) The GED retake
policy and the diploma letter held; the 2024-25 assessment policy lead is HTTP 404; two blank forms stubbed. (e) None: the Grant Resources page says the
Department is not accepting applications.

## 5. G6 (prompt text pasted into the answers)

By 8-word runs against the portal's federal prompts: item b runs of 9 and 11 words, item c 9 and 17, item d 9, 10 and 9, the first Section 427 question one of 22,
the performance indicators one of 8.

## 6. Notices

The Legislature's footer prints "Copyright (c) Nebraska Legislature, all rights reserved." beside a Disclaimer link that was not requested: an ordinary copyright
notice, recorded (owner decision: whether it limits mirroring the statutes). The Department's footer prints no copyright or terms statement.

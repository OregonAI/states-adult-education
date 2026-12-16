# Wisconsin: what `src/states/wisconsin.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit). The fetch log was kept
from the first request and reconciled against `_meta/sources/wisconsin.yml` by address (section 2).

## 1. The code

`src/states/wisconsin.py` holds: the Title II hooks (the shared reader `src/title_ii_plan.py`, marker `wi-node`); and a reader for one section of the
Administrative Code on `docs.legis.wisconsin.gov` at its single-section address (`?view=section`): the block `document`, without the cross-reference labels and the
Up and Down navigation, and refusing a page whose navigation prints a link to load more (a window of a chapter). The WTCS documents are PDFs read by the shared PDF
reader. Tests: `tests/wisconsin/` (the Title II fixture the spec requires is five real portal nodes in `tests/fixtures/wisconsin-title-ii/`, plus the node that prints no
answer; two real Legislature pages in `tests/fixtures/wisconsin/`).

## 2. Counts, hosts and the reconciliation

39 seed entries: 26 documents (title_ii_plan 11, policy 2, rule 1, grant_competition 5, procedure 7), 6 stubs, 7 watched pages; 11 `left_out` items.
Stubs by cause: window of a chapter 1 (TCS 3), scan 1, tool to fill in 3, size and scope 1.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 17 Title II nodes) | 200 each |
| `mywtcs.wtcsystem.edu` | 24 | 200 but one 404 (the 2026-27 assessment policy lead) |
| `docs.legis.wisconsin.gov` | 10 | 200 each; all but one are windows of a chapter |
| `www.wtcsystem.edu`, `wtcsystem.edu` | 3 | 200 |
| `dpi.wi.gov` | 1 | refused, HTTP 403 (not worked around) |

**Reconciliation: fetched 56, recorded 56.**

## 3. The plan held

The portal's home page maps Wisconsin plans for 2016, 2018, 2020, 2022 and 2024; the newest is **PYs 2024-2027, a Combined Plan** (node 452161). Of its 17 Title II nodes, the
Authorizing or Certifying Representative (node 492921) prints only "Narrative not saved yet.", which the shared reader refuses; the other 16 are held as 11 documents.

## 4. Done-check, the five classes

(a) 11 documents from 16 nodes. (b) None: the Legislature's statute pages are windows of a chapter and no page fetched prints a whole-chapter address. (c) PI 5.03
held; Chapter TCS 3 stubbed. (d) The 2026-27 assessment policy, four AEFLA guides and manuals, two integrated education and training documents, the NRS approval table and Table G
held; four stubs. (e) The 2025-2029 Grant Guidelines, the FY2027-28 continuation guide and three funding charts held.

## 5. G6 (prompt text pasted into the answers)

Item a is one run of 38 words (its whole answer is the federal prompt); item b a run of 174 of 208 words; items c, d and a Section 427 question and the indicators runs of 8 to 12.

## 6. Issue text for corpus 1 (reader defect: windows and glyphs)

Title: Chapter pages on docs.legis.wisconsin.gov serve a window, and the chapter PDF prints quotation marks as X and Y.

Body: `https://docs.legis.wisconsin.gov/code/admin_code/tcs/3` is the address the Legislature prints for Chapter TCS 3, but the page holds only the lines from the
start as far as TCS 3.05 (2) (its last printed navigation link is `/code/admin_code/tcs/3/05/2?down=1`, and a hidden link `/scroll/down/60/code/admin_code/tcs/3` loads the rest). A reader
that mirrors a chapter needs to follow the page's printed `down=1` links until none is left and join the fragments, or read the chapter PDF (`ch. TCS 3.pdf`), which prints two columns
of running text, hyphenates line ends and prints each opening and closing quotation mark as the letters X and Y ("XEmployed part-timeY"), so it cannot be mirrored without a repair that needs proof.
Statute chapters (`/document/statutes/38.04(4)(a)`) behave the same.

## 7. Notices

The WTCS pages print "(c) 2026 Wisconsin Technical College System. All rights reserved." beside a Legal link that was not requested; ordinary copyright, recorded (owner decision whether it limits mirroring the guidance). The Legislature's code pages print "Published under s. 35.93, Stats." and no copyright or terms statement.

## Left out of the forms document

Node 492921 (Authorizing or Certifying Representative) prints only "Narrative not saved yet." and is not held; the forms document's notes say so. The subjects of the Wisconsin high school equivalency (HSED/GED) and re-entry pages, which the rulings of 2026-12-14 put in scope, were left out (dpi.wi.gov answered HTTP 403): an owner decision to revisit.

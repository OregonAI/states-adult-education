# North Dakota: what `src/states/north-dakota.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`, each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/north-dakota.yml`.

## 1. The code

`src/states/north-dakota.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `nd-node`). The Legislature's two PDFs are read whole by the shared reader, so the module holds no other reader; it says in the notes that each section of the Administrative Code chapter prints its own History line and that no single effective date is recorded. Fixtures in `tests/fixtures/north-dakota/` (real bytes): five portal nodes; the PDFs are tested from the committed snapshots; tests in `tests/north-dakota/`.

## 2. Counts, hosts and the reconciliation

18 seed entries: 13 documents (title_ii_plan 11, statute 1, rule 1), 2 stubs (the Department's Road to Success manual and GED page), 3 watched pages; 10 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Montana's note) | 200 each |
| `www.nd.gov` | 2 (the Department's Adult Education Resources/Links page and its Copyright page) | 200 each; the host was then stopped |
| `ndlegis.gov` | 5 (Century Code table of contents, Disclaimer page, chapter 15.1-26, chapter 67-17-01, Administrative Code table of contents) | 200 each |

**Reconciliation: fetched 23, recorded 23.**

## 3. The notice on the Department's host (owner decision 1)

The first page fetched from `www.nd.gov/dpi` printed "Copyright © 2026 North Dakota Department of Public Instruction" and the footer links "Copyright" and "Disclaimer". The "Copyright" link was fetched next, before any other request to that host. It reads: "All web pages and other files on the North Dakota Department of Public Instruction (NDDPI) website are copyrighted by NDDPI. The material is for the noncommercial use of the education communities and general public. The fair use guidelines of the U.S. copyright statutes apply to all material on the NDDPI website." Under the notices rule that is a noncommercial-use statement for the text itself, so the build stopped on the host: nothing from it is held, no snapshot of its two pages is committed, and the Department's instruments (the Road to Success manual, the GED testing page, both leads from a web search) are stubs with the words quoted. **Decision needed:** whether a state agency's public policy documents are held despite such a notice (the same question as South Carolina in wave 6), or whether the Department is asked for permission.

## 4. The plan held, and who runs Title II

The portal maps North Dakota plans for 2016 to 2026; the newest is **PYs 2026-2027 (Mod), a Unified Plan** (node 585351; no `combined-plan` tag). Its 15 Title II nodes are held as 11 documents. The plan itself says, in item b: "The North Dakota Department of Public Instruction (NDDPI) serves as the administrative/fiscal agent for Title II Adult Education and Family Literacy Act (AEFLA)." The authorizing representative node holds only the federal lobbying certification text with no organization, as research note 06 found.

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: NDCC chapter 15.1-26, Adult Education (whole). The Century Code table of contents prints no other chapter on adult education, equivalency or literacy (chapter 15-46 is printed as repealed).
- (c) Rules: NDAC chapter 67-17-01, Adult Education Programs (whole). No rule on GED testing is printed in the Administrative Code table of contents.
- (d) Policy and manuals: stubs, under the notice (Road to Success, GED testing page). The Department's resources page, fetched before the notice was read, is a directory and is left out.
- (e) Grant competition: none; no address was found, and the grant system is an application site.

## 6. G6, the pasted-prompt scan

Item c shares runs of 8, 23, 18, 8 and 11 words with its prompt; item d runs of 8, 15, 19, 10, 13 and 18; the Section 427 node one of 8; the representative node one of 509 words (the answer is the federal lobbying certification itself). Others none; four nodes print no prompt apart from the heading. Every answer is mirrored whole.

## 7. Found beyond the research notes

- The Administrative Code table of contents prints chapter 67-17-01 at `/information/acdata/pdf/`; the lead's `/prod/acdata/pdf/` address serves the chapter too and is the one held.
- The Century Code table of contents is one 9.5 MB page; it is watched but should not be fetched for anything else.

## 8. Owner decisions this state raised

1. The Department of Public Instruction's noncommercial-use notice (section 3).
2. Whether the Department will publish an address for its assessment policy; no fetched page printed one.

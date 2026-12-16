# Montana: what `src/states/montana.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge; none was needed), each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/montana.yml`.

## 1. The code

`src/states/montana.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `mt-node`), reads the Office of Public Instruction's page as the `<main id="siteContent">` without its navigation and its row of link cards (`opi_page_to_text`; a page with no such content area is refused), and reads a section page of the Montana Code Annotated as the section text and its History (`mca_section_to_text`; a page with neither is refused). PDFs are read whole by the shared reader. Fixtures in `tests/fixtures/montana/` (real bytes): five portal nodes, the OPI page and two Code sections; tests in `tests/montana/`.

## 2. Counts, hosts and the reconciliation

33 seed entries: 29 documents (title_ii_plan 11, statute 9, procedure 6, policy 1, grant_competition 2), 2 stubs, 2 watched pages; 10 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 19 (home page, plan page, 17 nodes; the home page is counted here for wave 8) | 200 each |
| `opi.mt.gov` | 4 (the HSE and ACE page, the same page at a second lead address, the Health Science "MT HSE Website", one lead) | 200 x3; 404 x1 (the HiSET Resources lead, not retried) |
| `opifiles.mt.gov` | 7 (PDFs) | 200 each |
| `mca.legmt.gov` and `archive.legmt.gov` | 11 and 1 | 200 each |
| `rules.mt.gov` | 1 | 200, a script shell of 894 bytes |
| `swib.mt.gov` | 3 (PDFs) | 200 each |

**Reconciliation: fetched 46, recorded 46.** No host refused a request. No fetched page printed a notice against copying: the Legislature's pages carry a disclaimer that the Internet version is a research tool and the printed Code prevails; the Office's footer prints its address; PDFs print none.

## 3. The plan held, and who runs Title II

The portal maps Montana plans for 2016, 2018, 2020, 2022 and 2024; the newest is **PYs 2024-2027, a Combined State Plan** (node 452026; `combined-plan` tag), with no 2026 entry. Its 17 Title II nodes are held as 11 documents (forms: seven nodes, the Section 427 statement is four). The plan names the Office of Public Instruction: the representative node reads "Montana State Office of Public Instruction", with the representative titled "Adult Education State Director". The 2025-26 assessment standards and the 2026 competition notices (the lead search's results) are issued by the Montana Department of Labor and Industry: the notice reads "Data and Operations Bureau (DO) of Workforce Services Division (WSD) within Montana Department of Labor & Industry (MTDLI)". No fetched page says that Title II moved; the documents say whose they are.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes.
- (b) Statutes: MCA part 7 (20-7-701, 702, 703, 704, 705, 711, 713, 714) and 20-7-131 (HSE diploma). 20-7-712 is printed "Repealed" in the 2025 Code; the lead's address for it is the old edition and was not requested.
- (c) Rules: stub. The address the OPI page prints for the Administrative Rules of Montana on HSE testing serves a script shell. The rule text (ARM 10.66.111 to .114) is printed inside the held handbook.
- (d) Policy and manuals: the OPI HSE page, the HSE Handbook and the Options Guidelines 2026-2027, the test-center instructions, the HiSET/GED comparison, the Options statement, and the Department of Labor and Industry's Assessment Standards 2025-2026; one picture-only PDF is a stub.
- (e) Grant competition: the May 2026 competition notice and its August 2026 re-release (corrections only).

## 5. G6, the pasted-prompt scan

Item c shares one run of 11 words with its prompt; item d four (8, 26, 10, 19); one Section 427 question node one of 8; the indicators one of 8. Other nodes none; four nodes print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Office's page moved: both starting addresses (the educators path and the student-resources path) are sent to `https://opi.mt.gov/Innovative-Learning/CTAE/Adult-Community-Education` and serve the same bytes; the seed keeps the address requested.
- "MT HSE Website" on the page is the Health Science Education teacher site, not high school equivalency; it is left out.
- The Office's 17 and 18 year old information sheet is half a blank form; left out by type, its rule text is in the handbook.
- The lead for MCA 20-7-712 pointed at a section the 2025 Code prints as repealed.

## 7. Owner decisions this state raised

1. Whether the Department of Labor and Industry now runs Title II (its notices and standards say so) while the 2024 plan and the HSE page are the Office of Public Instruction's: both are recorded under their own issuer; a 2026 plan modification, when the portal shows one, will settle it.
2. Whether the Administrative Rules of Montana on HSE testing can be reached some other way than the Secretary of State's script page (it is a stub; the handbook holds the text).

# Missouri: what `src/states/missouri.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge), each address once. The fetch log was kept from the first request and reconciled against `_meta/sources/missouri.yml` by address (section 2).

## 1. The code

`src/states/missouri.py` is adapted from `OregonAI/states-career-technical-education` `src/states/missouri.py` at a4bc969. Taken unchanged (each hashed in
`tests/missouri/test_missouri_adapted_file.py` against corpus 1's text): the Revisor's section-page reader (`statute_html_to_text`) and its identity check, and the
Code of State Regulations chapter-PDF rule reader (`rule_pdf_to_text`, `_rows`, `_paragraph_end`, `_paragraphs`, `_history`, `_check_rule` and their constants, `FRAME` among them); `_rows` is corpus 1's at a693ccf, which passes the recorded ligature clearances to the toolkit's reader.
Changed: the hooks now also route the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `mo-node`); `effective_date` and `source_version` return nothing for a plan item,
a statute or a Department page; and `dese_page_to_text` is new: it reads the content region of a dese.mo.gov page (`div.region-content`: the title block and the page's own blocks), leaving out the menus, search form,
footer, the hidden notice block and the sidebar. Corpus 1's Perkins plan and guidance readers (`_INVISIBLE_PAGES`, `_irc_note`, `_PLAN_IMAGE_PAGES`) are not carried: this corpus holds no Perkins plan.

Each held Department page was checked against its own content region word by word (the region's words are all in the text; image alt text is added). Nothing is lost to the html reader's list-text defect (corpus 1 issue #145) in these pages.
Fixtures in `tests/fixtures/missouri/` (real bytes): five portal nodes, RSMo 161.094, two Department pages and the 24-page chapter 500 PDF; tests in `tests/missouri/`.

## 2. Counts, hosts and the reconciliation

32 seed entries: 22 documents (title_ii_plan 11, statute 4, rule 1, policy 6), 4 stubs, 6 watched pages; 10 `left_out` items.
Documents by type: title_ii_plan 11, statute 4, rule 1, policy 6, procedure 0, grant_competition 0. Stubs: 5 CSR 20-200.310 (rule), the AEL Policy and Procedure Guide (policy), the FY27 grant allocations listing (grant_competition), the HSE age waiver application (procedure, blank form).

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 Title II nodes; the home page was fetched once in the New York pass) | 200 each |
| `dese.mo.gov` | 13 (nine pages, two wrapper pages, two PDFs) | 200 each |
| `revisor.mo.gov` | 8 (three chapter pages, five section pages) | 200 each |
| `www.sos.mo.gov` | 3 (Title 5 index, chapter 200 PDF, chapter 500 PDF) | 200 each |

**Reconciliation: fetched 40, recorded 40.** No refusal. Each is a `url`/`bundle_urls` of an entry, a watch entry, or named in a `left_out` item with its status.
`tests/missouri/test_missouri_seed_and_fixtures.py` checks the structure.

## 3. The plan held

The portal's home page maps Missouri plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585306).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes; the plan page is watched.
- (b) Statutes: RSMo 161.093, 161.094, 161.227, 167.275 held; chapters 161, 167, 178 reconciled by section title. Chapter 217 (corrections) and other chapters were **not reached** (no fetched page printed their addresses).
- (c) Rules: 5 CSR 20-500.320 held; 5 CSR 20-200.310 (the HSE rule) is a stub because the shared PDF check refuses chapter 200's font (possible ligature), a clearance that is the owner's.
- (d) Policy, manuals, sub-statutory: six Department pages held; the AEL Policy and Procedure Guide is a stub (invisible text layer); manuals, checklists and blank forms listed in `left_out`, not requested.
- (e) Title II grant competition: **no announcement found**; the FY27 allocations listing (the outcome) is a stub.

## 5. G6, the pasted-prompt scan

Item b (614946) one run of 9 words; item c (615231) runs of 8 and 10; item d (615516) runs of 10, 9 and 10; the Section 427 node 617511 one of 8. No other Missouri node shares a run. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Department shows every PDF inside a wrapper page; the PDF's address is the one the wrapper prints (`/sites/g/files/zuston521/...`). Two of its PDFs (the policy guide and the allocations listing) carry an invisible text layer that the shared reader refuses.
- The HSE rule is 5 CSR 20-200.310; chapter 500 still lists it as 20-500.330 with "(Moved to 5 CSR 20-200.310)".
- The Department's page https://dese.mo.gov/college-career-readiness/adult-education-literacy/adult-student-services redirects to the adult education page.

## 7. Owner decisions this state raised

1. Whether to review and record a ligature clearance for chapter 200's font (`_meta/ligature-clearances.yml`, not carried here), which would let 5 CSR 20-200.310 be held.
2. Whether the Department's invisible-text PDFs (policy guide, allocations) may be read page by page with a clearance, as corpus 1 did for its two guidance PDFs.
3. Whether to name a corrections education statute chapter, the Department's manuals and the grant financial management page for a later pass.

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14 (the machine's local clock). The notes, the seed list and the tests say 2026-12-15 (UTC), the date of the fetch
in UTC (the Missouri requests ran 07:11Z to 07:16Z). One fetch pass; the two dates are the two clocks.

# Wyoming: what `src/states/wyoming.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher`, each address once. The fetch log was kept from the first request, outside this repository, and every address it holds is in `_meta/sources/wyoming.yml`.

## 1. The code

`src/states/wyoming.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `wy-node`) and reads the Commission's pages (`<div id="main-content">`, the page's content without the site's navigation tree, which is in the markup of every page). The policies, the handbook and the scoring policy are PDFs read whole by the shared reader. Fixtures in `tests/fixtures/wyoming/` (real bytes): five portal nodes and two pages; tests in `tests/wyoming/`.

## 2. Counts, hosts and the reconciliation

59 seed entries: 39 documents (title_ii_plan 11, policy 12, procedure 15, grant_competition 1), 16 stubs (by cause: 1 reader refusal, 11 Google Drive or Docs viewer files, 2 script-shell rules chapters, 1 script-shell statutes page, 1 handbook chapter whose snapshot trips the repo's placeholder gate), 4 watched pages; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Montana's note) | 200 each |
| `communitycolleges.wy.edu` | 33 (7 pages, 26 PDFs) | 200 each |
| `wyoleg.gov` | 4 (rule filings, a redirect each) | 200 each |
| `rules.wyo.gov`, `legisweb.state.wy.us` (redirected to `wyoleg.gov`), `ae.wyo.gov` | 1 each | 200 each (a search shell, a script shell, a login landing) |

**Reconciliation: fetched 56, recorded 56.**

## 3. Notices read

The first page fetched from `communitycolleges.wy.edu` printed "Privacy Policy | Terms & Conditions" and "(c) 2026 Wyoming Community College Commission. All Rights Reserved." The "Terms & Conditions" link has the address `#`, so no terms text exists to read before the next request; the Privacy Policy link leads to a Google Sites page of another State office and was not requested. An all-rights-reserved footer is ordinary, so the host was not stopped. No other host printed a restriction. **Owner decision:** none, but the Commission's page promises terms it does not link; if the owner wants permission, ask the Commission.

## 4. The plan held, and who runs Title II

The newest plan the portal maps is **PYs 2026-2027 (Mod), a Unified Plan** (node 585451), held as 11 documents from 15 nodes. The eligible agency is the Wyoming Community College Commission (the authorizing representative node, item b and the Commission's pages agree).

## 5. Done-check, the five classes

- (a) Title II plan items: held, 11 documents.
- (b) Statutes: stub only. The statutes address the Commission prints leads to the Legislature's State Statutes page, a script shell; no official address of W.S. 21-18-105 or 21-18-201 to 226 was printed by an official page (the search showed only republishers).
- (c) Rules: chapters 5 (the high school equivalency certificate program) and 1 are stubs: the Secretary of State's rules system answers with a search form. The four rule-filing PDFs the leads gave are whole-rulebook filings of earlier years (2016, 2017, 2020, 2022) and are left out as old editions; the Commission's rules sit in the rules system.
- (d) Policy and manuals: four pages of the Commission's site, eight policies, the 2026-27 assessment policy (stub, see 7), and the handbook (contents plus chapters 2 to 13, 15 and 16, as the Directors page links them; chapter 1 is a stub, see 7; chapter 14, a directory of contacts, is left out).
- (e) Grant competition: the Commission's scoring policy (held); the 2025 competition's request, questions and responses, bidders presentation and the 2026 reapplication are Google viewer files (stubs).

## 6. G6, the pasted-prompt scan

Item b shares a run of 131 words with the federal prompt (its answer opens with the prompt) and runs of 16, 16, 22, 17, 10, 11, 9 and 8; item a one of 12; item c runs of 27, 17, 10 and 8; item d runs of 8, 21, 8, 9, 32, 36, 9, 44 and 37; the Section 427 node one of 8. Every answer is mirrored whole; no removal rule was written.

## 7. Found beyond the research notes, and the issue text for corpus 1

- The handbook files are very large: the contents plus 14 held chapters come to about 100 MB of snapshots (chapter 3 is 12.8 MB, chapter 9 13.9 MB), against the largest earlier PDF of 7.6 MB. The files are held whole under the brief; **owner decision:** accept the repository growth, or hold only some chapters.
- **Chapter 1 of the handbook is a stub because of the repository's gate, not the source.** The 17 MB PDF (205 pages, 75,000 words) read whole, but its compressed bytes contain a five-byte sequence (two opening braces, the capital letter S, two closing braces) that the placeholder check in `scripts/gates.sh` (a grep over every file, binary snapshots included, with no `-I`) reads as an unfilled template placeholder, so any commit holding the snapshot fails the gate. `scripts/gates.sh` is a shared file this wave does not change; the needed change is `grep -rnoEI` (skip binary files) or `--exclude-dir=_meta`. Once it is made, chapter 1 is ingested again.
- Chapter 13 of the handbook reproduces the policies of the Policies page. Both are held; the policy PDFs are the 2019 and 2020 files and the handbook the 2023 folder's copy.
- The 2026-27 assessment policy is refused by the shared PDF reader. Issue text for corpus 1: "pdf_to_text refuses a 79-page state assessment policy (Wyoming Community College Commission, program year 2026-2027, 31,700 words) with 'the PDF's text layer has a character no font maps (U+FFFD, a lost ligature)' at a form's 'Teacher Verification? Yes No' check box. A check-box glyph in a form should be mapped to a placeholder or dropped, not fail the whole file."
- Eleven files the Commission links are on Google Drive and Docs viewers (policies, the grant documents); they are stubs and not requested. Query strings with a Google account identifier were left off the recorded addresses.
- The Directors page links forms as Word, Excel and PowerPoint files (blank forms, templates, training modules): out by type.

## 8. Owner decisions this state raised

1. The repository growth from the handbook (section 7), and the `scripts/gates.sh` change that lifts the chapter 1 stub.
2. Whether the Commission's Google-hosted policies and grant files should be read through a Drive reader or requested from the Commission.
3. Whether a script-rendering reader is wanted for the Secretary of State's rules system and the Legislature's statutes site (it would lift 3 stubs).

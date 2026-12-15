# Massachusetts: what `src/states/massachusetts.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15. Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). No host refused or challenged a request, and no request failed. This note is the record the header of
`src/states/massachusetts.py` points to.

## 1. The code

**`src/states/massachusetts.py`** is corpus 1's file at `a4bc969` adapted. Nine functions and two constants are corpus 1's text, byte for
byte, and are hashed by `tests/massachusetts/test_massachusetts_adapted_file.py` (computed from corpus 1's file, not from this one): DESE's
page reader (`_class_has`, `_plain_lists`, `_hidden_from_view`, `_is_page_furniture`, `page_html_to_text`), the regulation page reader
(`_is_regulation_furniture`, `cmr_html_to_text`) and the Legislature's section reader (`_law_heading`, `law_section_lines`), with `_MGL` and
`_LAST_UPDATED`. What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The chapter bundle (`snapshot` of a General Laws chapter, `law_chapter_lines`) and the Perkins plan check are not carried | no source here is a whole chapter or a Perkins plan |
| `_main_column` also reads two older DESE templates | the High School Equivalency home page (`/hse/default.html`) holds its content in a `col-md-6` column of `<main>` beside a `col-md-3` of contacts, and the `news.aspx` pages that print ACLS policy memos 01-2020 and 02-2020 hold it in a `container` section under a banner `h1` (the program name, left out) |
| `_AMENDED` also matches `Most Recently amended by the Board of Education ...` | 603 CMR 47.00 was adopted by the Board of Education and prints its last amendment under that name; corpus 1's pattern matched only the later name, so the regulation would have had no `source_version` |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`) and `grant_competition` (a DESE page) | the sources this corpus holds |
| `snapshot`, `extra_notes` | the merged forms document (shared reader); corpus 1's restored-snapshot note is not carried |

Word and PDF sources use the shared readers.

## 2. Counts

71 seed entries: 61 documents, 0 stubs, 10 watched index pages; 9 `left_out` items. Documents by type: statute 1, rule 1, policy 14 (11 of the 11
ACLS policy memos of the Policy Memos index and 3 memos on the Assessment page), procedure 25, title_ii_plan 11, grant_competition 9.
Every source the seed list names was read. ACLS Policy Memo #01-2020 (`ma-acls-policy-memo-01-2020`) was a stub for a reader defect (its page sets text directly inside a list, which the copied `html_reader` dropped: 153 words). Corpus 1 fixed the reader (issue #145, PR #146), the copy here was refreshed at `e860b22`, and the memo is a document again. Its page is byte for byte the page held before the stub (the snapshot hashes to `cf798124f9ca...` in both), so the page did not change; only the reader did. The page splits a word across a list item (`policy man</li>ual.`), so `## Full text` prints "man" and "ual." on two lines, as the page's markup does; the malformed `</b>Note:</b>` reads as "Note: What HAS NOT changed: ...".

Hosts and requests (all HTTP 200, no refusal, no challenge, no retry): `www.doe.mass.edu` 71, `wioaplans.dol.gov` 18 (the plan page and its 17
Title II nodes), `malegislature.gov` 1.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes of the 2024-2027 plan (the newest the portal shows; owner ruling G9). The forms are
  merged from 7 nodes (G4). The plan page is watched.
- (b) Statutes: G.L. c. 69, s. 1H, held. The rest of the General Laws is reconciled in `left_out`.
- (c) Rules: 603 CMR 47.00 held whole; the other chapters of 603 CMR are reconciled by title in `left_out`.
- (d) Policy, manuals and sub-statutory documents: 13 policy memos, 25 procedures (the policy manuals of each program, the assessment
  policies and four test administration procedures, the professional standards, the HSE program pages and the ACLS pages).
- (e) Grant competitions: held, 9 FY27 competition pages (the RFPs, each of which says it is the governing document), including the Title II
  continuation (AEFLA services and corrections). The original FY2024 competition is not on the RFP index (`left_out`).

## 4. G6, the pasted-prompt scan

For each of the 17 nodes the answer was compared with the node's federal prompt (the `plan-description` and the `plan-section-description`
elements) by eight-word sequences. Twelve nodes share no sequence. Item b shares two runs of 35 and 12 words (33 eight-word sequences) with the
prompt, item c three runs of 8, 16 and 10 words, item d one run of 10 words; the third General Education Provisions Act question and the
indicators node share one run of 8 words each. The portal prints the node's answer apart from its prompt, and the mirror holds every answer
whole. The answer of item b.5.B.ii is the three words `See previous section`, mirrored as published.

## 5. Found beyond the research notes

- No chapter of 603 CMR in DESE's list of regulations is titled for high school equivalency, and the only one titled for adult education is
  47.00. HSE is described by DESE's HSE Testing Program pages (nine are held), which state the eligibility and under-18 requirements. G.L. c. 69, s. 1H is the statute DESE's own list names for adult basic
  education.
- 603 CMR 47.00 (licensure of adult basic education teachers) is a Board regulation on the adult education workforce, held by subject.
- The policy memos are numbered inconsistently (`#2024-01`, `#01-2022`, `2025-05`); the ids follow the page's own number. Two assessment
  memos print the same number (`2025-07`); both are held.
- The RFP index lists the MassSTEP grants twice (`/grants/2027/0671-0661-359b/` and `-359b-2/`, the latter under the misprint `QABE`). The two
  pages print different `Last Updated` dates (May 5, 2026 and April 10, 2026) and different text, so both are held.

## 6. Stubs

None. Every file the seed list names was read by the shared readers. The ESOL teacher standards (a 2021 PDF) read as 29,437 words.

## 7. Owner decisions this state raised

1. Whether to hold the competition pages of earlier years (FY2026, FY2025) the RFP index lists, or only the newest (G8 as read here).
2. Whether the training and data-entry Word files (LACES instructions) and the program overview pages are in scope (left out here).
3. Whether to hold the ACLS policy memos that restate or correct an earlier memo (01-2021 corrects an ROI policy); all are held (01-2020 was a stub for a reader defect until the reader was refreshed).

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14. The notes, the seed lists and the tests say 2026-12-15, the date of the fetch in UTC (the fetch log's first request is 2026-12-15T01:14Z, evening of 2026-12-14 on the machine's local clock). It is one fetch pass; the two dates are the two clocks.

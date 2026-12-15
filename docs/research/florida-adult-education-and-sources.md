# Florida: what `src/states/florida.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge), each address once. The fetch log was kept from the first request and reconciled against `_meta/sources/florida.yml` by address (section 2).

## 1. The code

`src/states/florida.py` is adapted from `OregonAI/states-career-technical-education` `src/states/florida.py` at a4bc969. Taken unchanged (each hashed in
`tests/florida/test_florida_adapted_file.py` against corpus 1's text): the Legislature's section-page reader (`fs_html_to_text` with `_sections`, `_begins`,
`_SECTION_NUMBER`, `_FS_CITE`), the statute identity check (`_check_statute`) and the whole-section test (`_is_whole_cut`). Changed: the hooks (`to_text`,
`snapshot`, `check_identity`, `notes`, `extra_notes`, `effective_date`, `source_version`) now route the portal's Title II nodes to the shared `src/title_ii_plan.py`
(marker `fl-node`) and the section pages to the corpus 1 functions; corpus 1's Perkins plan reader and its Florida-rule handling are not carried, because the
rules here are stubs. The Title II fixtures (certifications, representative, the Section 427 pointer, corrections, indicators) and two statute fixtures
(s. 1004.93 whole; s. 1011.80, cut twice) are real bytes in `tests/fixtures/florida/` (a folder that no copied-fixture check pins), tested in
`tests/florida/`.

## 2. Counts, hosts and the reconciliation

38 seed entries: 21 documents (title_ii_plan 11, statute 10), 8 stubs (rule 7, procedure 1: a blank form), 9 watched pages (the plan page, six statute index pages,
two Administrative Code pages); 10 `left_out` items. Grant competitions: none.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 Title II nodes; the home page was fetched once in the New York pass) | 200 each |
| `www.leg.state.fl.us` | 25 (4 chapter index leads, 4 part pages, 2 title indexes, the chapter 944 index, 14 section pages) | 200 each |
| `www.flrules.org` | 3 (rule 6A-6.0201 page, chapter 6A-6 page, division 6A page) | 200 each |
| `www.fldoe.org` | 1 (the technical assistance page) | refused, HTTP 403 |

**Reconciliation: fetched 45, recorded 45.** Each is a `url` or `bundle_urls` of an entry, a watch entry, or named in a `left_out` item with its status
(the last list in `left_out` names those read only to reconcile). `tests/florida/test_florida_seed_and_fixtures.py` checks the structure.

## 3. The plan held

The portal's home page maps Florida plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585221).
All 15 node addresses were copied from the plan page.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes (forms merged, G4); the plan page is watched.
- (b) Statutes: held, ss. 1004.93, 1004.933, 1004.94, 1004.98, 1003.435, 944.801, 1011.804, 1011.8041 whole and s. 1011.80 in two cuts ((1) and (4)-(5)); the part
  and chapter index pages are watched; the rest of Title XLVIII is reconciled in `left_out` by chapter, with the sections read and not held named.
- (c) Rules: chapter 6A-6 read row by row; seven adult rules are stubs because the Department of State publishes the text only as legacy Word files; the repealed ones and the
  others are in `left_out`. Other chapters of Division 6A were judged by title, not read.
- (d) Policy, manuals, sub-statutory: **none held.** `www.fldoe.org` answers 403 to the Fetcher.
- (e) Title II grant competition: **none held**, the same reason; s. 1011.804 (GATE startup grants) is held as a statute.

## 5. G6, the pasted-prompt scan

Eight-word runs of each answer against its federal prompt: item a (614576) one run of 14 words; item b (614861) runs of 8, 9, 9, 11, 8, 9, 13, 8, 8, 29 and 86 words;
item c (615146) 12; item d (615431) 14 and 20; the Section 427 node 617426 one of 8. No other Florida node shares a run. Every answer is mirrored whole.

## 6. Found beyond the research notes

- `www.fldoe.org` refuses the Fetcher (403), as it did corpus 1.
- The flrules.org chapter page links each rule's latest text only as a `readFile.asp` `.doc`; the addresses are printed on the page and recorded in the stubs unrequested.
- s. 1011.80 has two cuts; corpus 1 holds the same section whole for career and technical education.
- 6A-6.0212 (performance-based diploma) was not decided; it is listed in `left_out` for the owner.

## 7. Owner decisions this state raised

1. Whether to ask the Department of Education to lift the 403 for the corpus's User-Agent (no policy, manual or grant announcement can be held until it does).
2. Whether 6A-6.0212 and other chapters of Division 6A (6A-10, 6A-14) are in scope.
3. Whether the `.doc` rule stubs should instead be read once the toolkit reads `.doc`.

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14 (the machine's local clock). The notes, the seed list and the tests say 2026-12-15 (UTC), the date of the fetch
in UTC (the Florida requests ran 06:59Z to 07:05Z). One fetch pass; the two dates are the two clocks.

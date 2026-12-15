# Washington: what `src/states/washington.py` and `src/title_ii_plan.py` are, what was found beyond the research notes, what was stubbed

Dated 2026-12-15. Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). No host refused or challenged a request, and no request failed. This note is the record the header of
`src/states/washington.py` points to.

## 1. The code

**`src/title_ii_plan.py` (new, shared).** The Title II reader that Oregon's module holds as its own copy (`title_ii_to_text`,
`_node_to_text`, `_check_title_ii`, the merged-forms `snapshot`) is written once more here, as a module beside `ingest_common.py`,
because a state module may not import from another state (`src/CLAUDE.md`). It differs from Oregon's in two ways: the plan-cycle
pattern does not name Oregon (`PYs 2026-2027 (Mod)` and `PYs 2024-2027` are read from any state's first line), and the snapshot's marker
line carries the state's own tag (`<!-- wa-node: <address> -->`, passed in by the module). It calls the copied
`dol_portal.portal_blocks_to_text` unchanged. Washington, Massachusetts and Indiana use it. **`src/states/oregon.py` was not edited**, so
no Oregon document or snapshot changed (`ingest --check` is green for Oregon; its adapted-file hash test passes). Owner decision: whether to
move Oregon's module onto the shared reader (a refactor of `oregon.py`, which changes no document byte).

**`src/states/washington.py`** is corpus 1's file at `a4bc969` adapted. Twelve functions and 17 constants are corpus 1's text, byte for
byte, and are hashed by `tests/washington/test_washington_adapted_file.py` (computed from corpus 1's file, not from this one): the
Legislature's chapter reader (`_lines`, `_inline`, `_sections`, `_section_lines`, `_section_page`, `legislature_html_to_text`), the SBCTC
Policy Manual reader (`sbctc_policy_to_text`), the identity checks (`_headings`, `_check_leg_chapter`, `_check_leg_slice`, `_check_policy`)
and `_rule_effective_date`. What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| Corpus 1's Perkins block reader, its prompt rule and the OSPI page reader are not carried | no source here needs them |
| `_POLICY_TITLE` allows parentheses (`[^;]+` for `[^;()]+`) | policy 4.50.10 is `Certificate of High School Equivalency (HSE)`; corpus 1's pattern cut the heading at the bracket and the check could never match it |
| new `sbctc_page_to_text` | a page of the SBCTC site (Basic Education for Adults handbook): the `h1`, then `div.col-lg-8` to the end of `<main>`, read by the shared tree reader; refused when either is missing |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `notes`: branches for `title_ii_plan` (shared reader) and the SBCTC page | the sources this corpus holds |
| `snapshot`, `extra_notes` | the merged forms document and its note (shared reader) |

PDF, Word and Excel sources use the shared readers and need nothing here.

## 2. Counts

56 seed entries: 40 documents, 5 stubs, 11 watched index pages; 16 `left_out` items. Documents by type: statute 11, rule 4, policy 1,
procedure 13, title_ii_plan 11, grant_competition 0. Stubs by cause: federal publication reposted by the State Board 2 (the 2013 college and
career readiness standards, the 2016 English language proficiency standards), a one-page diagram the layout reader cannot order 1,
blank forms 2.

Hosts and requests (all HTTP 200, no refusal, no challenge, no retry): `app.leg.wa.gov` 18 (the title lists of RCW 28A, 28B, 28C and 72 and WAC
131, 180, 137 and 392, and ten chapters), `wioaplans.dol.gov` 16 (the plan page and its 15 Title II nodes), `www.sbctc.edu` 31 (pages, files
and the Policy Manual chapters). The fetches that judged a candidate and then left it out are named in `left_out`. One request was made to
an address a note, not a fetched page, named: `.../beda-handbook/eligible-students` (without `.aspx`, from `02-source-availability.md`); it
returned the same bytes as the page-printed `.aspx` address, which is what the seed entry uses.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes (the forms merged from 5 nodes, G4); the plan page is watched.
- (b) Adult education and HSE statutes: held, 11 slices (RCW 28B.50, 28A.175, 28A.305, 28C.18, 72.09); the rest reconciled in `left_out`.
- (c) Rules: held, 4 (WAC 131-48 whole, 180-72 whole, 180-96 whole, 180-51-053); the other WAC chapters reconciled in `left_out`.
- (d) Policy, manuals and sub-statutory documents: held, 1 policy (SBCTC 4.50) and 13 procedures (handbook, monitoring, assessment policy,
  user guide, the State Board's 2024-2027 adult education plan); 5 stubs.
- (e) Title II grant competition: none is published on the pages read; stated in `left_out`, an owner decision below.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt (the `plan-description` element and, where a node has
none, the `plan-section-description` element) by eight-word sequences. **Item c** (corrections) opens with 49 words that are the prompt's own
second sentence, the section 225 priority rule (`Each eligible agency using funds provided under Programs for Corrections Education and Other
Institutionalized Individuals ... within 5 years of participation in the program.`): pasted prompt text, mirrored whole. **Item b** shares one
13-word run with its prompt's section description (statutory wording). No other answer shares an eight-word sequence with its prompt. The
forms group's `Yes` answers repeat the federal wording of each assurance, as the portal prints it. The mirror holds every answer whole.

## 5. Found beyond the research notes

- Washington's HSE and adult diploma law is split across three agencies: the State Board for Community and Technical Colleges (WAC 131-48), the
  State Board of Education (WAC 180-96 for 16 to 18 year olds, WAC 180-72, WAC 180-51-053) and the Legislature (RCW 28B.50.535 and .536,
  28A.305.190). RCW 28B.50.912 is the statute that moved adult education from the Superintendent of Public Instruction to the college board.
- The State Board's own `2024-2027 Adult Education 4-year Plan` (a Word file) is separate from the portal nodes; it is held as a procedure.
- Class (e) has no document (below). The plan's item b says the last competition was in 2022 and the next is slated for 2027.

## 6. Stubs, by cause, with what lifts each

| Entry | Cause | Lift |
|---|---|---|
| `wa-ccr-standards-adult-education` (150 pages, 2013) | federal publication, reposted | owner decides to hold reposts, or federal-reference holds it |
| `wa-elp-standards-adult-education` (96 pages, 2016) | federal publication, reposted | same |
| `wa-minimum-components` | one-page diagram; its 170 words print in no reading order | a reader for diagram pages (ticket on corpus 1 if wanted), or the State Board posts text |
| `wa-form-approval-to-test`, `wa-form-notarized-statement-home-school` | blank forms | owner decides to hold blank forms |

## 7. Owner decisions this state raised

1. Class (e): where SBCTC posts the 2022 competition documents, and whether to wait for the 2027 competition (G8).
2. Whether Oregon's module should move onto `src/title_ii_plan.py`.
3. Whether reposts of federal publications (the standards) are held, as reposts.
4. RCW 28B.15.520 (the fee waiver 28B.50.091 points to), WAC 131-28 and 131-32, and SBCTC policies 5.20.18 and 5.90.40 may hold adult education
   provisions and were reconciled by title or section only (`left_out`); the owner names which to read.

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14. The notes, the seed lists and the tests say 2026-12-15, the date of the fetch in UTC (the fetch log's first request is 2026-12-15T01:14Z, evening of 2026-12-14 on the machine's local clock). It is one fetch pass; the two dates are the two clocks.

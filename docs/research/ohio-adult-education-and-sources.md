# Ohio: what `src/states/ohio.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the toolkit stamps `retrieved: 2026-12-14`, see Dates). Every fetch was made through `src/ingest.py` `make_fetcher`
(the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). No host refused or challenged a request. One request answered
404 (section 5). This note is the record the header of `src/states/ohio.py` points to.

## 1. The code

**`src/states/ohio.py`** is corpus 1's file at `a4bc969` adapted. Seven functions and four patterns are corpus 1's text, byte for byte, and are
hashed by `tests/ohio/test_ohio_adapted_file.py` (computed from corpus 1's file, not from this one): the codes.ohio.gov reader
(`codes_html_to_text` with `_classes`, `_info_lines`, `_supplemental_lines`, `_section_lines`, `_check_codes`) and `edu_html_to_text`, with the
patterns `_ORC_SECTION`, `_ORC_CHAPTER`, `_OAC_RULE` and `_MODIFIED`. What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Perkins plan readers (`dol_to_text`, `_check_dol`, `restored_note`, `_PICTURES`) are not carried | no Perkins plan is held |
| New `hub_html_to_text` and `_page_text` | the Department's adult diploma hub has no heading in its content block; it opens on the title its tab gives it |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`, marker `oh-node`) and for Department pages | the sources this corpus holds |

PDF and Word sources use the shared readers. Tests: `tests/ohio/` (Title II plan fixtures from real portal nodes; a Revised Code section, a rule,
the current version of section 3313.902, two Department pages and the hub; a scan of every held Ohio page for the reader defect of corpus 1
issue #145, text set directly inside a list, which found none).

## 2. Counts

82 seed entries: 67 documents, 8 stubs, 7 watched index pages; 10 `left_out` items. Documents by type: statute 4, rule 1, title_ii_plan 11,
policy 9, procedure 37, grant_competition 5. Stubs by cause: blank forms and templates (out by type) 7 (the Student Registration, Progress
and Exit forms, the Early Progress Test form, the Personal Confidentiality Statement, the Program Improvement Consultation Plan template, the
HSE consent forms page), a PDF whose text layer holds a lost ligature (U+FFFD) that the shared reader refuses 1 (the grant Question and Answer
Release). Left out by reason: lists and reports (provider, centre and location lists, disbursement reports, fast facts) , FAQs and work aids
(G3), federal files (federal-reference), K-12 sections of the Revised Code, past versions, a dead link, other agencies' pages.

Hosts and requests (fetch log from the portal's home page on): `education.ohio.gov` 46, `wioaplans.dol.gov` 17 (home page, plan page, 15 nodes),
`highered.ohio.gov` 11, `codes.ohio.gov` 8, `dam.assets.ohio.gov` 4: 86 requests, 86 distinct addresses, all recorded in the seed file (86
fetched, 86 recorded, reconciled by a script against the file). HTTP 200 for all but one (404). No refusal. Seventy-two further reads were
answered from the session's cache.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows
  (G9); the forms are merged from 5 nodes (G4). The plan page is watched.
- (b) Statutes: ORC 3301.80 and 3301.81 (the HSE certificate and who may test), 3313.902 (the competency-based adult diploma program, current
  version effective October 9, 2026), 5145.06 (education of adults in custody).
- (c) Rules: OAC 3301-41-01, the only rule of its chapter. No other rule of adult education is named by a page fetched.
- (d) Agency policy and sub-statutory documents: 9 Aspire policies, 37 procedures (the HSE pages, the 22+ program and the Adult Workforce
  Diploma Program pages and manuals, the assessment policy, performance targets, the eGuide, fiscal guidance).
- (e) Grant competition: the FY2025 Aspire competitive grant (page, overview, request for proposal guidance, announcement, bidders' slides). The
  Question and Answer Release is a stub.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share no sequence. Item b
shares runs of 8 and 13 words, item c runs of 42, 16, 27, 18, 14 and 10, item d runs of 13 and 8, and the Section 427 assurance node 617566 one
run of 8. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- Aspire moved from the Department of Higher Education to the Department of Education and Workforce on 1 July 2026. Documents still on the
  earlier department's hosts (`highered.ohio.gov`, `dam.assets.ohio.gov`) are held under that issuer. Whether the Department's pages replace
  them is the owner's call; both are held.
- The 22+ Adult High School Diploma Program is closed to new students from 1 July 2026; the Adult Workforce Diploma Program (ORC 3313.902)
  replaces it. Both are held.
- The Department's page prints the section 3313.902 address inside a mail-security wrapper whose target is the July 1, 2026 version, which the page
  marks no longer in effect. That target was fetched once, then the address the page prints as "View Current Version", which is held; the past
  version is recorded in `left_out`.
- One printed link answered 404 (the 22+ resources page's alternate graduation pathways PDF); recorded, not retried.
- Two grant PDFs are printed with an `http://` address or an apostrophe split by the page's markup; they were fetched at the `https://` address
  the fetcher uses.
- Title II plan nodes carry a "2 Year Modification" label; nodes 600181 and 600466 are headed "WIOA State Plan Common Elements".

## 6. Stubs and what lifts them

All eight are in the seed file with `stub_reason`. Blank forms: lifted only if the owner decides to hold blank forms. The Question and Answer
Release: lifted by a PDF whose text layer maps its ligatures, or a reader that restores them with proof (a reader defect to report to corpus 1 if
the owner wants it ticketed).

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14 (its own date for the fetch); the first requests of this state were
logged at 2026-12-15T06:09Z, so the stamp and the note's date differ by one day. Word files print table alt text run together
(corpus-toolkit #266); the two Word documents held (the Student Handbook and the Program Review Instrument) were read with the shared reader.

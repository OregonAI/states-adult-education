# Idaho: what `src/states/idaho.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the documents' `retrieved` field shows the toolkit's local date, 2026-12-14). Every fetch was made through
`src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). No host refused or challenged
a request and no request answered anything but 200. This note is the record the header of `src/states/idaho.py` points to.

## 1. The code

**`src/states/idaho.py`** is corpus 1's file at `a4bc969` adapted. Four functions and two constants are corpus 1's text, byte for byte, and are
hashed by `tests/idaho/test_idaho_adapted_file.py` (computed from corpus 1's file, not from this one): the Legislature's Idaho Code section
reader (`idc_html_to_text`, `_PAGE_FURNITURE`, `_text_line`) and the section identity check (`_check_section`, `_SECTION_CITE`, `_norm`).
What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Perkins plan reader, the Assignment Credential Manual reader, the PDF slice readers and the rule, policy and executive order checks are not carried | no Perkins plan, slice, rule, policy or order is held for Idaho |
| New `cte_html_to_text`, `_check_page` | the Division's adult education page (WordPress): the `<h1>` and the `<main>` content, read by the shared reader |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`) | the sources this corpus holds |

PDF and Word sources use the shared readers. Tests in `tests/idaho/` use real bytes fetched on 2026-12-15: two Idaho Code sections, the
Division's GED page and five portal nodes.

## 2. Counts

23 seed entries: 16 documents, 1 stub, 6 watched index pages; 8 `left_out` items. Documents by type: statute 2, procedure 3,
title_ii_plan 11. Stub by cause: a blank form 1 (the IET planning tool and registration form).

Hosts and requests of this state: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted once for the wave),
`cte.idaho.gov` 9, `legislature.idaho.gov` 7, `boardofed.idaho.gov` 2, `adminrules.idaho.gov` 1. 35 requests, all HTTP 200.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows
  (G9); the forms are merged from 5 nodes (G4).
- (b) Statutes: Idaho Code 33-123 (education of inmates under the Department of Correction) and 33-2202 (the Board for Career Technical
  Education's powers; its definition of career technical education includes adult courses, programs, training and services). Title 33's index
  lists no chapter of adult education or the GED.
- (c) Rules: none held. The only IDAPA addresses available are corpus 1's secondary and postsecondary CTE rules, and the rules index is drawn
  by script (left_out). Whether Idaho has an adult education or GED rule is unanswered.
- (d) Policy, manuals and other sub-statutory documents: the Division's GED page, its guidance on barriers to employment data and its policy
  on supplemental employment and earnings data (two PDFs). The Division prints no policy manual for the providers it funds on the pages read.
- (e) Grant competition: a continuing grant application is posted as a `.zip` that was not fetched (left_out); no competition document is held.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share none. Item c
shares one run of 9 words, item d three runs (8, 15 and 11 words), item f two (13 and 18 words) and the first Section 427 node one of 8
words. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- The Division's `manage` page names the Division's policies by link text only in a script-built accordion: the two guidance PDFs and the
  IET form are in the page's HTML as links, and the Division's other guidance (LACES tutorials, FAQs) is a vendor's.
- The Division's guidance PDFs print "Idaho Adult Education" on their first line, then their titles; the entry's `identity_text` is the title
  as the PDF prints it on one line.
- The authorizing representative the plan names is the Division's Director of Adult Education; the name is kept as the plan publishes it.
- The adult education page's staff (a director and a records specialist, with their direct telephone numbers) are public staff of the Division
  and are kept as published (public-record names are never masked).

## 6. Stubs, and what would lift each

| Stub | Why | Lift |
|---|---|---|
| id-iet-planning-and-registration-tool | blank form | the owner rules that blank forms are held |

The grant package (a `.zip`) is recorded in `left_out`, not as a stub: the seed list has no archive format. Lift: the Division posts the
files singly, or the owner rules that archives are opened and each file read.

## 7. Four section addresses fetched in a form the index does not print

The Legislature's Title 33 Chapter 22 index prints the section links without a trailing slash (`/statutesrules/idstat/Title33/T33CH22/SECT33-2202`,
and 2203, 2205, 2211). The build fetched `SECT33-2202/`, `SECT33-2203/`, `SECT33-2205/` and `SECT33-2211/`, with a slash, following corpus 1's
form for `SECT33-123/`. All four answered 200 and the seed records the addresses as fetched. The slash is an address variant no page printed, so
it is disclosed here; no text is affected and nothing was re-fetched.

## 8. Fill pass (2026-12-15 UTC): the starting addresses

The pass was given the Division's GED address (https://cte.idaho.gov/students/ged/) and the rule IDAPA 08.02.01 (State Board of
Education; subsection 650 is high school equivalency), to be found from the Rules Division's pages the first pass had fetched.
Requests: cte.idaho.gov 1, adminrules.idaho.gov 2 (the current-rules page again, and the cumulative index it prints), all HTTP 200.

- **GED.** The address redirected to the page already held as `id-cte-ged`; the returned bytes are identical to its snapshot. No change.
- **IDAPA 08.02.01: not held.** Both Rules Division pages draw their lists of rules by script from a service behind the page, so the
  HTML prints no address for any IDAPA chapter. The service was not called (the brief forbids an API behind the page), and an address
  built from the chapter number would be a guess. Class (c), rules, stays empty for Idaho. Owner decision: supply the official address of
  IDAPA 08.02.01, or accept that the Rules Division's site cannot be read without script. If it is supplied, subsection 650 only is in
  scope.
- Changed: `_meta/sources/idaho.yml` (one `left_out` item), `tests/idaho/test_idaho_fill_pass.py`. No document, snapshot or code changed.
- Done-check after the pass is as the first pass recorded it (the seed list's left_out): (a) 11, (b) two sections, (c) none, (d) three procedures, (e) none posted
  (the continuing grant application is a .zip).

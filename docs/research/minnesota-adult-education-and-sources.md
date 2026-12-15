# Minnesota: what `src/states/minnesota.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the documents' `retrieved` field shows the toolkit's local date, 2026-12-14). Every fetch was made through
`src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). One host answered with a
bot-protection page instead of its own (education.mn.gov, section 5); no request answered anything but 200. This note is the record the
header of `src/states/minnesota.py` points to.

## 1. The code

**`src/states/minnesota.py`** is corpus 1's file at `a4bc969` adapted. Five functions and five constants are corpus 1's text, byte for
byte, and are hashed by `tests/minnesota/test_minnesota_adapted_file.py` (computed from corpus 1's file, not from this one): the Revisor
of Statutes' page reader (`revisor_to_text`, `_render`, `_GLUE`), the line slice (`slice_lines`), the operative-date check
(`_not_yet_operative`, `_MONTHS`, `_OPERATIVE`), and `_refuse`, `_EDITION`, `_STATUTE`. What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The rule, Minnesota State policy and procedure, Perkins portal readers and their checks are not carried | none of those is held for Minnesota |
| New `_check_section` (corpus 1's `_check_heading` for a page of one section) | a section cut from the chapter's page has the edition and chapter heading as its first two lines, then the section heading: the heading is the third line |
| `to_text` cuts one section from the chapter's page: the page's first two lines (edition, chapter heading), then `slice_lines` from the section's heading to the line before the next | the Revisor's `/statutes/cite/124D/full` is one page for the whole chapter; corpus 1's lead for the chapter is that address |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`) | the sources this corpus holds |

Tests in `tests/minnesota/` use real bytes fetched on 2026-12-15: the committed snapshots of the chapter page (statutes) and five portal nodes.

## 2. Counts

21 seed entries: 20 documents, 0 stubs, 1 watched index page; 6 `left_out` items. Documents by type: statute 9, title_ii_plan 11.

Hosts and requests of this state: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted once for the wave),
`education.mn.gov` 1, `www.revisor.mn.gov` 1. 18 requests, all HTTP 200. Challenge: education.mn.gov, once (a loader page).

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows
  (G9); the forms are merged from 5 nodes (G4).
- (b) Statutes: nine sections of Minnesota Statutes chapter 124D: 124D.51 (evening schools; adult and continuing education), 124D.518 (adult
  basic education aid definitions), 124D.52 (adult basic education), 124D.521 (consortium requirements), 124D.522 (supplemental service grants),
  124D.531 (adult basic education aid), 124D.549 and 124D.55 (the commissioner-selected high school equivalency test and its fees) and
  124D.96 (welfare and correctional institutions' policies for educational programs).
- (c) Rules: none held. No fetched page prints an address for the Minnesota Rules chapters on adult basic education (left_out).
- (d) Policy, manuals and other sub-statutory documents: none held. The Department of Education's site was not reached (section 5).
- (e) Grant competition: none found, for the same reason.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share none. Item b
shares thirteen runs (8 to 36 words), item c four (8 to 16 words), item d five (8 to 27 words) and the Section 427 assurance node one of 8
words. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- **education.mn.gov answers with a bot-protection loader page.** The one request, for the address corpus 1's seed list holds (the program
  approval page), returned HTTP 200 and a page titled 'Radware Page' ('Loader page.'). That is a challenge; it was treated as a refusal and
  nothing was worked around. Adult basic education in Minnesota is the Department of Education's program, so its policies, guidance and any
  competition are not held. Corpus 1's seed list holds no adult education address on the host, and none was composed. This is the largest
  gap of the wave. Lift: the owner decides how the Department's site is to be read and names the pages.
- **Chapter 124D is one page for the whole chapter.** The Revisor's `/full` page (745 KB) is the one address fetched; the nine sections are
  cuts from it (`slice`), so each snapshot is that whole page (nine copies, as Indiana's title file is). The page prints separate addresses
  (`/statutes/cite/124D.52`, `.518`, `.521`, `.522`, `.531`) for five of the sections only; the others (124D.51, .549, .55, .96) have none on the page, so
  one reading path (the cut) is used for all nine.
- The authorizing representative the plan names is the Commissioner of Education; the name and the two email addresses are kept as the plan
  publishes them.

## 6. Stubs, and what would lift each

None.

## Fill pass (2026-12-15 UTC): Minnesota Rules

The pass was given one starting address, https://www.revisor.mn.gov/rules/3500.3100/ (secondary school equivalency), with the task of
checking whether it is in force and reconciling chapter 3500's list. The Department of Education's site, which answered the first pass with
a bot-protection page, was not requested again. Requests: www.revisor.mn.gov 3 (the rule, chapter 3500's table of parts, the Education
Department's chapter list), all HTTP 200, each address printed by the page before it.

- **3500.3100 is repealed.** The Revisor prints four subparts, each `[Repealed, ...]` (1993 c 224 for three, 2017 1Sp5 art 10 for the
  last), published electronically 2017-09-05. A repealed rule is not in force: no document and no stub.
- **Chapter 3500** lists 46 parts: 43 repealed, three in force (inclusive educational program, experimental and flexible school year
  programs, definitions for pupil fees). None is about adult education or equivalency. Watched.
- **The Department's 13 rule chapters** (3500 to 3560) are listed by the Revisor's agency page; none is titled for adult basic education or
  high school equivalency. The other twelve chapters were not fetched. Watched.
- Class (c), rules: nothing in force found. The first pass's gap stands: the Department's adult basic education guidance and competition
  (education.mn.gov, bot protection) are not reached; that remains the owner's decision.
- Changed: `_meta/sources/minnesota.yml` (two watch entries, one `left_out` item), `tests/minnesota/test_minnesota_fill_pass.py` and three real-byte
  fixtures (the rule page, chapter 3500 and the agency list). No document, snapshot or code changed. Done-check after the pass: (a) 11, (b) nine
  sections, (c) none in force, (d) none (site not reached), (e) none.

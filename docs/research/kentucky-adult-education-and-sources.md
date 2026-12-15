# Kentucky: what `src/states/kentucky.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the toolkit stamps `retrieved: 2026-12-14`, see section 7). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's
User-Agent, per-host rate limit, curl transport on a challenge). No host refused or challenged a request; every request answered 200. This note is the
record the header of `src/states/kentucky.py` points to.

## 1. The code

**`src/states/kentucky.py`** is corpus 1's file at `a4bc969` adapted. One function and one pattern are corpus 1's text, byte for byte, and are hashed by
`tests/kentucky/test_kentucky_adapted_file.py` (computed from corpus 1's file, not from this one): `_check_statute` and `_KRS_CITE`, the identity check of
a Kentucky Revised Statutes PDF (one section a PDF, opening on its whole number). What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Administrative Regulation reader (`kar_html_to_text`, `_check_rule`) and the Perkins plan reader are not carried | no regulation and no Perkins plan is held (section 3) |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`, marker `ky-node`) | the sources this corpus holds |

The statute PDFs are read by the shared PDF reader. Tests: `tests/kentucky/` (Title II plan fixtures from real portal nodes; the real PDF of KRS 151B.406).

## 2. Counts

30 seed entries: 27 documents, 0 stubs, 3 watched index pages; 5 `left_out` items. Documents by type: statute 16, title_ii_plan 11.

Hosts and requests (fetch log from the portal's home page on): `apps.legislature.ky.gov` 27 (the title list and the KAR title list, six chapter indexes and
chapter 151B's, two KAR title pages, 16 statute PDFs), `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Ohio's note), `education.ky.gov` 1:
44 requests, 44 distinct addresses, all recorded in the seed file (44 fetched, 44 recorded, reconciled by a script against the file). HTTP 200 for all. No refusal.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows (G9); the forms
  are merged from 5 nodes (G4). The plan page is watched.
- (b) Statutes: KRS 151B.005, 151B.401 to 151B.404, 151B.406 to 151B.409, 151B.412 and 151B.420 (the Adult Education Learning System: the HSE diploma, the Office of Adult Education), 158.143
  (the equivalency diploma and the 16 and 17 year old provisions), 158.360 (family literacy), 164.035 (needs assessment), 196.167 and 197.290 (education of
  persons in custody).
- (c) Rules: none. The Commission's title list marks Title 785 (Department for Adult Education and Literacy) repealed and Title 784 expired.
- (d) Agency policy and sub-statutory documents: none held. Nothing fetched prints the web address of Kentucky Adult Education (the plan page and its nodes print
  only the portal's own footer and federal links; the Commission's and the Department of Education's pages print none), and an address composed or guessed is not fetched.
- (e) Grant competition: none held. Node 617756 says every applicant in the 2025 RFP process attested to the Section 427 requirements, so a request for proposal exists; its
  address is printed nowhere fetched.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share no sequence. Item b shares a run of 12
words, item c runs of 42 and 8, item d one run of 8, and the first Section 427 node one run of 8. The portal prints the answer apart from its prompt and the mirror
holds every answer whole.

## 5. Found beyond the research notes

- The adult education chapter is KRS 151B.400 to 151B.420, under the heading Adult Education Learning System, in chapter 151B (Workforce Education); the
  statute the plan cites, KRS 151B.055, is renumbered as KRS 156.820 (career and technical education; corpus 1 holds it).
- KRS 151B.412 was created by 2026 Ky. Acts ch. 197 (effective July 15, 2026), the newest section held.
- KRS 197.045 (sentence credit for educational accomplishment) was not fetched; it is a sentencing provision. The owner may count it as education of adults in custody.
- Kentucky's authorizing representative node prints a name, title and email, kept as published (G5).

## 6. Stubs and what lifts them

No stub. The gap is the Office of Adult Education's own site: the owner supplies its address (or a page that prints the links of its policies), then a new pass.

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14 (its own date for the fetch); the first requests of this wave were logged at
2026-12-15T06:09Z, so the stamp and the note's date differ by one day.

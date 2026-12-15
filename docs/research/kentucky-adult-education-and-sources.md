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
| The Perkins plan reader is not carried; corpus 1's Administrative Regulation reader (`kar_html_to_text`, `_check_rule`) is not carried either, and `kar_to_text` and `_check_regulation` are written here (fill pass, section 8) | no Perkins plan is held; Title 013 Chapter 003 prints its current text in `div#regular-content` |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`, marker `ky-node`) | the sources this corpus holds |

The statute PDFs are read by the shared PDF reader. Tests: `tests/kentucky/` (Title II plan fixtures from real portal nodes; the real PDF of KRS 151B.406).

## 2. Counts

37 seed entries after the fill pass: 33 documents, 0 stubs, 4 watched index pages; 6 `left_out` items. Documents by type: statute 16, rule 6, title_ii_plan 11. (The first build held 27 documents in 30 entries and 5 items; the counts below this line in section 2 are that build's.)

Hosts and requests (fetch log from the portal's home page on): `apps.legislature.ky.gov` 27 (the title list and the KAR title list, six chapter indexes and
chapter 151B's, two KAR title pages, 16 statute PDFs), `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Ohio's note), `education.ky.gov` 1:
44 requests, 44 distinct addresses, all recorded in the seed file (44 fetched, 44 recorded, reconciled by a script against the file). HTTP 200 for all. No refusal.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows (G9); the forms
  are merged from 5 nodes (G4). The plan page is watched.
- (b) Statutes: KRS 151B.005, 151B.401 to 151B.404, 151B.406 to 151B.409, 151B.412 and 151B.420 (the Adult Education Learning System: the HSE diploma, the Office of Adult Education), 158.143
  (the equivalency diploma and the 16 and 17 year old provisions), 158.360 (family literacy), 164.035 (needs assessment), 196.167 and 197.290 (education of
  persons in custody).
- (c) Rules: 6 held, 13 KAR 3:010 to 3:060, the whole list of Title 013 Chapter 003 (fill pass, section 8). The Commission's title list marks Title 785 (Department for Adult Education and Literacy) repealed and Title 784 expired; the adult education regulations were recodified to Title 013.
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

No stub. The remaining gap is the Office of Adult Education's own site: the owner supplies its address (or a page that prints the links of its policies), then a new pass.

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14 (its own date for the fetch); the first requests of this wave were logged at
2026-12-15T06:09Z, so the stamp and the note's date differ by one day.

## 8. Fill pass (2026-12-15 UTC): the regulations

The first build concluded that no regulation of adult education exists, because it read only Titles 785 and 784 (repealed and expired). A fill pass was given two
addresses as leads (13 KAR 3:050 and 13 KAR 3:010). Both are under Title 013, Chapter 003 (Adult Education and Literacy), whose list the 13 KAR 3:050 page links
(`Chapter 003`) and which prints six regulations, all Current. All six are held as `rule` documents (`rules/kentucky/ky-kar-13-3-010` to `-060`; five of them (3:010 to 3:050) are
recodified from 785 KAR 1:010, 1:100, 1:110, 1:120 and 1:130). Eight requests, all 200, none refused: the two leads, the chapter list and the other four regulation pages, plus a second
request of 13 KAR 3:010 at the address the chapter list prints, because the lead address (`.../kar/013/003/010.pdf`) answered with that HTML page by a redirect and not with a PDF.

- **Reader.** A regulation page holds the current text (`div#regular-content`) and, hidden, the text before engrossment with the changes marked (`div#alternate-content`), then
  menus, download links and an expiration line. Only the current text is held; the hidden text prints struck and inserted wording side by side (for example Skills U in 13 KAR 3:050's marked
  version) with the current. The downloadable PDF and Word versions under `/law/kar/downloads/docs/` were not fetched (the brief holds the current text, not those files).
- **Dates.** `effective_date` is the newest date the history note prints after `eff.` or `TAm`; 13 KAR 3:020 to 3:060 end with a technical amendment of 2022-11-10, and
  13 KAR 3:010 and 3:050 end with their last filing (2022-04-05 for 3:010: `eff. 4-5-2022`; 2023-04-04 for 3:050).
- **The Office's site.** None of the six pages prints the web address of Kentucky Adult Education (they print a street address, a telephone number and an ky.gov e-mail address),
  so its policy pages were not fetched: left_out, as before. Lift: the owner supplies the address.
- **Wording differences.** 13 KAR 3:010 calls the program Kentucky Skills U and 3:020 to 3:060 Kentucky Adult Education, as each page prints it; both are kept as printed.
- **Not read.** The title page of Title 013 and its other chapters.

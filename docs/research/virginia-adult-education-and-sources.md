# Virginia: what `src/states/virginia.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the toolkit stamps `retrieved: 2026-12-14`, see section 7). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's
User-Agent, per-host rate limit, curl transport on a challenge). No host refused or challenged a request; every request answered 200. This note is the
record the header of `src/states/virginia.py` points to.

## 1. The code

**`src/states/virginia.py`** is corpus 1's file at `a4bc969` adapted. Five functions and two patterns are corpus 1's text, byte for byte, and are hashed by
`tests/virginia/test_virginia_adapted_file.py` (computed from corpus 1's file, not from this one): `code_to_text` and `_cut` (a Code of Virginia section page), `admincode_to_text`
(a rule or whole-chapter page of the Administrative Code), `effective_date` with `_RULE_HEAD` and `_EFF` (the newest `eff.` date of a single rule), and `_check_first_line`
(a section or rule is the cited one by its first line). What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Perkins plan reader (`dol_to_text`, `_check_dol`), the Board's guideline check (`_check_heading`) and the `_ADOPTED` version are not carried | no Perkins plan and no guideline PDF is held |
| `to_text`, `check_identity`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`, marker `va-node`) | the sources this corpus holds |

Tests: `tests/virginia/` (Title II plan fixtures from real portal nodes, with the four Section 427 question nodes; two real Code sections and the real chapter page of 8VAC20-30).

## 2. Counts

23 seed entries: 19 documents, 0 stubs, 4 watched index pages; 7 `left_out` items. Documents by type: title_ii_plan 11, statute 7, rule 1.

Hosts and requests (fetch log from the plan page on): `law.lis.virginia.gov` 28, `wioaplans.dol.gov` 18 (the plan page and 17 nodes; the home page is counted in Ohio's note): 46 requests,
46 distinct addresses, all recorded in the seed file (46 fetched, 46 recorded, reconciled by a script against the file). HTTP 200 for all.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes of the Combined State Plan for PYs 2024-2027, the newest the portal shows (G9; Virginia has no 2026 modification there); the forms
  are merged from 7 nodes (G4), the four Section 427 questions among them. The plan page is watched.
- (b) Statutes: Code of Virginia 22.1-223, 22.1-224, 22.1-225, 22.1-225.1 (adult education), 22.1-254.2 (high school equivalency testing), 53.1-10.1 (Prison Education Task Force) and 23.1-2906.1 (community college equivalency and workforce training).
- (c) Rules: 8VAC20-30 Regulations Governing Adult High School Programs. The General Educational Development certificates chapter (8VAC20-360) is repealed.
- (d) Agency policy and sub-statutory documents: none held. No page fetched printed the address of the Department of Education's web site; the fill pass (section 8) requested the three addresses it was given and all three were refused with HTTP 403.
- (e) Grant competition: none held; no request for proposal is printed on any page fetched.

## 4. G6, the pasted-prompt scan

For each of the 17 nodes the answer was compared with the node's federal prompt by eight-word sequences. Thirteen nodes share no sequence. Item d shares runs of 9 and 10 words, item f one of 10, the first Section 427
question node (493191) one of 8 and the performance indicators one of 8. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- The Code's chapter index prints each section's number first and its caption after it in the page's markup, but the page's text order shows the caption above the number. Reading the text order
  paired captions with the wrong numbers, and three wrong sections were fetched before the markup was read (22.1-255, 53.1-11, 23.1-2906.2; recorded in `left_out`). The seed entries use the
  captions the section pages themselves print.
- Virginia's plan is PYs 2024-2027 (no 2026 modification), so its Title II nodes carry no "2 Year Modification" label.
- The Code's adult education article (22.1-223 to 22.1-226) is small: 22.1-226 is repealed.
- Virginia's authorizing representative node prints a name, title and email, kept as published (G5).

## 6. Stubs and what lifts them

No stub. The gap is the Department of Education's own site: it refuses the Fetcher (section 8). Lift: the Department accepts the Fetcher, or the owner approves another way to read its pages.

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14 (its own date for the fetch); the first requests of this wave were logged at
2026-12-15T06:09Z, so the stamp and the note's date differ by one day.

## 8. Fill pass (2026-12-15 UTC): the Department of Education's adult education pages

Three addresses were given as leads: the Department's adult education page, its adult secondary completion options page and its HSE credential page (`www.doe.virginia.gov`, and
`doe.virginia.gov` for the third, as given). Each was requested once through `make_fetcher` and each was refused with HTTP 403 (the toolkit's curl transport on a challenge is part of
the Fetcher; the refusal stood). Three requests, three refusals; no variant of an address was tried. Nothing was held from the Department, no link printed on those pages is known, and so
no document under `/home/showpublisheddocument/` is held. They are recorded in the seed file's `left_out` with their status. No seed entry, document or snapshot changed.
Code of Virginia 22.1-254.2 was named as a lead "if not already held": it is held (`va-code-22-1-254-2`), so it was not requested.
The Department of Education's site refused every request made to it (one a second, 07:22:55 to 07:22:57 UTC), so Done-check (d) and (e) for Virginia stay empty on this evidence.

# Arizona: what `src/states/arizona.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the toolkit stamps `retrieved: 2026-12-14`, see section 7). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's
User-Agent, per-host rate limit, curl transport on a challenge). One host refused: www.azed.gov (section 6). This note is the record the header of `src/states/arizona.py` points to.

## 1. The code

**`src/states/arizona.py`** is corpus 1's file at `a4bc969` adapted. `azleg_html_to_text` and `_starts_with_green_section_number` (the Legislature's per-section page: the green section number
first in the heading paragraph, then one line per paragraph) and the patterns `_SECTION_NUMBER`, `_CITE` and `_PRINTED` are corpus 1's text byte for byte and are hashed by
`tests/arizona/test_arizona_adapted_file.py` (computed from corpus 1's file, not from this one). Corpus 1's `check_identity` (a page prints the section number its citation names, whole) is kept as `_check_statute` with its body unchanged. What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The section slice (`azleg_slice` and its helpers) and the Perkins plan are not carried | no sliced section and no Perkins plan is held |
| `to_text`, `check_identity`, `source_version`, `effective_date`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`, marker `az-node`) and a notes text for a section page | the sources this corpus holds |

Tests: `tests/arizona/` (Title II plan fixtures from real portal nodes, with the two Section 427 nodes; three real section pages: 15-232, 15-702, 15-217.01).

## 2. Counts

25 seed entries: 21 documents, 2 stubs, 2 watched index pages; 5 `left_out` items. Documents by type: title_ii_plan 11, statute 10. Stubs by cause: 2, both the Department of Education's host refusing the Fetcher (one requested and refused, one not requested after the refusal).

Hosts and requests: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Ohio's note), `www.azleg.gov` 11 (the Title 15 index and 10 sections), `www.azed.gov` 1 (refused): 28 requests,
28 distinct addresses, all recorded in the seed file (28 fetched, 28 recorded, reconciled by a script against the file). HTTP 200 for all but the one refusal.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Unified State Plan for PYs 2026-2027 (Mod), the newest the portal shows (G9); the forms are merged from 5 nodes (G4), the two Section 427 nodes among them.
- (b) Statutes: A.R.S. 15-191, 15-217, 15-217.01, 15-217.02, 15-232, 15-233, 15-234, 15-305, 15-702 and 15-1372.
- (c) Rules: none held. The State Board's and the Secretary of State's hosts refused corpus 1's Fetcher on 2026-12-03; no address for the Administrative Code is printed on any page fetched here, and none was composed.
- (d) Agency policy and sub-statutory documents: none held; two stubs (the plan prints the Department's Teaching and Learning page and its Adult Education Standards page; the host refused).
- (e) Grant competition: none held; the host that would print it refused.

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share no sequence. Item b (adult education and literacy activities) shares eight runs of 9, 8, 8, 133, 10, 15, 23 and 12 words, item c (corrections) two of 13 and 12,
item d (integrated English literacy and civics) two of 8 and 11, and the second Section 427 node (617391) one of 8. The 133-word run in item b is the longest of the wave: the state pasted a long passage of the Guide's prompt into its answer. The portal prints the answer apart from its prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- The Legislature's Title 15 index prints each section's number on the line before its caption. Reading the index text, the caption sits below its number; this was checked against the section pages' own headings before any entry was written.
- Arizona's plan page names the Section 427 assurance twice: node 617391 (the assurance, "Yes") and node 617676 (the answer, which refers to the Section 203 activities). Both are in the forms document.
- Two Department of Education addresses are printed on the nodes and became the stubs: Teaching and Learning (node 615966) and Arizona Adult Education Standards (node 614541). No other state address is printed on any node.
- Arizona's authorizing representative node prints a name, title and email, kept as published (G5).

## 6. Stubs and what lifts them

`az-ade-teaching-and-learning` (https://www.azed.gov/adultedservices/teaching-and-learning): HTTP 403, Cloudflare managed challenge, curl fallback refused (ADR-0018). `az-ade-adult-education-standards`: not requested after the refusal. Nothing else was done to get past the refusal.
What lifts both: a fetch the host answers (the owner removes the challenge for this client), or the pages' text from the owner. Until then Arizona holds no Department document.

## 7. Dates

Dates in this note are UTC. The toolkit stamps `retrieved` as 2026-12-14; the first requests of this wave were logged at 2026-12-15T06:09Z, so the stamp and the note's date differ by one day.

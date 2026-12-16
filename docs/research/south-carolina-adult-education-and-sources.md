# South Carolina: what `src/states/south-carolina.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher`; every request answered 200 and none was refused or challenged. Only the Title II plan is held: two of the state's hosts print notices that stop this corpus from holding their text.

## 1. The code

**`src/states/south-carolina.py`** is new in this corpus. It has only the standard Title II hooks (the shared `src/title_ii_plan.py`, marker `sc-node`): no other document is held, so there is no reader of its own and no
Word alt-text note. Tests: `tests/south-carolina/`, including the one that no document or snapshot of a notice host exists.

## 2. Counts

19 seed entries: 11 documents (all Title II plan items), 7 stubs, 1 watched page (and 6 `left_out` items). Stubs by cause: notice of the Department of Education 4 (three Office pages and the request for proposals), notice of the Legislative
Services Agency 3 (the Code chapter and two regulations).

Hosts and requests: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Alabama's note), `adulted.ed.sc.gov` 6, `ed.sc.gov` 3 (the State Board's index, the Terms page and the request for proposals), `www.ed.sc.gov` 2 (the Office's page and the IELCE grant page), `www.scstatehouse.gov` 7. 34 requests, 34 distinct addresses, all recorded in the seed file (reconciled by a script against the file).

## 3. Notices

- Department of Education (ed.sc.gov, adulted.ed.sc.gov): the User Agreement and Terms of Service (footer link "Privacy / Legal") prints "You may not modify, copy, reproduce, republish, upload, post, transmit or distribute in any way any
  material from our Site including code and software. Requests for permission to reproduce or distribute materials found on the Site should be sent to: Office of General Counsel". Under the notices rule: stop, hold nothing, stub.
- Legislative Services Agency (www.scstatehouse.gov): the Disclaimer (footer link) prints "This information is intended for personal, not commercial, uses." A non-commercial limit: stop, hold nothing, stub.
- Process lapse, disclosed: the first page of each host printed no notice itself, only the footer links; I requested the documents the pages link before I requested the notice pages, so 18 requests were made to the hosts (six of them at adulted.ed.sc.gov) where a
  stop at the first notice would have made fewer. The fetched bytes were kept in a scratch folder only (never in the repository) and deleted.
- Second lapse, disclosed: the Department's Terms page was fetched at 04:38:52Z, and two more requests to that host followed at 04:38:55Z (the 2025-30 request for proposals) and 04:39:09Z (the IELCE subgrant page) before its text had been read. Nothing from either is committed.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from the Combined State Plan for PYs 2026-2027 (Mod), node 585396 (15 portal nodes, 11 documents; forms merged from 5).
- (b) Statute: stub, S.C. Code Title 59, Chapter 43 (Adult Education Generally).
- (c) Rules: stubs, 43-237.1 (Adult Education Program) and 43-259 (Adult Education), sections of the 174-page Chapter 43 file.
- (d) Agency policy: stubs, the Guidelines and Regulations page, the High School Diploma approval page and the GED page. The annual Adult Education Assessment Policy was not found at an address (the resource lists load by script).
- (e) Grant competition: stub, the 2025-30 AEFLA request for proposals.

## 5. G6

Items a, b, c, d and f share runs of 8 to 11 words with the node's federal prompt (a 8; b 10; c 8 and 8; d 8 and 10; f 11; a Section 427 node 8). The portal prints the answer apart from the prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- The research leads for legislature regulation files (2566.doc, 2942.DOC, 2138.DOC) are three past amendments of Regulation 43-259 Graduation Requirements (1997, 2002, 2006), legacy Word files this corpus cannot read; the
  adult education regulations are in the State Board's chapter file, which the Board's index addresses.
- The Department's adult education site loads its resource lists (assessment policy, compliance monitoring tool) by script; the pages' own bytes print no document address.

## 7. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC.

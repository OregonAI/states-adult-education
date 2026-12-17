# South Carolina: what `src/states/south-carolina.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher`; every request answered 200 and none was refused or challenged. Held: the Title II plan and, from the Legislature's site under the owner's ruling of 2026-12-15 (statutes and rules are held where a site prints a reuse notice), the Code of Laws chapter on adult education and two State Board regulations. The Department of Education's site prints a notice that forbids copying; that is not decided, and its instruments are stubs.

## 1. The code

**`src/states/south-carolina.py`** is new in this corpus. It has the standard Title II hooks (the shared `src/title_ii_plan.py`, marker `sc-node`) and, from 2026-12-16, readers of its own as corpus 1's South Carolina module has them: a Code of Laws chapter page (the `contentsection` block) and a regulation cut from the Legislature's Chapter 43 PDF between two printed headings (corpus 1's `_pdf_cut`, on the shared `perkins_pdf.layout_pages`, which refuses a scan and a PDF whose first page does not print the chapter's title). Each Legislature document's curator notes print the disclaimer sentence (section 3). No Word alt-text note: no Word file is held. Tests: `tests/south-carolina/`, including the one that no document or snapshot of a Department of Education host exists.

## 2. Counts

19 seed entries: 14 documents (11 Title II plan items, 1 statute, 2 rules), 4 stubs, 1 watched page (and 8 `left_out` items). Stubs by cause: notice of the Department of Education 4 (three Office pages and the request for proposals; not decided). The Legislative
Services Agency's 3 (the Code chapter and two regulations) were stubs until the owner's ruling of 2026-12-15 and are held.

Hosts and requests: `wioaplans.dol.gov` 16 (the plan page and 15 nodes; the home page is counted in Alabama's note), `adulted.ed.sc.gov` 6, `ed.sc.gov` 3 (the State Board's index, the Terms page and the request for proposals), `www.ed.sc.gov` 2 (the Office's page and the IELCE grant page), `www.scstatehouse.gov` 7 on 2026-12-16 in the first pass, plus 2 on 2026-12-16 for the ruling (the Code chapter page and the chapter file, each once more). 36 requests, 34 distinct addresses, all recorded in the seed file (reconciled by a script against the file).

## 3. Notices

- Department of Education (ed.sc.gov, adulted.ed.sc.gov): the User Agreement and Terms of Service (footer link "Privacy / Legal") prints "You may not modify, copy, reproduce, republish, upload, post, transmit or distribute in any way any
  material from our Site including code and software. Requests for permission to reproduce or distribute materials found on the Site should be sent to: Office of General Counsel". This forbids copying an agency's documents and is not decided: hold nothing, stub.
- Legislative Services Agency (www.scstatehouse.gov): the Disclaimer page (footer link, read 2026-12-15, https://www.scstatehouse.gov/disclaimer.php) prints "This information is intended for personal, not commercial, uses." The owner ruled on
  2026-12-15 that statutes and rules are held where the official site prints a general reuse notice, with the state's notice printed on the document. So the Code chapter (Title 59, chapter 43) and Regulations 43-237.1 and 43-259 are held, and each
  document's curator notes print the sentence, name the disclaimer page and say that the document's own source does not print it (the Code page links the disclaimer in its footer; the chapter PDF prints nothing of it). The disclaimer page was
  not requested again. Not decided, not touched: the Department of Education's documents (the first notice above).
- Process lapse, disclosed: the first page of each host printed no notice itself, only the footer links; I requested the documents the pages link before I requested the notice pages, so 18 requests were made to the hosts (six of them at adulted.ed.sc.gov) where a
  stop at the first notice would have made fewer. The fetched bytes were kept in a scratch folder only (never in the repository) and deleted.
- Second lapse, disclosed: the Department's Terms page was fetched at 04:38:52Z, and two more requests to that host followed at 04:38:55Z (the 2025-30 request for proposals) and 04:39:09Z (the IELCE subgrant page) before its text had been read. Nothing from either is committed.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from the Combined State Plan for PYs 2026-2027 (Mod), node 585396 (15 portal nodes, 11 documents; forms merged from 5).
- (b) Statute: held, S.C. Code Title 59, Chapter 43 (Adult Education Generally), four sections (59-43-10, -20, -25, -30).
- (c) Rules: held, 43-237.1 (Adult Education Program) and 43-259 (Adult Education), each cut from the 174-page Chapter 43 file between its printed heading and the next rule's. Regulations 43-229 (the Palmetto Unified School District's defined program), 43-234 (grades 9-12 and graduation requirements) and 43-265 (parenting/family literacy) were read in the same file and are not held: their subject is not adult education or high school equivalency under the spec's Scope (the seed's `left_out` says why, and which part of 43-229 and which goal of 43-265 comes closest).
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

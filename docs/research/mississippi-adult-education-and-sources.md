# Mississippi: what `src/states/mississippi.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher`. No refusal and no challenge. The three hosts recorded as refusing corpus 1 (www.mdek12.org, www.dol.gov, www2.ed.gov) were not requested.

## 1. The code

**`src/states/mississippi.py`** is new in this corpus. It has only the standard Title II hooks (the shared `src/title_ii_plan.py`, marker `ms-node`): the one other document is a PDF read by the shared
reader. No Word file is held, so no alt-text note. Tests: `tests/mississippi/`.

## 2. Counts

13 seed entries: 12 documents, 0 stubs, 1 watched page (and 5 `left_out` items). Documents by type: title_ii_plan 11, procedure 1.

Hosts and requests: `wioaplans.dol.gov` 18 (the plan page and 17 nodes; the home page is counted in Alabama's note), `www.sos.ms.gov` 4 (leads; 2 x 200, 2 x 404), `www.mccb.edu` 1 (a lead; 404).
23 requests, 23 distinct addresses, all recorded in the seed file (reconciled by a script against the file).

## 3. Notices read before holding

The guidelines print "Copyright© 2017 by Mississippi Community College Board" and "Updates will be posted at www.mccb.edu": an ordinary copyright line, not a request not to copy.
No page of the Board's web site was read (its adult education page answered 404).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents (PYs 2024-2027, Combined; node 452016, newest the portal shows; forms merged from 7 nodes).
- (b) Statute: none held; Title 37 chapter 35 is shown only by republishers.
- (c) Rule: none held; 9 Miss. Code R. 3-10.1, 3-11.1 and 3-12.1 are shown only by republishers.
- (d) Agency policy and manuals: held, the Office of Adult Education Program Guidelines, July 1, 2026 to June 30, 2027.
- (e) Grant competition: not held (no address).

## 5. G6

Items b and d share runs of 32, 34 and 63 (b) and 8, 14 and 12 (d) words with the node's federal prompt; the third GEPA node and the indicators one of 8. The portal prints the answer apart from the prompt and the mirror holds every answer whole.

## 6. Found beyond the research notes

- The Secretary of State's file 00000798c.pdf is the Office of Adult Education Program Guidelines, July 1, 2026 to June 30, 2027 (updated March 2026), 101 pages: confirmed from the file. It prints no Administrative Code citation.
- File 00000692c.pdf is the Mississippi Virtual Community College manual (August 2024) and does not mention adult education; not held.
- Two of the four Secretary of State leads (/ACCode/00000117c.pdf, /ACCode/00000303c.pdf) are 404: not retried.
- The held guidelines are a state manual of policy for local providers; the document is `procedure` (the file itself calls its contents policies and procedures).

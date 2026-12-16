# Oklahoma: what `src/states/oklahoma.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-15 (UTC). Every fetch went through `src/ingest.py` `make_fetcher`, each address once; the fetch log was kept outside the repository.

## 1. The code

`src/states/oklahoma.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ok-node`), reads a page of oklahoma.gov as its `<main>` element, and cuts chapter 35 from the PDF of the whole of Title 780 (from the line that is the chapter's heading, which the contents row, with its dot leaders, is not, to the last line). Other PDFs and the Word files are read whole by the shared readers. Fixtures (real bytes): `tests/fixtures/oklahoma/`, including pages 2 and 66 to 69 of the rules PDF; tests: `tests/oklahoma/`.

## 2. Counts, hosts and reconciliation

37 seed entries: 34 documents (title_ii_plan 11, policy 15, procedure 1, grant_competition 6, rule 1), 2 stubs, 1 watched page; 10 `left_out` items.

| Host | Requests | Result |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page and 15 nodes) | 200 each |
| `oklahoma.gov` | 29 (the program's home page and 8 pages, 4 policy and notice pages, 15 PDF and Word files, the rules PDF) | 200 each |

**Reconciliation: fetched 45, recorded 45.** No refusal and no challenge.

## 3. Notices

The footer prints "Copyright (c) State of Oklahoma". The Department's Policies and Disclaimers page, the State's policy disclaimers page, the Linking Policy and the Copyright Act and Protection Acts page were each read once: a warranty disclaimer, a link-request process and a Digital Millennium Copyright Act agent notice. None bars copying, asks for bulk download, or sets a licence.

## 4. The plan held

PYs 2026-2027 (Mod), a Combined Plan (node 585366), 15 Title II nodes as 11 documents; each carries the `combined-plan` tag.

## 5. Done-check

(a) held. (b) statutes: none; the leads gave only republishers, and no fetched page prints the official address. (c) OAC 780:35 held, from the 2026 title PDF. (d) 15 policy documents and pages held; the youth dual enrollment process is a scan (stub). (e) the 2022-2026 directions, rubric, Q&A, demonstrated-effectiveness guidance and two pages held; the 2026-2030 application is a blank form (stub).

## 6. G6

Counting method: a run is a stretch of whitespace-separated tokens with their punctuation attached, so a count by words alone can differ.

Item a 38; b 35, 47, 9, 8, 133; c 8, 15, 15; d 9, 21, 8, 26, 12, 37; node 617571 8; node 617856 14, 8, 14, 8, 14. Answers are mirrored whole.

## 7. Owner decisions and things the spec did not foresee

1. The Division's competition documents are the 2022-2026 cycle, linked as current; the 2026-2030 application (a Word file, not linked on any fetched page) is a stub as a blank application. Should blank applications be held?
2. The rules are held from the whole-title PDF, effective July 11, 2026; a later edition replaces the cut when the PDF is replaced (the entry is rechecked quarterly).
3. The statutes (70 O.S.) have no official address on any fetched page.
4. The youth dual enrollment process (16-17 year olds by subject) is a scan and needs OCR.

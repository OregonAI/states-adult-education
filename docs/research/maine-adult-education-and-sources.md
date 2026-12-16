# Maine: what `src/states/maine.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log and every fetched body were kept from the first request, outside this repository.

## 1. The code

`src/states/maine.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `me-node`) and reads a page of the Department of Education's adult education section (`www.maine.gov/doe`) as the block `<div id="maincontent2">`, without the section menu, the site chrome and the "Back to top" link (`maine_page_to_text`; a page with no such block is refused). The Legislature's chapter PDF is read whole by the shared PDF reader and the Secretary of State's rule chapters (Word) by the toolkit's reader. A rule prints its history, not one date, so no effective date is recorded for it. Fixtures in `tests/fixtures/maine/` (real bytes): five portal nodes and two pages; tests in `tests/maine/`.

## 2. Counts, hosts and the reconciliation

28 seed entries: 22 documents (title_ii_plan 11, policy 6, rule 4, statute 1), 1 stub (rule chapter 222, a legacy `.doc`), 5 watched pages; 5 `left_out` items beyond the class statements.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 19 (the home page, the plan page, 17 nodes) | 200 each |
| `www.maine.gov` | 17 (12 pages of the adult education section, the Secretary of State's rules list, 4 rule chapters) | 200 each |
| `www.mainelegislature.org` | 3 (Title 20-A contents, chapter 315 section list, chapter 315 PDF) | 200 each |

**Reconciliation: fetched 39, recorded 39.** No host refused a request.

## 3. The plan held

The portal's home page maps Maine plans for 2016, 2018, 2020, 2022 and 2024 and no 2026 plan; the newest is **PYs 2024-2027, a Unified Plan** (plan node 451991, badge "Unified Plan"; no `combined-plan` tag). Its 17 Title II nodes are held as 11 documents (the forms group is seven nodes: certifications, assurances, the authorizing representative and the four Section 427 questions).

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes.
- (b) Statutes: 20-A M.R.S. chapter 315, Adult Education, whole. No HSE or custody statute has a printed address (Title 20-A's contents lists none by title).
- (c) Rules: 05-071 chapters 221, 225, 229 and 230 held; 222 a stub (legacy `.doc`). Chapter 127 (general diploma requirements) left out under G13 (row 5.3).
- (d) Policy and manuals: six pages of the adult education section. The MCCA guidance, the MaineSTARS intake form and the policies and procedures the Grants page says the State Team drafts are on Schoology; no fetched page prints a public address, so they are recorded in `left_out`, not stubs.
- (e) Grant competition: no request for applications has a printed address; the Grants & Subsidy page is held as policy.

## 5. G6, the pasted-prompt scan

Item b (490471) shares runs of 11, 92 and 11 words with its prompt, item c (490756) one of 9, item d (491041) runs of 25 and 18, the indicators (493321) one of 8. No other Maine node shares a run of 8 words; four print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Legislature's chapter PDF prints the Revisor's notice that the State claims a copyright in its codified statutes and requires a republication to include the disclaimer it quotes; the disclaimer is part of the held text (it is not a prohibition, so the chapter is held). The Revisor also asks for one copy of any statutory publication.
- The Secretary of State's list calls chapter 225 "Adult High School Completion Programs"; the Word file's own title is "High School Completion".
- The Department's section pages are short descriptions; the working documents (guidance, intake form, policies) are kept in Schoology groups.

## 7. Owner decisions this state raised

1. Whether to send the Revisor of Statutes the copy of a statutory publication its notice asks for.
2. Whether the Department will print a public address for its MCCA guidance, MaineSTARS intake form, policies and procedures and the Title II request for applications.

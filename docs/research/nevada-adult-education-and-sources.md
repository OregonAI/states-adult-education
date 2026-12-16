# Nevada: what `src/states/nevada.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/nevada.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `nv-node`); reads a page of the Department of Education's site (`doe.nv.gov`, a Next.js site) as its `main-content` block (a page with none is refused); and reads the Legislature's chapter pages of the Nevada Revised Statutes and Nevada Administrative Code, cut to the section range an entry names (the revision stamp and chapter heading kept, the table-of-contents rows not read, the page read as Windows-1252). A one-section or range entry is checked against its citation: the first and last section headings the cut prints must be the cited ones. PDFs are read whole by the shared reader. Fixtures in `tests/fixtures/nevada/` (real bytes): five portal nodes, one Department page and two Legislature chapter pages; tests in `tests/nevada/`.

## 2. Counts, hosts and the reconciliation

47 seed entries: 41 documents (title_ii_plan 11, policy 15, procedure 1, grant_competition 3, statute 3, rule 8), 4 stubs (all procedure or policy on one refused host), 2 watched pages; 13 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 17 (home page, plan page, 15 nodes) | 200 each |
| `doe.nv.gov` | 14 | 200 each |
| `webapp-strapi-paas-prod-nde-001.azurewebsites.net` (the Department's content host) | 7 | 200 each |
| `www.leg.state.nv.us` / `leg.state.nv.us` | 5 / 1 (the NRS 389 address as the Department prints it, which redirects to www) | 200 each |
| `nevadaadulteducation.org` | 1 | 403 Refused |

**Reconciliation: fetched 45, recorded 45.** One host refused: `nevadaadulteducation.org` (the Department's adult education site, which holds the ABE Administrators Handbook, the Assessment Policy, the Distance Education Policy and the Data Dictionary). One request was made, it was refused, nothing was done to get past it, and the four documents are stubs whose reason names the refusal and the lift. No notice against copying was found on `doe.nv.gov` or the Legislature's pages (an ordinary copyright footer).

## 3. The plan held

The portal's home page maps Nevada plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Unified Plan** (plan node 585321; no `combined-plan` tag). Its 15 Title II nodes are held as 11 documents.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: NRS 390.055 and 390.065 (HSE, including the permission 16 and 17 year olds need), NRS 389.160.
- (c) Rules: NAC 387.190 and 387.330, NAC 389.674 and 389.680, NAC 390.018, 390.105 to 390.155, 390.470 to 390.500, chapter 388H (incarcerated persons).
- (d) Policy and manuals: 13 pages of the Department, two HSE policies, the Adult High School Program Handbook; four stubs on the refused host.
- (e) Grant competitions: the two 2026 requests for proposals and the applicants' FAQ.

## 5. G6, the pasted-prompt scan

Counting method: a run is a stretch of whitespace-separated tokens with their punctuation attached, so a count by words alone can differ.

Item b (614961) shares runs of 16, 24, 51, 28, 11 and 8 words with its prompt; item c (615246) 8 and 49; item d (615531) 9 and 10; item f (616386) 12; the Section 427 node (617526) 8. The other nodes share no run of 8 words. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The lead addresses for the FY26 IELCE request for proposals and the FAQ on the content host are linked by the Department's Grant Information page, which also links the Basic Instruction request for proposals (not in the leads); the FY23 competition is not linked there and is left out.
- NAC 389.695 and 389.699, which the Department's regulations page lists, are no longer sections of NAC 389: the NAC 390.117 note reads "Substituted in revision for NAC 389.695".
- The corpus 1 note said no scope term was needed; here NAC 388H (education of incarcerated persons) is held whole under the ruling of 2026-12-14.

## 7. Owner decisions this state raised

1. Whether the Department will admit the corpus's fetcher at `nevadaadulteducation.org`, or post its handbook and policies on `doe.nv.gov` (four stubs wait on it).
2. The NRS 388H statute (education of incarcerated persons) has no official address printed on a fetched page; it is not held.

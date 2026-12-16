# Vermont: what `src/states/vermont.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log and every fetched body were kept from the first request, outside this repository.

## 1. The code

`src/states/vermont.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `vt-node`), reads a section of the Legislature's Vermont Statutes Online from the block `<div id="main-content">` (`statute_page_to_text`; a page with no such block is refused), without the print button, the unofficial-copy note, the breadcrumb and the sidebar, and reads the revision the Agency's manual prints in each page footer as `source_version`. The manual is a PDF read whole by the shared reader. Fixtures in `tests/fixtures/vermont/` (real bytes): five portal nodes and the statute page; tests in `tests/vermont/`.

## 2. Counts, hosts and the reconciliation

18 seed entries: 13 documents (title_ii_plan 11, statute 1, procedure 1), 2 stubs (procedure, on the Agency's host), 3 watched pages; the `left_out` list records every fetched address.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page, 15 nodes; the home page is counted in Maine's note) | 200 each |
| `legislature.vermont.gov` | 4 (Title 16 index, section 945, chapter 23 section list, the manual filed as testimony) | 200 each |
| `education.vermont.gov` | 1 (the AEL initiatives and resources page, a lead) | **403, refused** |

**Reconciliation: fetched 21, recorded 21.** Corpus 1 fetched 140 pages of `education.vermont.gov` without a refusal; the 403 is new, and the build stopped on the host at once.

## 3. The plan held

The portal's home page maps Vermont plans for 2016 to 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585421; `combined-plan` tag). Its 15 Title II nodes are held as 11 documents.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: 16 V.S.A. section 945, the one adult education section of chapter 23.
- (c) Rules: none held; the State Board's rules have no printed address (the Legislature links only a Lexis/Nexis host).
- (d) Policy and manuals: the Agency's Adult Diploma Program Pilot Policy Manual (revised March 13, 2026, from the Legislature's copy); two stubs on the Agency's host.
- (e) Grant competition: none found at a printed address.

## 5. G6, the pasted-prompt scan

Item d (615631) shares runs of 8, 9 and 17 words with its prompt, the Section 427 statement (617626) one of 8. No other Vermont node shares a run of 8 words; four print no prompt apart from the heading. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Legislature's site says on each statute page that the Vermont Statutes Online "is an unofficial copy of the Vermont Statutes Annotated that is provided as a convenience"; the conversion notes of the document quote it.
- The Agency's pilot policy manual is on the Legislature's host as a witness document (follow-up testimony on S.313); the Agency's own posting could not be reached, so a later edition may exist.

## 7. Owner decisions this state raised

1. Whether the Agency of Education's host (`education.vermont.gov`, 403 to the fetcher in this run only) may be fetched again later, or the Agency asked how it wants an automated reader to reach its policy manual, assessment manual, guidelines and grant conditions.
2. Whether the manual should be held from the Legislature's copy (done here, labelled) or only from the Agency's own site.

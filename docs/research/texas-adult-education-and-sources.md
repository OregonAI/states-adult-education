# Texas: what `src/states/texas.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). The fetch log was kept from the first request and reconciled against `_meta/sources/texas.yml` by address (section 2).

## 1. The code

`src/states/texas.py` holds: the Title II hooks (the shared reader `src/title_ii_plan.py`, marker `tx-node`); a reader for the Texas Education Agency's pages
(`tea.texas.gov`: the page's `h1`, then `div#content`, with an identity check that the first line is the seed title, because the agency's FAQ page prints the
eligibility page's title as link text); and a cut of one rule section from a chapter PDF (`rule_section_to_text`, the shared `cut_lines`), with an
`effective_date` hook that reads a single section's history note. Tests: `tests/texas/` (the Title II fixture the spec requires is five real portal nodes in
`tests/fixtures/texas-title-ii/`; two real agency pages in `tests/fixtures/texas/`; the PDF tests read the committed snapshots).

## 2. Counts, hosts and the reconciliation

51 seed entries: 30 documents (title_ii_plan 11, statute 2, rule 5, policy 1, procedure 11), 14 stubs, 7 watched pages; 11 `left_out` items.
Stubs by cause: script shell 10 (19 TAC 89.41 to 89.47 on the Secretary of State's application, Education Code 7.111 and 48.302 on the Legislature's pages),
size 1 (the content standards), blank form 4 (the enrollment intake form, three agency forms for 16 and 17 year olds, one on a file-sharing address).

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 17 (home page, plan page, 15 Title II nodes) | 200 each |
| `www.twc.texas.gov` | 20 | 200 each |
| `tea.texas.gov` | 7 | 200 each |
| `statutes.capitol.texas.gov`, `www.statutes.legis.state.tx.us` | 1 each | 200, an application shell (250,874 bytes, identical) |
| `texas-sos.appianportalsgov.com` | 2 | 200, a script shell (one request was to a truncated address, my error, recorded in `left_out`) |
| `twc-texas-gov.bonfirehub.com` | 1 | 200, a page that loads its list by script |

**Reconciliation: fetched 49, recorded 49.**

## 3. The plan held

The portal's home page maps Texas plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (node 585411). The 15 Title II
nodes were copied from the plan page.

## 4. Done-check, the five classes

(a) 11 documents from 15 nodes. (b) Labor Code 315 and 317 held from the Commission's own PDFs; Education Code 7.111 and 48.302 stubs. (c) 40 TAC 805 whole; 800.68, 800.78,
800.79, 800.80 cut from chapter 800; 19 TAC 89.41 to 89.47 stubs. (d) the guides, the distance learning policy, the PY 2026-27 measures paper, the form instructions and six
agency pages held; the content standards a stub. (e) none: the competitions are posted in a script-loaded portal.

## 5. G6, the pasted-prompt scan

Item b (node 615051) shares five eight-word runs with its prompt (9, 21, 18, 11, 8 words); item d (node 615621) two runs of 8; the Section 427 node 617616 one run of 8. Every
answer is mirrored whole.

## 6. Found beyond the research notes

- The Commission's statutes page (`primary-enabling-state-statutes`) lists its own PDF of each Labor Code chapter it administers; the Legislature's page is a shell. The
  Commission's PDF is the only readable text of chapters 315 and 317.
- The Commission's chapter 800 holds four sections on AEL funds (800.68, 800.78 to 800.80); 40 TAC 800.68 was a search lead, the other three were found by reading the PDF.
- The TWC Linking Policy asserts copyright and forbids presenting TWC content as one's own: an ordinary copyright footer, recorded.
- The agency's content standards PDF is 30.6 MB (218 pages).

## 7. Owner decisions this state raised

1. Snapshot size: whether a 30.6 MB PDF may be committed (then `tx-twc-ael-content-standards` becomes a document).
2. Whether the Commission's copyright assertion in its Linking Policy, and the Texas Education Agency's footer ("© Copyright 2026 Texas Education Agency. All Rights Reserved.", printed on each of the six agency pages held), need more than the attribution every document carries.
3. Chapter 800 sections 800.71 to 800.77 and 800.81 (deobligation provisions that apply to every program's funds) are left to the corpus that owns the general rule.
4. The four cuts of chapter 800 each carry a copy of the 505 KB chapter PDF, as North Carolina's two cuts of one code PDF do.

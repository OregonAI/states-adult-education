# Michigan: what `src/states/michigan.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each
address once. Michigan was built after a machine restart, so its fetch log is complete: it was kept from the first request, outside this repository.

## 1. The code

`src/states/michigan.py` is written for this corpus. Corpus 1's Michigan module (`OregonAI/states-career-technical-education` at a4bc969) reads the Legislature's html pages of
career and technical education sections and its executive orders; this corpus holds none of those, so none of its readers is carried. The new module routes the portal's Title II nodes to the
shared `src/title_ii_plan.py` (marker `mi-node`), checks that a statute PDF's section heading is the cited section (`_check_statute`, the number read whole: 388.170 is not 388.1707), and reads the
compilation a statute PDF's footer names ("Complete Through PA 114 of 2026") as `source_version`. The statute PDF is read whole by the shared PDF reader. `www.michigan.gov` refused both Department pages, so no Department
page reader is written. Fixtures in `tests/fixtures/michigan/` (real bytes): five portal nodes and the statute PDF; tests in `tests/michigan/`.

## 2. Counts, hosts and the reconciliation

15 seed entries: 12 documents (title_ii_plan 11, statute 1), 2 stubs (policy), 1 watched page; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 17 (home page, plan page, 10 single nodes, 5 forms nodes) | 200 each |
| `www.legislature.mi.gov` | 1 (MCL 388.1707, PDF) | 200 |
| `www.michigan.gov` | 2 (the two Department pages) | 403 each |

**Reconciliation: fetched 20, recorded 20.** Each is the `url` or a `bundle_urls` address of an entry, or the home page, which `left_out` names with its status. The two refusals are stubs and are named in `left_out`.
Refusals: `www.michigan.gov` answered HTTP 403 to both addresses (one request each, not retried). `tests/michigan/test_michigan_seed_and_fixtures.py` checks the structure.

## 3. The plan held

The portal's home page maps Michigan plans for 2016, 2018, 2020, 2022, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585291). Its 15 Title II nodes are held as 11 documents
(the five forms nodes merged into `mi-title-ii-plan-forms`). The plan's answers print no address of an official Michigan page.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes; the plan page is watched.
- (b) Statutes: MCL 388.1707 held (the brief's address). No fetched page printed any other statute address, so the school-leaving and equivalency provisions and the Corrections Code's education provisions were not reached.
- (c) Rules: none. The Administrative Code's only index is a POST search form.
- (d) Policy, manuals, sub-statutory: none; the two Department pages are refused stubs.
- (e) Title II grant competition: none found.

## 5. G6, the pasted-prompt scan

Item c (615216) shares runs of 11 and 16 words with its prompt; item d (615501) runs of 34, 15, 20, 47 and 38; the Section 427 pointer (617781) one of 8. No other Michigan node shares a run of 8 words; four nodes print no prompt apart from the heading.
Every answer is mirrored whole.

## 6. Found beyond the research notes

- The performance indicators node and the forms nodes read through the shared reader without change.
- The authorizing representative's name and e-mail are kept as the state published them (G5).
- The statute PDF carries a running footer on every page ("Michigan Compiled Laws Complete Through PA 114 of 2026", "Rendered ...", "Courtesy of legislature.mi.gov"); it stays in the text and the document's notes say so.

## 7. Owner decisions this state raised

1. Whether to name addresses on the Legislature's site for the school-leaving, high school equivalency and corrections education provisions of the Michigan Compiled Laws (no fetched page printed one; none was guessed).
2. Whether to supply the two refused Department pages (or allow another route), since the Department's policies, procedures and grant announcements sit behind the same refusal.
3. Whether the Legislature's home page may be requested as an index for the statutes (it was not a lead in the brief).

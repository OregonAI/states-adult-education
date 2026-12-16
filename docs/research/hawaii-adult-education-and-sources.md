# Hawaii: what `src/states/hawaii.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge), each address once. The fetch log was kept from the first request, outside this repository.

## 1. The code

`src/states/hawaii.py` is written for this corpus. It routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `hi-node`) and reads a page of the Department of Education's site (`hawaiipublicschools.org`, WordPress) as its `<main>` element (a page with none is refused). A file the Department posts as a copy of a federal publication carries the `repost` tag and a note, written by the `extra_notes` hook, that it is a repost with the Department's address as the source. PDFs are read whole by the shared reader. Fixtures in `tests/fixtures/hawaii/` (real bytes): five portal nodes, the adult education page and a Board rule PDF; tests in `tests/hawaii/`.

## 2. Counts, hosts and the reconciliation

22 seed entries: 18 documents (title_ii_plan 11, policy 5, rule 2), 2 stubs (statutes), 2 watched pages; 9 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 16 (plan page and 15 nodes; the home page is counted in Nevada's note) | 200 each |
| `hawaiipublicschools.org` | 5 (the site challenged the Python client; the fetcher's curl transport got HTTP 200) | 200 each |
| `boe.hawaii.gov` | 3 | 200 each |
| `capitol.hawaii.gov` | 1 | 403 Refused |

**Reconciliation: fetched 25, recorded 25.** One host refused: `capitol.hawaii.gov` (the Hawaii Revised Statutes). One request, refused, nothing more asked of it; `data.capitol.hawaii.gov` was not requested.

## 3. The plan held

The portal maps Hawaii plans for 2016, 2018, 2022, 2024 and 2026 (no 2020); the newest is **PYs 2026-2027 (Mod), a Unified Plan** (plan node 585236; no `combined-plan` tag). Its 15 Title II nodes are held as 11 documents. Four later nodes on the plan page (641951 and following) are Vocational Rehabilitation forms and were not requested.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes.
- (b) Statutes: HRS 302A-432 and 302A-434 are stubs (HTTP 403); the Department's page quotes both sections and is held.
- (c) Rules: HAR 8-33 (adult education fees) and 8-12 (compulsory attendance exceptions).
- (d) Policy: the adult education page, the 2026 announcement of the unified school, the AEFLA grants page, the English language proficiency standards and the grant program overview (the last two reposts of federal files).
- (e) Grant competitions: none found; the grants page records the 2024-28 awards.

## 5. G6, the pasted-prompt scan

Counting method: a run is a stretch of whitespace-separated tokens with their punctuation attached, so a count by words alone can differ.

Item b (614876) shares runs of 9 and 8 words with its prompt; item c (615161) 8, 12 and 21; item d (615446) 19, 11, 18, 19, 9, 24 and 13; the Section 427 node (617441) 8. The other nodes share no run of 8 words. Every answer is mirrored whole.

## 6. Found beyond the research notes

- The Department's adult education page quotes HRS 302A-432 and 302A-434 in full and links them on `www.capitol.hawaii.gov`; the leads' statute addresses were on `data.capitol.hawaii.gov`, which the brief did not allow.
- The ELP standards PDF has a logo-only back cover (page 96), declared in `no_text_pages` after the page was rendered and looked at.
- The Department's pages keep zero-width spaces its editor typed, as published.
- The lead for HAR 8-33 showed only a republisher; the Board's own PDF address is printed on its Administrative Rules page.

## 7. Owner decisions this state raised

1. Whether `data.capitol.hawaii.gov` (the Legislature's data host) may be requested for HRS chapter 302A, given that `capitol.hawaii.gov` refused the fetcher.
2. Whether the Department's reposts of federal files (the ELP standards, the grant overview) belong in the corpus or only the federal originals in federal-reference.

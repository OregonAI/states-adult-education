# Tennessee: what `src/states/tennessee.py` is, what was found beyond the research notes, what could not be found

Dated 2026-12-16 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). The fetch log was kept from the first request and reconciled against `_meta/sources/tennessee.yml` by address (section 2).

## 1. The code

`src/states/tennessee.py` holds: the Title II hooks (the shared reader `src/title_ii_plan.py`, marker `tn-node`) and a reader for the pages of the
Department of Labor and Workforce Development's Adult Education section on `www.tn.gov`: the page's `article` rendered by the shared tree reader, cut
before the line "Explore Adult Education", where four of the pages hold a sidebar of boxes that repeats the section's menu inside the article. The
identity check is that the page's heading (its first line) is the seed title. The department prints `Effective Date: <date>` on its policy pages, which the
shared label reader takes; its information pages print none, so their `effective_date` is empty. The policy PDF goes through the shared PDF reader.
Tests: `tests/tennessee/` (the Title II fixture the spec requires is five real portal nodes in `tests/fixtures/tennessee-title-ii/`; two real department pages
in `tests/fixtures/tennessee/`).

## 2. Counts, hosts and the reconciliation

28 seed entries: 21 documents (title_ii_plan 11, policy 6, procedure 4), 3 stubs (all blank forms), 4 watched pages; 10 `left_out` items.

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page, 17 Title II nodes) | 200 each |
| `www.tn.gov` and `tn.gov` | 15 for 13 addresses | 200 each, after two connection resets (the provider resources page and the distance education policy page were each requested a second time and served) |

The portal's home page (one request for all five states of the wave) is counted in `texas.yml`.

**Reconciliation: fetched 33, recorded 31 distinct addresses (two requested twice), none missing from the seed list.**

## 3. The plan held

The portal's home page maps Tennessee plans for 2016, 2018, 2020 and 2024; the newest is **PYs 2024-2027, a Combined Plan** (node 452121). It has no
modification label, so each node's heading is its second line. The 17 Title II nodes were copied from the plan page.

## 4. Done-check, the five classes

(a) 11 documents from 17 nodes. (b) No statute: no fetched page prints an address for the Tennessee Code. (c) No rule: the State Board of Education's
rules 0520-01-02-.05 and -.06 are named by the leads, but no fetched page prints an address for them; the only address a lead gave is a 2019 meeting attachment
(an old edition), not requested. (d) Five local program policies, the Services for Minors policy and four information pages held; three blank forms stubbed;
no assessment policy or manual is linked by the department's pages. (e) None: the plan says a competition was held in 2023 and the next is due in early 2027;
no page prints an address for a request for applications.

## 5. G6 (prompt text pasted into the answers)

By 8-word runs against the portal's federal prompts: item c one run of 22 words, item d one of 12, the performance indicators one of 8; no other node shares one.

## 6. Notices

The department's footer prints no copyright, terms or robots statement on any page fetched; the Web Policies page was not requested.

## 7. Owner decisions this state raised

1. The distance education policy page (`tn-ae-distance-education-policy`) and the provider resources page were each requested twice, after a connection reset, and are held or watched from the second answer; the spec says one GET per address. The text held is exactly what the second answer printed. If the second request is not allowed to stand, the document becomes a stub and the page is dropped from the watch list.
2. The index pages that the Tennessee seed addresses were copied from were not kept as snapshots, so "printed on a fetched page" cannot be re-proved offline for them; the same is true of Texas, Wisconsin and New Jersey. Someone with network access should re-check those addresses before merge.

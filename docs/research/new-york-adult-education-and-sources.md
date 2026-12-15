# New York: what `src/states/new-york.py` is, what was found beyond the research notes, what could not be read

Dated 2026-12-15 (UTC). Every fetch was made through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl
transport on a challenge). The fetch log was kept from the first request and reconciled against `_meta/sources/new-york.yml` by address (section 2).

## 1. The code

`src/states/new-york.py` holds the Title II hooks only (the shared reader `src/title_ii_plan.py`, marker `ny-node`). New York's own hosts
(`www.acces.nysed.gov`, `www.nysed.gov`) were all refused, so no reader for a New York page, statute or rule exists in this module; none was
written for pages nobody could fetch. The Title II fixture the spec requires before any Title II document is five real portal nodes in
`tests/fixtures/new-york-title-ii/` (certifications, representative, the Section 427 pointer, the corrections item and the indicators), tested in
`tests/new-york/test_new_york_title_ii_plan.py`. (The folder is `new-york-title-ii`, not `new-york`: `tests/fixtures/new-york/` is a copied-fixture
folder whose contents `tests/test_copied_readers.py` pins to corpus 1's bytes, so a file added there fails that shared test.)

## 2. Counts, hosts and the reconciliation

12 seed entries: 11 documents (title_ii_plan 11), 0 stubs, 1 watched page (the plan page); 9 `left_out` items. Documents by type: statute 0, rule 0,
policy 0, procedure 0, title_ii_plan 11, grant_competition 0.

Requests (every address requested once; the fetch log is `fetchlog.jsonl`, 20 lines):

| Host | Requests | Statuses |
|---|---|---|
| `wioaplans.dol.gov` | 17 (home page, plan page, 15 Title II nodes) | 200 each |
| `www.acces.nysed.gov` | 2 | refused, TLS chain incomplete |
| `www.nysed.gov` | 1 | refused, TLS chain incomplete |

**Reconciliation: fetched 20, recorded 20.** 15 are `url`/`bundle_urls` of the 11 entries; the plan page is the watch entry; the portal home page and the three
refused addresses are each named in a `left_out` item with the status. `tests/new-york/test_new_york_seed_and_fixtures.py` checks the 15 and the four recorded addresses.

## 3. The plan held

The portal's home page maps New York plans for 2016, 2018, 2024 and 2026; the newest is **PYs 2026-2027 (Mod), a Combined Plan** (plan node 585341, which the page's
settings JSON gives). Each document records the cycle in `source_version`. The node numbers in `06-state-plan-sweep.md` (617261 for the representative) matched the plan
page's own links; the other 14 were copied from the plan page, not computed.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes (the forms merged from 5 nodes, G4); the plan page is watched.
- (b) Statutes, (c) rules, (d) policy, manuals and other sub-statutory documents, (e) the Title II grant competition: **none held, none listed.** The only official pages
  that name them are the three the brief gave as starting points (the ACCES Adult Education Program Planning and high school equivalency pages) and corpus 1's Part 100
  index, and the Fetcher refused all three with "TLS chain incomplete (server omits its intermediate)". Each class has a `left_out` item that says so and names the lift.

## 5. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt (`plan-description`, `plan-section-description`) by eight-word runs. **Item c** (corrections,
node 615266) shares one run of 23 words with its prompt. **Item d** (IELCE, node 615551) shares six runs, of 8, 16, 8, 14, 27 and 18 words. Node 617546 shares one run of 8 words
and node 617831 (the Section 427 pointer) one of 9. No other New York node shares an eight-word run. Every answer is mirrored whole. (The first version of this section was measured
with a script that skipped each answer's first line and was wrong; this is the corrected measurement.)

## 6. Found beyond the research notes

- Both New York Education Department hosts omit their intermediate certificate, so the toolkit refuses them (ADR-0012). Corpus 1 holds a reviewed chain supplement for
  `www.nysed.gov` (`_meta/tls-chain/www.nysed.gov.pem`), which this corpus does not carry. `www.acces.nysed.gov` has none anywhere.
- The plan's answers print no address of an official New York page: their links go to programme and vendor sites (literacy zones, Teaching to the Core, CollectEdNY,
  the accountability site, NRSweb).

## 7. Owner decisions this state raised

1. Whether to review and add TLS chain supplements for `www.acces.nysed.gov` and `www.nysed.gov` (a trust decision, ADR-0012). Until then New York holds its 11 plan items
   and nothing else; once added, the pages can be read, the indexes reconciled and the statutes, rules and AEPP documents listed. Ticket #21 stays open.
2. Nothing else: no stub was made, because a stub names an instrument and no fetched page names one.

## Dates

`retrieved:` in a document is the date the toolkit records for the snapshot, 2026-12-14 (the machine's local clock). The notes, the seed list and the tests say 2026-12-15 (UTC), the date of the fetch
in UTC (the fetch log's first request is 2026-12-15T06:51Z). One fetch pass; the two dates are the two clocks.

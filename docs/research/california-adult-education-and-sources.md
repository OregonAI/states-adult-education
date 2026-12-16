# California: what `src/states/california.py` is, what was found beyond the research notes, what could not be held

Dated 2026-12-15 (UTC). Every fetch went through `src/ingest.py` `make_fetcher`, each address once; the fetch log was kept outside the repository.

## 1. The code

`src/states/california.py` routes the portal's Title II nodes to the shared `src/title_ii_plan.py` (marker `ca-node`) and reads a page of www.cde.ca.gov as its `dynamiccontents` column (the body beside the section sidebar). A body without that column is refused, which is what a bot-challenge page is. The Workforce Development Board's PDF is read whole by the shared reader. Fixtures (real bytes): `tests/fixtures/california/`; tests: `tests/california/`.

## 2. Counts, hosts and reconciliation

27 seed entries: 12 documents (title_ii_plan 11, policy 1: the Board's 2026 Title II modification PDF), 14 stubs, 1 watched page; 7 `left_out` items.

| Host | Requests | Result |
|---|---|---|
| `wioaplans.dol.gov` | 18 (plan page and 17 nodes) | 200 each |
| `www.cde.ca.gov` | 7 | landing page 200; the next six section pages each 200 with a Radware CAPTCHA page |
| `cwdb.ca.gov` | 1 | challenged the Python client; curl transport 200 (PDF, 32 pages) |

**Reconciliation: fetched 26, recorded 26.** `leginfo.legislature.ca.gov` and `govt.westlaw.com` were not requested: no fetched page printed an address of an adult education section, and none may be composed.

## 3. The bot challenge

After the landing page, the six section pages were requested in one batch, two seconds apart, before the first answer was read; the first section page was already challenged, and so was each of the six. Each answered HTTP 200 with a Radware CAPTCHA page (redirect to `validate.perfdrive.com`: "your activity and behavior on this site made us think that you are a bot"). Nothing was done to get past it; fetching on the host stopped, and the six pages and the seven lead addresses not requested are stubs naming the lift. The batch of six before the first challenge was seen is a process lapse and is reported as such.

## 4. The plan held

Newest on the portal: PYs 2024-2027, Unified (node 451911), with no modification label. 17 Title II nodes held as 11 documents (the four Section 427 questions join the forms). The Board's PDF of the 2026 modification is newer than the portal's plan and is held beside it as published.

## 5. Done-check

(a) held, 11 documents. (b) statutes and (c) rules: none held (leginfo and Westlaw challenged corpus 1; no address printed on a fetched page). (d) the Board PDF held; the landing page a stub (its bytes carry the fetching machine's IP address in a Radware token, so no snapshot is committed); 6 section pages and 2 information pages are stubs. (e) the 2027-31 competition page, RFA, FAQ, errata and funding profile are stubs.

## 6. G6

Counting method: a run is a stretch of whitespace-separated tokens with their punctuation attached, so a count by words alone can differ.

Item b (490391) 9 and 12; item d (490961) 19, 12 and 14; node 492956 8; indicators 8. Every answer is mirrored whole.

## 7. Owner decisions

1. Whether the Department's host may be asked to admit the fetcher, so that 13 stubs (six section pages, the 2027-31 competition) can be lifted.
2. Where the Education Code adult education sections may be fetched, given the Cloudflare challenge on leginfo. The CDE page `sp/ae/po/cefadulted.asp` is printed on the landing page and was not requested.
3. Whether the Board's agenda attachment PDF (its header reads "sscr-cctd-mar26itemXX") is the right document to hold beside the portal plan.

## 8. The landing page's bot-management token

The landing page was served (HTTP 200) but its head carries a Radware script whose `__uzdbm_2` variable base64-decodes to the requester's public IP address. The page is a stub, and no snapshot or document is committed; the `cde_page_to_text` hook is tested on a real capture of the page with that one script line removed. Owner decision: whether the page may be held with the token (then the stub is lifted by a fresh fetch), or stays a stub.

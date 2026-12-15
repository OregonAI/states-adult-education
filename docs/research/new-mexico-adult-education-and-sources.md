# New Mexico: what `src/states/new-mexico.py` is, what was found, what was not held

Dated 2026-12-15 (UTC; the documents' `retrieved` field shows the toolkit's local date, 2026-12-14). Every fetch was made through
`src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). No host refused or
challenged a request and no request failed. This note is the record the header of `src/states/new-mexico.py` points to.

## 1. The code

`src/states/new-mexico.py` holds only the Title II hooks: the shared `src/title_ii_plan.py` reads each portal node (`to_text`,
`check_identity`, `snapshot`, `notes`, `extra_notes`, `source_version`), with the marker `nm-node` on the merged forms snapshot. Corpus 1
has no New Mexico module to adapt (its New Mexico file is one stub). `tests/new-mexico/` holds the tests; the fixtures in
`tests/fixtures/new-mexico/` are real bytes of five portal nodes: the certifications node (a Yes/No table), the authorizing representative
node, the first General Education Provisions Act question, the performance indicators node and item (a). That is the Title II fixture the
spec requires before any Title II document is written. New Mexico's newest plan is a 2024 plan, so its nodes print no modification label
(as Massachusetts'), and its Section 427 part is four question nodes.

## 2. Counts

12 seed entries: 11 documents (title_ii_plan 11), 0 stubs, 1 watched page (the plan page); 4 `left_out` items. No other document type is
held, for the reason in section 5.

Hosts and requests: `wioaplans.dol.gov` 19 (the home page, the plan page, 17 nodes), all HTTP 200. No other host was requested. The
ingest run read every node again from the session's cache (no further request).

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes of the Combined State Plan for PYs 2024-2027, the newest the portal shows for the
  state (G9; the home page maps 2016 to 2024 and no 2026 plan). The forms are merged from 7 nodes (G4): certifications, assurances, the
  representative, and four Section 427 questions. The plan page is watched.
- (b) Statutes, (c) rules, (d) agency policy and manuals, (e) the Title II grant competition: not held. No page fetched prints an address for
  any of them (section 5). Not a finding that none exists.

## 4. G6, the pasted-prompt scan

For each of the 17 nodes the answer was compared with the node's federal prompt (`plan-description`) by eight-word sequences. Twelve nodes
share none. Item b shares runs of 35, 39, 10, 13 and 8 words; item c runs of 8, 8, 8, 16 and 9; item d runs of 66, 19, 8, 34, 8, 12, 37, 47,
14, 38 and 8; the performance indicators table one run of 8. The portal prints the answer apart from its prompt and the mirror holds every
answer whole, as the owner's G6 ruling says; nothing was removed.

## 5. What could not be reached, and why

New Mexico is the one state of this wave with no state-host source. The rule of the wave is that an address is fetched only when a page
already fetched prints it, or the research notes or the portal give it. The plan page and its 17 nodes print no state address: their only
external links are federal (ed.gov, rsa.ed.gov, govinfo.gov, usda.gov, hhs.gov, hud.gov). Corpus 1's New Mexico seed list holds one address,
the Public Education Department's Perkins V plan file, which is Perkins-only and whose host timed out twice on 2026-12-04. So no New Mexico
statute (the Compilation Commission's source), rule (the Administrative Code), Higher Education Department page, manual or competition
document was requested. **Lift: the owner names the official address of each**; the seed list then grows by a new PR.

## 6. Found in the plan itself, for a later reader

- The plan names the Higher Education Department's Adult Education Division as the eligible agency's unit, and says the competition for
  sections 231, 243 and 225 uses a request for applications; it describes a four-year grant cycle that began on 1 July 2021, with a next
  competition planned for spring 2025 (item b, as published; the plan is not corrected here). That RFA, if posted, is class (e) for the owner's
  address.
- The representative node prints the Division director's name and email as published (G5).

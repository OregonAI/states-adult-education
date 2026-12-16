# Louisiana: what `src/states/louisiana.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-16 (UTC; the toolkit stamps `retrieved: 2026-12-15`, the local date of the machine that ran the fetch). Every fetch was made through `src/ingest.py`
`make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). No refusal and no challenge. This note is the record the header of
`src/states/louisiana.py` points to.

## 1. The code

**`src/states/louisiana.py`** is new in this corpus (corpus 1 holds Louisiana's career and technical education sources only). It has the standard Title II hooks (the shared
`src/title_ii_plan.py`, marker `la-node`) and one reader, `legis_page_to_text`: a law page of legis.la.gov (ASP.NET) is its `WPMainDoc` block, one line per paragraph; the menus, the
login links, the previous and next buttons and the footer are not read. The history line is part of the block and is kept. `DOCX_ALT_TEXT` is empty (the one Word file prints no
alt text); tests: `tests/louisiana/`.

## 2. Counts

23 seed entries: 21 documents, 0 stubs, 2 watched pages (and 5 `left_out` items). Documents by type: title_ii_plan 11, statute 1, rule 1, policy 7, procedure 1, grant_competition 0.

Hosts and requests: `wioaplans.dol.gov` 18 (the plan page and 17 nodes; the home page is counted in Alabama's note), `www.lctcs.edu` 9 (all 200), `lctcs.edu` 3 (three leads; each a name-resolution
error at once, recorded and not retried or varied), `doa.la.gov` 1 (a lead; 404), `www.doa.la.gov` 1 (a lead; 200), `legis.la.gov` 1 (a lead; 200). 33 requests, 33 distinct addresses, all recorded in the seed
file (33 fetched, 33 recorded, reconciled by a script against the file).

## 3. Notices read before holding

The Policies page footer prints the system's non-discrimination statement, the platform credit ("SchoolStatus Sites") and links "Website accessibility policy" and "Privacy policy" (not requested). The
Legislature's page footer prints a webmaster contact line and an address. Neither asks not to be copied, asks for bulk download or sets a licence: nothing to stop on.

## 4. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 17 nodes of the Combined State Plan for PYs 2024-2027, node 451986, the newest the portal shows (G9); the forms are merged from 7 nodes (G4).
- (b) Statute: held, R.S. 17:3217.1 (subsection D is the Board's adult education duty).
- (c) Rule: held, LAC 28 Part CXVII, Bulletin 120. Not held: LAC 28 Part CXXIX, Bulletin 123 (no official address).
- (d) Agency policy and procedure: held, the WorkReady U policies 1.101 to 1.106, the HSE operational procedures and policy 1.040. No manual or handbook on an official page.
- (e) Grant competition: not held; only a jotform address (not a state host) was found and the WorkReady U landing pages did not resolve.

## 5. G6, the pasted-prompt scan

Items a, b, c, d and f share one or two runs of 10 to 16 words with the node's federal prompt (the portal prints the answer apart from the prompt, and the mirror holds every answer whole): a 10; b 15 and 10; c 12;
d 16 and 10; f 10; the first GEPA node 8; the performance indicators 8.

## 6. Found beyond the research notes

- The rule held (Bulletin 120) is printed as promulgated by the Board of Elementary and Secondary Education, Adult Education Services, in 2005 and amended through 2010; the adult education program has since
  been run by the Louisiana Community and Technical College System (R.S. 17:3217.1 D, from July 1, 2010). Whether the rule has been amended or replaced since is not stated in the file. It is held as the Administrative Code prints it.
- The Policies page links 1.103 at the edition revised June 11, 2025; the research lead was the 2020 edition. 1.105 was revised April 10, 2024 (effective June 14, 2023) and has its own procedures file (August 2024).
- Policy 1.040 (corrections) is a one-paragraph policy adopted in 2003.

## 7. Dates

The toolkit stamps `retrieved` with the local date of the machine (2026-12-15); the requests were made on 2026-12-16 UTC.

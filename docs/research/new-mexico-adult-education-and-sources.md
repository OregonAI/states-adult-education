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

## 7. Fill pass (2026-12-15 UTC): the Department's Adult Education Division

Sections 1 to 6 describe the first pass, which had no starting address for a state host. The fill pass was given starting addresses
(leads from a web search): the HSE page, two PDFs, two State Records Center rule pages. Each was fetched once through `make_fetcher`;
from there only links printed on fetched official pages were followed. Section 5's "not held" is superseded where this section holds
something; it still stands for statutes and for the Division's assessment, distance education, data and business-procedure policies.

**Code.** `src/states/new-mexico.py` now also reads a Department page (`hed_html_to_text`): the `<h1>` and `#main-content`, through the
shared `html_reader` (the same shape as Idaho's Division page reader), with the identity check on the page's heading. Fixtures: the HSE
and the workforce preparation pages, unchanged bytes of the committed snapshots. PDFs and Word files are the shared readers.

**Held (7 documents).** Procedures: the HSE page, the Workforce Preparation & Career Pathways page, the IET Policy (file name 2024; the
text prints no date; no fetched page links it, so it is the file the starting address named, not shown to be the Division's current
edition). Grant competitions: the 2025-2029 AEFLA RFA (the PDF the competition page prints, "Updated 3/6/2025"), the 2026-2028 adult
literacy RFA (Word), the Santa Fe County adult literacy RFA (Word, the current opportunity) and the adult education professional
development RFP (a procurement; held as the competition for the state leadership work it describes). The two literacy competitions are
state adult literacy programs, not section 231 money; they are held under G8 ("one document per published file of the competition").

**Stubs (6).** Five blank forms (the FY26 IET application, the Underage Permission Form in English and Spanish, two budget approval
forms), not fetched; and 6.30.3 NMAC, whose page the State Records Center refused (HTTP 403). The rule stub's title is the starting
address's label, not read from the page.

**Refused.** www.srca.nm.gov, both rule pages, HTTP 403, one request each, not retried. 5.9.2 NMAC was therefore not read, its scope is
undecided and it has no entry; the Title 5 and Title 6 chapter lists were not obtained. Owner decision: how the State Records Center's
rule pages are to be read.

**Starting address not held.** `New_Mexico_AE_RFA_2025-2029_1.pdf` was fetched; the competition page prints `_2.pdf` as current, which is held.

**Hosts and requests.** hed.nm.gov 15 (HTTP 200), www.srca.nm.gov 2 (403). All recorded in `_meta/sources/new-mexico.yml`.

**Done-check after the pass.** (a) 11 documents. (b) none: no printed address; the plan names "the Inmate Literacy Act" without a number.
(c) a stub for 6.30.3 and 5.9.2 unread, both HTTP 403. (d) three procedures; the other Division policies are not linked from any page
fetched. (e) four documents and two budget form stubs.

**Fill pass review follow-up.** The 6.30.3 NMAC stub no longer names an issuer: no fetched page shows whether the rule is the Public Education
Department's or the Higher Education Department's. The Department's own rulemaking page (https://hed.nm.gov/data-reports/rulemaking) is
printed in the navigation of every hed.nm.gov page fetched; it was not fetched and is a lead for the owner, so "no route to the rules" holds
only for the State Records Center (HTTP 403). The Division's English as a Second Language and Adult and Family Literacy pages are siblings
of the held pages, not fetched, and are a lead for the owner. The five blank-form stubs take their titles from file names; the FY26 IET
application link on the held page is an image link with no text, and the link text of the budget forms is on pages whose bytes are not kept.

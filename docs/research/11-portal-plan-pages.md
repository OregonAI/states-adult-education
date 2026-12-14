# 11 - First fetch: the WIOA State Plan Portal home page and the four pilot plan pages

Fetched 2026-12-14 (UTC, 16:44 to 16:45), the approved first fetch of the 2026-12-14 ruling G7
(`10-owner-decisions.md`): the portal's home page and the plan page of each pilot state, read only to list plan
items for the seed lists. No plan item, statute, rule or agency page was requested. No plan text is ingested.

Evidence tags as in the earlier notes: **F** fetched and read in this pass; **UNVERIFIED** not confirmed.

## Method

- Client: corpus 1's `src/ingest.py` `make_fetcher` (toolkit v1.41.0, corpus 1 at `a4bc969`), unchanged: one GET per
  address, one at a time, 2.0 s minimum interval per host, robots.txt not enforced (ruling G10), `curl_on_challenge`
  on. The User-Agent is the one the fetcher ships: `Mozilla/5.0 (compatible; OregonAI-CivicCorpus/1.41.0;
  +https://github.com/OregonAI/states-career-technical-education)`. It names corpus 1's repository, because the
  fetcher's identity is set in corpus 1's configuration; this corpus's own repository is not in it (F).
- The raw responses were saved outside the repo. Nothing from them is committed except what this note copies.
- The four plan addresses were not built from a pattern: each was copied from the home page's embedded settings
  JSON (`state_plans`), which maps 57 jurisdictions and each plan year to a node (F).

## Requests (exactly five; no retry was needed)

| # | URL requested | Status | Bytes | Final URL |
|---|---|---|---|---|
| 1 | https://wioaplans.dol.gov/ | 200 | 72,524 | same |
| 2 | https://wioaplans.dol.gov/node/585371 (Oregon) | 200 | 291,793 | same |
| 3 | https://wioaplans.dol.gov/node/585436 (Washington) | 200 | 318,722 | same |
| 4 | https://wioaplans.dol.gov/node/452001 (Massachusetts) | 200 | 328,274 | same |
| 5 | https://wioaplans.dol.gov/node/585251 (Indiana) | 200 | 190,221 | same |

No refusal, challenge or redirect.

## What the home page maps for the four states (F)

| State | Plan years in the map and their nodes | Newest |
|---|---|---|
| Oregon | 2016 /node/93232, 2018 /node/92982, 2020 /node/3631, 2022 /node/330586, 2024 /node/452086, 2026 /node/585371 | 2026 |
| Washington | 2016 /node/93238, 2018 /node/93084, 2020 /node/4111, 2022 /node/330651, 2024 /node/452151, 2026 /node/585436 | 2026 |
| Massachusetts | 2016 /node/93215, 2018 /node/92693, 2020 /node/2271, 2022 /node/330501, 2024 /node/452001 | **2024** (no 2026 entry) |
| Indiana | 2016 /node/93231, 2018 /node/92965, 2020 /node/3551, 2022 /node/330466, 2024 /node/451966, 2026 /node/585251 | 2026 |

## Plan pages: cycle, type, and what the page lists

One plan page lists every item of the plan as a link, so a state's Title II item nodes need no further request to be
named. The text of each item is on its own node page: reading it is a further request per item (see the last section).

| State | Page title (as printed) | Plan type badge | Plan cycle shown |
|---|---|---|---|
| Oregon | Oregon PYs 2026-2027 (Mod) | Combined Plan | 2026-2027 modification |
| Washington | Washington PYs 2026-2027 (Mod) | Combined Plan | 2026-2027 modification |
| Massachusetts | Massachusetts PYs 2024-2027 | Combined Plan | 2024-2027 (original four-year plan; no modification in the portal) |
| Indiana | Indiana PYs 2026-2027 (Mod) | Unified Plan | 2026-2027 modification |

## Title II (AEFLA) item nodes, copied from each page

Titles are as the page prints them, shortened only where marked "...". The outline label is the page's own.
"III.b.5.B" is the page's outline path: Distribution of Funds for Core Programs, 5, then "B. For Title II".

### Oregon (plan node 585371)

| Outline label | Node | Title |
|---|---|---|
| III.b.5.B.i | /node/600191 | Describe the methods and factors the eligible agency will use to distribute title II funds. |
| III.b.5.B.ii | /node/600476 | Describe how the eligible agency will ensure direct and equitable access to all eligible providers to apply and compete for funds and how the eligible agency will ensure that it is using the same grant or contract announcement and application procedure for all eligible providers [(WIOA Title II Section 231(c)(1)-(2)]. |
| a | /node/614726 | Aligning of Content Standards (WIOA section 102(b)(2)(D)(ii)(I)) |
| b | /node/615011 | Adult Education and Literacy Activities (Section 203 of WIOA) (under the heading "b. Local Activities") |
| c | /node/615296 | Corrections Education and other Education of Institutionalized Individuals (WIOA section 102(b)(2)(D)(ii)(II)(bb)) |
| d | /node/615581 | Integrated English Literacy and Civics Education Program (WIOA section 102(b)(2)(D)(ii)(II)(cc)) |
| e.1 | /node/615866 | Describe how the State will use the funds to carry out the required State Leadership activities under section 223 of WIOA |
| e.2 | /node/616151 | Describe how the State will use the funds to carry out permissible State Leadership Activities under section 223 of WIOA, if applicable |
| f | /node/616436 | Assessing Quality (WIOA section 102(b)(2)(D)(ii)(V)) |
| (unlabelled) | /node/616721 | Adult Education and Family Literacy Act Program Certifications |
| (unlabelled) | /node/617006 | Adult Education and Family Literacy Act Program Assurances |
| (unlabelled) | /node/617291 | Authorizing or Certifying Representative |
| (unlabelled) | /node/617576 | link with no title; under the heading "General Education Provision Act Section 427 Assurance" |
| (unlabelled) | /node/617861 | "Compliance can be found on the following page(s) of the application:"; same heading |
| (unlabelled) | /node/618146 | Adult Education and Literacy Program Performance Indicators (the page also lists it under "All WIOA Core Programs") |

### Washington (plan node 585436)

Same structure and titles as Oregon, with these nodes: III.b.5.B.i /node/600256; III.b.5.B.ii /node/600541;
a /node/614791; b /node/615076; c /node/615361; d /node/615646; e.1 /node/615931; e.2 /node/616216;
f /node/616501; Certifications /node/616786; Assurances /node/617071; Authorizing or Certifying Representative
/node/617356; Section 427 assurance nodes /node/617641 (no title) and /node/617926 ("Compliance can be found on the
following page(s) of the application:"); Performance Indicators /node/618211. Item titles equal Oregon's, including
the WIOA section citations in a, c, d, e and f.

### Massachusetts (plan node 452001, the 2024-2027 plan)

| Outline label | Node | Title |
|---|---|---|
| III.b.5.B.i | /node/468821 | Describe the methods and factors the eligible agency will use to distribute title II funds. |
| III.b.5.B.ii | /node/469106 | Describe how the eligible agency will ensure direct and equitable access to all eligible providers ... (same title as Oregon's) |
| a | /node/490196 | Aligning of Content Standards |
| b | /node/490481 | Adult Education and Literacy Activities (Section 203 of WIOA) (under "b. Local Activities") |
| c | /node/490766 | Corrections Education and other Education of Institutionalized Individuals |
| d | /node/491051 | Integrated English Literacy and Civics Education Program |
| e.1 | /node/491336 | Describe how the State will use the funds to carry out the required State Leadership activities under section 223 of WIOA |
| e.2 | /node/491621 | Describe how the State will use the funds to carry out permissible State Leadership Activities under section 223 of WIOA, if applicable |
| f | /node/491906 | Assessing Quality |
| (unlabelled) | /node/492191 | Adult Education and Family Literacy Act Program Certifications |
| (unlabelled) | /node/492476 | Adult Education and Family Literacy Act Program Assurances |
| (unlabelled) | /node/492761 | Authorizing or Certifying Representative |
| (unlabelled) | /node/493046, /node/578651, /node/578936, /node/579221 | Four items under the heading "Section 427 of the General Education Provisions Act (GEPA)", numbered 1 to 4 (the equity questions: "Describe how your entity’s existing mission, policies, or commitments ensure equitable access to, and equitable participation in, the proposed project or activity.", "Based on your proposed project or activity, what barriers may impede ...", "Based on the barriers identified, what steps will you take ...", "What is your timeline, including targeted milestones, ...") |
| (unlabelled) | /node/493331 | Adult Education and Literacy Program Performance Indicators |

The 2024 titles carry no WIOA section citations in a, c, d, e or f, unlike the 2026 pages.

### Indiana (plan node 585251)

Same structure and titles as Oregon and Washington, with these nodes: III.b.5.B.i /node/600071; III.b.5.B.ii
/node/600356; a /node/614606; b /node/614891; c /node/615176; d /node/615461; e.1 /node/615746; e.2 /node/616031;
f /node/616316; Certifications /node/616601; Assurances /node/616886; Authorizing or Certifying Representative
/node/617171; Section 427 assurance nodes /node/617456 (no title) and /node/617741 ("Compliance can be found on the
following page(s) of the application:"); Performance Indicators /node/618026.

## Findings

1. **III.b.5.B.i and .ii are separate nodes in all four states (F).** Each page prints them as items "i." and "ii."
   under "B. For Title II", under "5. Distribution of Funds for Core Programs".
2. **The narrative items are the same nine in every state (F):** III.b.5.B.i, III.b.5.B.ii, a, b, c, d, e.1, e.2, f.
   In the 2026 pages a, c, d, e and f carry the WIOA section citation in the title; in Massachusetts's 2024 page they
   do not. Item b has the heading "b. Local Activities" and one node below it.
3. **The form-like part differs by cycle (F).** The three 2026 pages have a "General Education Provision Act
   Section 427 Assurance" heading with two nodes (one untitled, one "Compliance can be found on the following page(s)
   of the application:"). Massachusetts's 2024 page has instead a "Section 427 of the General Education Provisions Act
   (GEPA)" heading with four numbered question nodes. The spec's count of form nodes must therefore not assume the
   2026 shape (note 07's 15 nodes are Oregon 2026's).
4. **A whole plan page answered the question "which nodes?"**; no second request per state was needed to list items.
5. **Massachusetts has no 2026 entry in the home page's map (F).** Whether a modification was filed, is pending or is
   not yet shown is UNVERIFIED (as in note 06).
6. **The fetcher's User-Agent names corpus 1's repository (F).** That is how it ships; recorded so the owner can rule
   whether this corpus sets its own (a configuration change, not made here).

## What one more request per state would give

Not made. A node page such as https://wioaplans.dol.gov/node/600191 carries one item's prompt and the state's answer.
Reading a state's Title II nodes is one request each: the pages of Oregon, Washington and Indiana list 15 node
addresses each (the two funding items, seven narrative items, three form nodes, the two 427 nodes and the performance
indicators); Massachusetts's page lists 17 (four GEPA question nodes instead of two). Those
requests need an approved seed list that names them, and the node addresses above are the entries it would hold.
Whether the two untitled/pointer nodes and the four GEPA question nodes are separate documents is the spec's open
point (G4 of `../requirements.md`).

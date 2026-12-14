# 01 — Prior art: who already collects state adult education and HSE policy

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Not legal advice. The question: who already gathers state
adult education (WIOA Title II) and high school equivalency (HSE) instruments, what each offers, its limits and
stated terms, and what a full-text corpus would add.

## How to read this

- **F**: fetched and read in this pass, 2026-12-13.
- **S**: seen only in a search-result snippet or a secondary summary; the page itself was not opened.
- **UNVERIFIED**: not confirmed. Nothing here is filled from memory.
- **BLOCKED**: the host refused the fetch.

Client: `curl` with the User-Agent `research-fetcher/1.0 (automated public-document availability check; low rate;
curl)`, about 2 seconds apart, one fetch per page. Hosts that corpus 1 found blocked (`www.ed.gov`, `www.dol.gov`,
`ecs.org`, `fldoe.org`; corpus 1 note 02 §3.3 and its issue #11) were **not** fetched again.

## Bottom line

1. **The federal WIOA plan portal is the only place that holds every state's Title II text, and it is
   machine-readable.** All 57 jurisdictions' plans are HTML nodes on `wioaplans.dol.gov`, one node per Title II
   prompt, with the state's answer in its own element (F; see 06 and 07). Nothing else found holds state Title II
   text in full.
2. **No one holds the state layer below the plan in full text.** State adult education statutes, rules, policy
   manuals, assessment policies, grant competitions (RFAs) and HSE rules are scattered over state hosts. No
   50-state full-text collection was found.
3. **The HSE vendors publish state policy summaries, not the rules.** GED Testing Service and HiSET (PSI) each keep
   a page per state with age, residency, fees and retake rules (F). These are vendor summaries under vendor
   copyright. GED's footer reserves rights "including those for text and data mining and training of artificial
   intelligence" (F). They are leads, not sources of record.
4. **The 50-state comparisons found are old or blocked.** ECS's HSE material is reported as 2009-2019 era (S);
   CareerOneStop's "State HSE Options" page refused the fetch (BLOCKED). No current comparison of HSE rules, adult
   high school diploma programs or Title II funding formulas was found.
5. **Federal data sources hold numbers, not policy text, and two refused.** The NRS site and LINCS both returned 403
   (BLOCKED). OCTAE's AEFLA pages on `octae.ed.gov` fetched and hold allocation memos and appropriations (F).

## 1. Federal sources

| Source | What it holds | Format and access | Terms as stated | Verdict | Evidence |
|---|---|---|---|---|---|
| **DOL/ED WIOA State Plan Portal** (`wioaplans.dol.gov`) | Unified and Combined WIOA plans for 57 jurisdictions, plan years 2016-2026. Title II sits under "Program-specific Requirements for Adult Education and Family Literacy Act Programs" with items a-f, certifications, assurances, the authorizing representative, GEPA 427 and performance indicators; the funding-distribution answer for Title II sits in the common elements at III.b.5.B | HTML, one node per prompt; prompt (`plan-description`) and answer (`plan-answer__value`) apart. Plan map in the home page's settings JSON. 2024 plans have a DOCX download; 2026 entries have none (0 of 39). `/plan-search` is gated ("must request access", corpus 1 note 02) | Not read in this pass (corpus 1 also left them UNVERIFIED). State-authored text on a federal host | **Reuse as source of record** for the Title II plan sections | https://wioaplans.dol.gov/ and node pages listed in 06 (F) |
| **OCTAE AEFLA site** (`octae.ed.gov/aefla/...`; `aefla.ed.gov/state-grants` redirects there) | AEFLA purpose, laws and guidance page, state grant allocation memos FY 2019-2025, appropriations by year | HTML; memos as PDFs on `aefla.s3.amazonaws.com` | No copyright statement read. Corpus 1 found only a disclaimer on `octae.ed.gov` (its note 02 §1.3) | **Reuse** for the federal layer and allocations | https://octae.ed.gov/aefla/grants/state-grants, https://octae.ed.gov/aefla/laws-guidance (F) |
| **OCTAE program memoranda** | Sub-regulatory AEFLA and Perkins guidance | The OCTAE page links out to `www.ed.gov/adult-programs/adult-education-laws-and-policy/career-technical-and-adult-education-program-memoranda` | n/a | **Access problem**: `www.ed.gov` was BLOCKED for corpus 1 and not retried. Individual memos posted on the PCRN S3 bucket do fetch (PM 26-3, F) | https://octae.ed.gov/resources/policy-guidance-and-policy-memoranda (F) |
| **PM 26-3**, "Aligning Activities Under WIOA and Perkins V", 2026-03-26 | States ED and DOL "now co-administer Perkins V and WIOA Title II adult education and family literacy programs" under the 2025-05-21 interagency agreement, while "ED retains statutory oversight and control"; encourages a Combined plan with Perkins "in the Program Year 2028-2031 cycle" | PDF on S3 | Federal work | **Reuse** (federal frame) | https://s3.amazonaws.com/PCRN/docs/FINAL_Aligning_WIOA_Perkins_03.26.2026.pdf (F) |
| **PM 25-6** (WIOA plan modifications for PY 2026-2027) | Named in a search snippet of the AEFLA announcements page | Not opened | n/a | Lead only | S |
| **NRS** (`nrsweb.org`) | National Reporting System tables, technical assistance guide, state data | — | — | **BLOCKED**: 403, Azure WAF page | F (refusal) |
| **LINCS** (`lincs.ed.gov`) | Adult education resource collection | — | — | **BLOCKED**: 403 Forbidden | F (refusal) |
| **CareerOneStop "State HSE Options"** (DOL-sponsored) | A state-by-state HSE options table (S) | — | — | **BLOCKED**: 403, Cloudflare "Just a moment..." | F (refusal); content S |
| **34 CFR part 463** (eCFR) | AEFLA program rules (subparts A-G) and the joint WIOA plan, performance and one-stop rules (H-J) | eCFR versioner API (XML; needs a compressed response) | Federal work | **Reuse** (federal frame) | https://www.ecfr.gov/api/versioner/v1/structure/current/title-34.json?part=463 (F) |
| **WIOA Title II statute**, 29 U.S.C. 3271-3333 | AEFLA as enacted | GovInfo HTML (2023 edition) | Federal work | **Reuse** (federal frame) | https://www.govinfo.gov/content/pkg/USCODE-2023-title29/html/USCODE-2023-title29-chap32-subchapII.htm (F) |

Note on the federal layer: OregonAI/federal-reference already holds Pub. L. 113-128 (WIOA) as `pl-113-128`
(seen through the OregonAI corpus gateway search, 2026-12-13). Whether it also holds 34 CFR part 463 is UNVERIFIED.
Corpus 1's rule is that the federal statute lives in federal-reference, not in the state corpus.

## 2. HSE test vendors

| Source | What it holds | Terms as stated | Verdict | Evidence |
|---|---|---|---|---|
| **GED Testing Service** state policy pages (`ged.com/policies/<state>`) | Per state: minimum age, under-age rules, residency, prep requirement, price, retake rules, transcripts. Oregon: "You must be 18 years old to test in Oregon"; 16-17 with conditions; no residency requirement; "$44 per subject" | Footer: "© 2011–2026 GED Testing Service LLC. All rights reserved, including those for text and data mining and training of artificial intelligence and similar technologies." | **Reference only**: a lead to each state's rule, never mirrored | https://www.ged.com/policies/oregon.html (F) |
| **HiSET** (PSI Services) state requirements | A list of HiSET jurisdictions with a requirements page each. The list read includes California, Colorado, Illinois, Indiana, Iowa, Louisiana, Maine, Massachusetts, Michigan, Minnesota, Mississippi, Missouri, Montana, Nevada and others, plus territories including the Marshall Islands (list cut off in the extract) | "© 2026 PSI Services LLC, All Rights Reserved." | **Reference only** | https://hiset.org/get-started/state-requirements/ (F) |

Example of why vendor pages are not the record: Oregon's rule sets a state fee of "$38 per test" including an
"$8.00 state administration fee" (OAR 589-007-0500, F). GED's page says "$44 per subject" (F). The two figures
measure different things (the vendor price includes its own fee), so only the rule can say what the state charges.

## 3. Associations and comparisons

| Source | What it holds | Verdict | Evidence |
|---|---|---|---|
| **NASDAE** (National Association of State Directors of Adult Education) | A directory of state and territory adult education directors, with agency and website for each. Used in 06 for four agencies. Personal contact details are not used here | **Reference** (who runs Title II; links to state sites) | https://nasdae.org/state-ae-directory/ (F); "© Copyright - NASDAE" |
| **COABE** | Association site; fetched (2 MB home page); no state policy collection identified on it | Irrelevant for text | https://www.coabe.org/ (F) |
| **ECS** | "State Information Request: High School Equivalency Options" and a GED/HiSET/TASC comparison (S) | Not fetched: `ecs.org` returned 403 to corpus 1 (its issue #11); not retried. **Reference (stale)** | S |
| **CLASP**, "The Changing Landscape of High School Equivalency in the U.S." (2022) | A policy report (S) | Not opened. Reference | S |
| **NCES Digest table 219.60** | HSE test-taker statistics (S) | Statistics, not policy. Irrelevant | S |

## 4. OregonAI corpora that already hold parts of this domain

Checked through the OregonAI corpus gateway (search and get_document), 2026-12-13. These are mirrors, not
official text; the official URL is in each document.

| Corpus | What it already holds for corpus 2 | Evidence |
|---|---|---|
| executive-regulatory-frameworks (ERF) | ORS 350.175 (HSE certificates), ORS 344.760 (adult literacy findings), OAR 589-007-0500 (State GED fees), OAR 589-007-0600 (Adult High School Diploma), and CCWD's records retention schedule with an "Adult Education (Worker Investment Act Title II)" program | search results and `get_document` for ors-350.175 and ors-344.760 |
| federal-reference | Pub. L. 113-128 (WIOA), including Title II | search result `pl-113-128` |
| oregon-legislature | HB 2708 (2025R1), a bill to move WIOA duties from HECC to BOLI; in committee, no chapter | `get_document` chunk 0 |
| oregon-kpm | HECC performance reports that mention the Adult High School Diploma | search result `appr-hecc-2016-10-08` |
| states-career-technical-education (corpus 1) | ORS chapter 344 whole, which carries ORS 344.760-344.770 (the "Adult Literacy Act") as out-of-scope sections flagged "corpus 2" | its `_meta/sources/oregon.yml` (shallow clone, 2026-12-13) |

## 5. What a full-text corpus would add

1. **One place for every state's Title II plan text, cut by prompt.** The portal holds it, but only as one node per
   prompt per state, with no cross-state search (its search is gated).
2. **The layer below the plan.** Oregon's ABS Policy Manual alone is 112 pages and about 25,900 words (F, 04). No
   collection holds these manuals, assessment policies or RFAs.
3. **HSE rules as the rules say, not as vendors summarise.** Age floors, under-age waivers, residency and fees differ
   by state and change often (Indiana's under-18 rules changed on 2026-07-01, DWD Policy 2019-01 Change 8, F).
4. **Cross-state comparison of funding competitions and formulas.** Oregon's performance-based funding model is
   printed in its plan (F, 04); other states' formulas sit in their plans and RFAs.

## Gaps

- Terms of use for `wioaplans.dol.gov`, `octae.ed.gov` and the S3 buckets: not read.
- PM 25-6 and the DOL TEGL on 2026 modifications: not opened (`ed.gov` and `dol.gov` not retried).
- The ECS, CLASP and CareerOneStop material: snippets only.
- Whether any commercial legal database offers a state HSE or adult education compilation: not searched.

## Sources

All 2026-12-13.

- https://wioaplans.dol.gov/ (F)
- https://octae.ed.gov/aefla/grants/state-grants (F; reached from https://aefla.ed.gov/state-grants)
- https://octae.ed.gov/aefla/laws-guidance (F)
- https://octae.ed.gov/announcements (F; reached from https://aefla.ed.gov/announcements)
- https://octae.ed.gov/resources/policy-guidance-and-policy-memoranda (F)
- https://s3.amazonaws.com/PCRN/docs/FINAL_Aligning_WIOA_Perkins_03.26.2026.pdf (F)
- https://www.govinfo.gov/content/pkg/USCODE-2023-title29/html/USCODE-2023-title29-chap32-subchapII.htm (F)
- https://www.ecfr.gov/api/versioner/v1/structure/current/title-34.json?part=463 (F)
- https://www.ged.com/policies/oregon.html (F)
- https://hiset.org/ and https://hiset.org/get-started/state-requirements/ (F)
- https://nasdae.org/ and https://nasdae.org/state-ae-directory/ (F)
- https://www.coabe.org/ (F)
- https://nrsweb.org/ (BLOCKED, 403), https://lincs.ed.gov/ (BLOCKED, 403),
  https://www.careeronestop.org/FindTraining/Types/state-hse-options.aspx (BLOCKED, 403)
- ECS, CLASP, NCES: search snippets only (S)
- Corpus 1 notes 01 and 02 and issue #11: https://github.com/OregonAI/states-career-technical-education

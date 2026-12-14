# 08 — Boundaries: what goes in corpus 2, what goes elsewhere

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Every rule below is a **proposal for the owner**, written to
be added to the cross-corpus boundary register (OregonAI/.github#11). Corpus numbering is the plan's
(OregonAI/.github#4): 1 CTE and Perkins; 2 adult education and HSE (this corpus); 3 public postsecondary governance
and finance; 4 transfer and acceleration (including dual credit); 5 state student aid; 6 private postsecondary
authorization.

## How to read this

- **F**: fetched and read in this pass, 2026-12-13. **E**: read in an OregonAI mirror. **UNVERIFIED**: not confirmed.
- Rules already adopted in the register (from corpus 1, owner decision 2026-11-19) are marked **[adopted]** and quoted
  as the register states them (OregonAI/.github#11 comment, read 2026-12-13).

## Bottom line

1. **The register already settles the two biggest overlaps:** WIOA combined plans are split "Perkins sections → 1;
   Title II sections → 2", and integrated education and training goes "By the program authority the instrument
   cites", with "AEFLA IET → 2" [adopted].
2. **Three new overlaps need rows:** a statute chapter held whole in one corpus whose sections belong to another
   (ORS 344 in corpus 1 holds the Adult Literacy Act, F); community college funding that pays for adult basic skills
   or education in custody (ORS 341.317, F); and HSE rules shared between the adult education and K-12 agencies
   (Oregon's GED Option Program, F).
3. **WIOA Title I is out of the plan** [adopted in OregonAI/.github#4], and so are the shared WIOA plan sections that
   only mention Title II.

## 1. WIOA state plans

| # | Proposal | Test | Example in corpus 2 | Example elsewhere |
|---|---|---|---|---|
| 1.1 [adopted] | Combined plans split by section | "Perkins sections → 1; Title II sections → 2" | Oregon's AEFLA block, nodes 614726-618146 (F) | Perkins blocks a-d → 1 |
| 1.2 | Title II items in the common elements go to 2 | The item's prompt is about title II funds only | III.b.5.B.i and .ii (Oregon nodes 600191, 600476, F) | III.b.5.A (Title I funding) → none |
| 1.3 | Shared sections that mention Title II go nowhere | The item serves all core programs (strategy, State Board, one-stop, data systems) | — | Oregon node 612161 (State Board coordination of title I with title II, F) → none |
| 1.4 | Unified plans (no Perkins) follow the same cut | Same as 1.1-1.3 | 18 Unified plans (06) | — |

## 2. Integrated education and training, career pathways, IELCE

| # | Proposal | Test | Example in corpus 2 | Example elsewhere |
|---|---|---|---|---|
| 2.1 [adopted] | IET by program authority | "By the program authority the instrument cites" | Oregon IET Toolkit, published by the ABS team for Title II providers (F) | Perkins-funded IET → 1 |
| 2.2 | IELCE is always corpus 2 | Sec. 243 is AEFLA only | Plan item d (F) | — |
| 2.3 | Braided instruments go to the issuing program's corpus, and the other refers | Who issues it and under which authority it is made | — | Oregon's state "Career Pathways grants", which ask recipients "to partner with Title II Adult Basic Skills and Perkins-funded CTE program providers" (plan item b, F). Issuer and authority not checked: UNVERIFIED which corpus |
| 2.4 | Adult CTE that is not AEFLA stays in 1 | Perkins or state CTE authority | — | Corpus 1 note 03 §5.5 option B (read 2026-12-13) |

## 3. Statutes held whole in another corpus

| # | Proposal | Test | Example |
|---|---|---|---|
| 3.1 | When a corpus holds a whole chapter because the source serves it as one page, the sections it records as out of scope may be held by the owning corpus as slices | The slice is cut from the same official page and records the other corpus's document id | ORS 344.760-344.770 (Adult Literacy Act) sit inside corpus 1's `or-ors-344`, recorded there as "adult literacy; corpus 2" (corpus 1 `_meta/sources/oregon.yml`). Corpus 2 holds them as a slice |

This bends "one document lives in exactly one corpus" (OregonAI/.github#4). The owner must decide whether the whole
chapter counts as one document (so corpus 2 only refers) or the sections count as instruments (so corpus 2 may hold
a slice). Recommended: the slice, because `compare` and `coverage` see one corpus only (corpus 1 spec, Corpus rules
3).

## 4. Corpus 3: governance and finance

| # | Proposal | Test | Example in corpus 2 | Example in corpus 3 |
|---|---|---|---|---|
| 4.1 | General college funding formulas stay in 3, even where they count adult basic skills enrolment | The instrument funds the college system as a whole | — | Community College Support Fund distribution rules (not read; UNVERIFIED whether ABS counts) |
| 4.2 | Statutes on education of adults in custody go to 2 | The subject is education services to people in custody, the sec. 225 topic | ORS 341.317, 341.441 (F) | Alternative: 341.317 is a CCSF reimbursement rule → 3. Owner decision |
| 4.3 | State adult education appropriations and match go to 2 | The money is for adult education and literacy | Oregon match source: UNVERIFIED | Biennial college budget acts → 3 |
| 4.4 | The Title II eligible agency's governance (who runs adult ed) goes to 2; the agency's general powers go to 3 | Adult-education-specific provision | ORS 350.175 (CCWD Director issues HSE certificates, F) | HECC's general powers (ORS 350.075, not read) → 3 |

## 5. Corpus 4: transfer and acceleration

| # | Proposal | Test | Example |
|---|---|---|---|
| 5.1 | Concurrent enrollment and college credit inside AEFLA programs go to 2 | The instrument implements sec. 225 or 231 activities | Sec. 225 lists "concurrent enrollment" (F) |
| 5.2 | General dual credit and placement rules go to 4, even where they name HSE holders | The rule governs admission or placement for all students | ORS 350.432 (developmental education and placement, names GED certificate holders, E) → 4 |
| 5.3 | K-12 credit rules cited by HSE pages stay out of 2 | General K-12 law | OAR 581-022-2025 (Credit Options), cited on ODE's GED page (F) → none |

## 6. Corpus 5 and corpus 6

| # | Proposal | Test | Example |
|---|---|---|---|
| 6.1 | HSE test fees, fee waivers and state-paid testing go to 2 | The rule sets or waives the HSE fee | OAR 589-007-0500 (F); ORS 350.175(3) hardship waiver (F); Massachusetts covering residents' GED and HiSET costs (S, press release title) |
| 6.2 | Aid paid to students for postsecondary study goes to 5, even if only HSE holders qualify | Paid to students for postsecondary costs | none found |
| 6.3 | Private HSE preparation schools and career schools go to 6 | Licensing of private providers | none found |

## 7. K-12 and HSE

| # | Proposal | Test | Example |
|---|---|---|---|
| 7.1 | HSE testing rules for 16-17 year olds go to 2, whichever agency issues them | Subject is HSE eligibility | ORS 350.176 (F); ODE GED Option Program instruments (rule not found, UNVERIFIED) |
| 7.2 | Adult high school diploma programs go to 2 | A diploma program for adults or out-of-school youth | OAR 589-007-0600 and the AHSD manual (F) |
| 7.3 | Compulsory attendance and K-12 diploma law stay out | General K-12 law | ORS 339.030 (cited as authority for the AHSD rule, F) → none |

## 8. Out of every corpus

| # | Proposal | Example |
|---|---|---|
| 8.1 [adopted in #4] | WIOA Title I, eligible training provider lists, one-stop operation | Title I-B blocks of every plan |
| 8.2 | Wagner-Peyser, vocational rehabilitation, TANF, SNAP E&T and other partner programs | Oregon's partner programs (F, 07) |
| 8.3 | Workforce readiness credentials that are not adult education | OAR 589-007-0700 (National Career Readiness Certificate, F). Owner decision: none, or 1 |
| 8.4 | The federal statute and rules | WIOA in federal-reference (E); 34 CFR 463 there if held (UNVERIFIED) |
| 8.5 | HSE and assessment test content, vendor policy pages | GED, HiSET, CASAS (02 §5) |

## Rows to add to OregonAI/.github#11

1. Title II items in the common plan elements (1.2) and shared plan sections (1.3).
2. IELCE (2.2) and braided career pathways instruments (2.3).
3. Whole-chapter documents spanning corpora (3.1).
4. Education of adults in custody (4.2).
5. HSE fees and state-paid testing (6.1).
6. HSE rules for 16-17 year olds (7.1) and adult diploma programs (7.2).
7. Oregon ORS/OAR already in ERF: hold again with ERF ids, or refer (04 §6).

## Sources

All 2026-12-13.

- Register and plan: `gh issue view 11 -R OregonAI/.github --comments`, `gh issue view 4 -R OregonAI/.github`
- Corpus 1 spec, note 03 and `_meta/sources/oregon.yml`: https://github.com/OregonAI/states-career-technical-education
- Oregon plan nodes 600191, 600476, 612161, 615011, 615581: https://wioaplans.dol.gov/node/<id> (F)
- 29 U.S.C. 3305 (sec. 225): GovInfo, as in 03 (F)
- ORS and OAR: as in 04 (F; ORS 350.432 E)
- ODE GED page: https://www.oregon.gov/ode/learning-options/GED/Pages/Relevant-Statutes-and-Rules.aspx (F)

# 04 — Oregon inventory: Title II, adult basic skills, GED and the adult high school diploma

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Not legal advice. What Oregon actually has, found by
reading, with citations and URLs.

## How to read this

- **F**: fetched and read in this pass, 2026-12-13.
- **S**: seen only in a search-result snippet.
- **E**: read in an OregonAI mirror (ERF, the legislature mirror) through the corpus gateway; official URL given.
- **UNVERIFIED**: not confirmed.

Statute pages were fetched whole with `curl` (honest User-Agent, as in 02). Rules were read on the official OARD
host through WebFetch, because OARD serves curl a firewall page (corpus 1 note 02 §3.3).

## Bottom line

1. **The eligible agency is HECC, Office of Community Colleges and Workforce Development (CCWD).** The 2026 plan's
   AEFLA representative node gives the "Applicant's Organization" as "Oregon Higher Education Coordinating Commission
   / Office of Community Colleges and Workforce Development" (F), and the plan's AEFLA narrative says "The eligible
   agency administering the WIOA Title II program in Oregon is the Higher Education Coordinating Commission (HECC):
   Office of Community Colleges and Workforce Development" (F).
2. **Oregon's law for this domain is short.** Two statute groups (ORS 344.760-344.770, the "Adult Literacy Act"; ORS
   350.175-350.176, HSE certificates), two corrections statutes (ORS 341.317, 341.441) and three rules in OAR 589
   division 7 (GED program, GED fees, Adult High School Diploma) (F). No Oregon rule governs the Title II grant
   program itself; that sits in the plan and the ABS Policy Manual.
3. **The operative text is in CCWD's manuals.** The 2026-2027 ABS Policy Manual is 112 pages, about 25,900 words
   (F, measured with `pdftotext`). The AHSD Program Manual has appendices A to K (F).
4. **HSE runs in two agencies.** CCWD runs the Oregon High School Equivalency Program for adults (18 and over). ODE
   runs the "GED Option Program" for 16-17 year olds (F, both agencies' pages).
5. **ERF already mirrors every ORS and OAR found here** (resolved through the gateway, E). Under corpus 1's rule
   these would be fetched again here with the ERF id recorded (corpus 1 spec, Corpus rules 3). **They are likely
   already mirrored there, to be cross-referenced not duplicated**, and the choice is flagged for the boundary
   register (OregonAI/.github#11) and for the owner (00).

## 1. Statutes (ORS, 2025 edition)

| Citation | Title as printed | What it does | Official URL | ERF |
|---|---|---|---|---|
| ORS 344.760 | Legislative findings on adult literacy | "Community colleges are the major providers of adult literacy to Oregon communities through adult basic education, training for approved high school equivalency tests ..." | https://www.oregonlegislature.gov/bills_laws/ors/ors344.html (F) | `ors-344.760` (E) |
| ORS 344.765 | Establishment of literacy coalitions by community colleges | Colleges "may establish local literacy coalitions" | same (F) | `ors-344.765` (E) |
| ORS 344.770 | Short title | "ORS 344.760 to 344.770 may be cited as the 'Adult Literacy Act.'" | same (F) | Likely; not resolved (UNVERIFIED) |
| ORS 350.175 | Certificates for passing approved high school equivalency tests; rules; fees | The CCWD Director "may issue certificates"; HECC "by rule may prescribe tests" and "establish age, residence and other relevant qualifications"; nonrefundable fee, waivable "in case of hardship"; the Director "shall consult with the Superintendent of Public Instruction" | https://www.oregonlegislature.gov/bills_laws/ors/ors350.html (F) | `ors-350.175` (E) |
| ORS 350.176 | Unemancipated students may take high school equivalency test | A 16- or 17-year-old "with consent of a parent or legal guardian, may take a high school equivalency test" [2023 c.527 §3] | same (F) | `ors-350.176` (E) |
| ORS 341.317 | Educational services to adults in custody at correctional institutions; reimbursement | Community College Support Fund reimbursement for services in state and local correctional facilities; HECC reviews "at least once biennially" | https://www.oregonlegislature.gov/bills_laws/ors/ors341.html (F) | `ors-341.317` (E) |
| ORS 341.441 | Academic programs for adults in custody; limitations on programs | Heading read only | same (F, heading) | UNVERIFIED |
| ORS 350.018 | Educational attainment goals for adult Oregonians not currently enrolled in academic programs; rules | HECC sets attainment goals for adults not enrolled anywhere | ors350.html (F) | UNVERIFIED |
| ORS 339.030 | Exemptions from compulsory school attendance; rules | Cited as the authority for the AHSD rule (below) | https://www.oregonlegislature.gov/bills_laws/ors/ors339.html (F, heading) | UNVERIFIED |

Boundary note: ORS 344.760-344.770 already ride inside corpus 1's whole-chapter document `or-ors-344`, recorded there
as out-of-scope sections for corpus 2 (corpus 1 `_meta/sources/oregon.yml`, read 2026-12-13).

## 2. Rules (OAR chapter 589, division 7 "PROGRAMS")

Division 7 lists 15 rules (OARD, F). Those in this domain:

| Rule | Title | Key text | Authority | History (latest) | ERF |
|---|---|---|---|---|---|
| 589-007-0400 | Oregon GED® Program and Certificates of High School Equivalency | Names only the GED; "Oregon residency is not required"; 18 and over, or 16-17 with parent or guardian permission; "The Office may exempt an applicant experiencing homelessness from the parental or legal guardian permission requirement"; married or emancipated 16-17 year olds may test | ORS 350.175 & 2023 Oregon Laws, Chapter 527 | CCWD 2-2024, effective 04/11/2024 | `oar-589-007-0400` (E) |
| 589-007-0500 | State GED Fees | "a fee of $38 per test ... includes the $8.00 state administration fee"; fees "collected by GEDTS"; certificate "upon successful completion of the four subtests"; a $10 discounted retake fee | ORS 350.175 | CCWD 10-2025, minor correction 08/27/2025 | `oar-589-007-0500` (E, search) |
| 589-007-0600 | Adult High School Diploma Program | "The purpose of the Adult High School Diploma program is to provide an opportunity for persons ..." | Authority ORS 339.030; implements ORS 339.505 | not read | `oar-589-007-0600` (E, search) |
| 589-007-0700 | National Career Readiness Certificate (NCRC) Program | Workplace readiness; borderline for this corpus | ORS 660.343 | not read | not checked |

Official URLs: https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0400,
https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0500, and the division list
https://secure.sos.state.or.us/oard/displayDivisionRules.action?selectedDivision=2686 (all WebFetch, F).

Other rules cited by Oregon pages:

- ODE's GED "Relevant Statutes and Rules" page lists "OAR 589-077-0400 : Requirements for testers under 18" and
  OAR 581-022-2025 (Credit Options) (F, https://www.oregon.gov/ode/learning-options/GED/Pages/Relevant-Statutes-and-Rules.aspx).
  "589-077-0400" did not resolve in ERF (E). It is probably a typo for 589-007-0400, which holds the under-18 rule;
  UNVERIFIED.
- The ABS Policy Manual cites OAR 581-021-0076 (in a parent-or-guardian passage) (F, manual text).
- The rule governing ODE's GED Option Program itself was not found in this pass (UNVERIFIED).

## 3. The Oregon parts of the WIOA plan

"Oregon PYs 2026-2027 (Mod)", a Combined Plan, node 585371 on the DOL portal (F). Title II content, with the
state's answer length in words (this note's count of the extracted answer):

| Section | Node | Words | Notes |
|---|---|---|---|
| III.b.5.B.i (Title II funding methods and factors) | 600191 | ~970 | Competition, NOFO every three years, the Performance-Based Funding Model (Basic Grant, Regional Funding 50/20/30, Performance Grant 50/50, base allocation $32,000) |
| III.b.5.B.ii (direct and equitable access) | 600476 | ~80 | Same announcement and rubric for all |
| a. Aligning of Content Standards | 614726 | ~160 | OACCRS and OAELPS |
| b. Local Activities (sec. 203) | 615011 | ~3,000 | Five-year grants from July 2022; the 82.5/12.5/5 split; the 13 considerations; I-BEST, IET, VESL; career pathways funds |
| c. Corrections Education (sec. 225) | 615296 | ~215 | "will not exceed the 20% allowable" |
| d. IELCE (sec. 243) | 615581 | ~640 | |
| e.1 Required state leadership | 615866 | ~450 | |
| e.2 Permissible state leadership | 616151 | ~185 | |
| f. Assessing Quality | 616436 | ~470 | Quarterly performance review, desk monitoring, financial reports |
| Certifications | 616721 | ~170 | Table of "Yes" answers |
| Assurances | 617006 | ~230 | Table |
| Authorizing or Certifying Representative | 617291 | — | Agency; a named person (not recorded here) |
| GEPA 427 assurance | 617576 | ~35 | |
| "Compliance can be found on ..." | 617861 | ~25 | A cross-reference |
| Performance indicators | 618146 | ~160 | PY 2026 and 2027 expected and negotiated levels |

The plan also names the Oregon Council for Adult Basic Skills Development (OCABSD) as the body consulted on the
funding model (F, node 600191). Whether ODE or other agencies post their own copy of the plan is UNVERIFIED.

## 4. Policy manuals and guidance (CCWD)

All on oregon.gov, listed from the pages fetched (F):

| Document | Where | Format | Notes |
|---|---|---|---|
| 2026-2027 ABS Policy Manual | `.../Documents/adult-basic-skills/2026-2027%20ABS%20Policy%20Manual%20updated%20formatting%20only%207.30.pdf` | PDF, 112 pp. | Sections: Administration; Performance; Professional Development; OACCRS/OAELPS; Assessment; Data Collection and Management; Monitoring for Risk Assessment and Program Improvement; Financial Information; Appendix; State Assessment Certification Procedures; Definitions; Resources (TOC, F) |
| 2026-2027 ABS Policy Manual Changes | `.../abs-resources/Policy%20Manual%20Revisions%2026-27.docx` | DOCX | Change list |
| Oregon Assessment Policy 2026-2027 and its change list | `.../abs-resources/Oregon%20Assessment%20Policy%202026-2027.pdf` | PDF | CASAS required (S) |
| 2025-26 Oregon Data Manual for WIOA Title II Providers | `.../abs-resources/2025-26%20Oregon%20Data%20Manual%20for%20WIOA%20Title%20II%20Providers.pdf` | PDF | |
| Data Quality Standards Checklist 2025-2026 | `.../abs-resources/` | PDF | |
| Oregon IET Toolkit (7 sections and combined) | `.../abs-resources/0x.%20...Accessible.pdf` | PDF | |
| IET FAQs; "IETs in Oregon 2026" brief; IETs offered by college (XLSX) | `.../abs-resources/` | PDF, XLSX | XLSX is a list, likely out by type |
| OACCRS Mathematics and Language Arts handbooks; OAELPS handbook | `.../abs-resources/` | PDF | Standards documents |
| ABS Master Calendar 2026-2027; budget timeline (XLSX); financial report forms | `.../abs-resources/` | PDF, XLSX | Calendars and forms: likely stubs or out by type |
| NRS Federal Reporting Tables (May 2026) | `.../adult-basic-skills/NRS-Federal-Reporting-Tables-May-2026-508.pdf` | PDF | A state repost of a federal file |
| Oregon Providers of ABE 2026-2027 (updated November 2026) | `.../abs-resources/OR%20Providers%20of%20Adult%20Basic%20Education%20...pdf` | PDF | A provider list |
| AHSD Program Manual 2026-27 and Appendices A-K | `.../Documents/ahsd-resources/` | PDF | AHSD "offered by Clackamas Community College and Umpqua Community College" (F, page). Appendix K: "SB3 Requirement for Program Year 2026-2027" |

Grant guidance: the plan says CCWD "releases a Notice of Funding Opportunity (NOFO)" every three years and that "The
most recent NOFO, released in 2022" funds July 1, 2022 to June 30, 2027 (F, node 600191). The NOFO itself was not
located in this pass (UNVERIFIED whether it is still posted).

Index pages (watch candidates):

- https://www.oregon.gov/highered/about/community-colleges-workforce-development/pages/adult-basic-skills.aspx (F)
- https://www.oregon.gov/highered/about/community-colleges-workforce-development/pages/abs-resources.aspx (F)
- https://www.oregon.gov/highered/about/community-colleges-workforce-development/pages/hs-equivalency.aspx (F)
- https://www.oregon.gov/highered/about/community-colleges-workforce-development/pages/ahsd-resources.aspx (F)
- https://www.oregon.gov/ode/learning-options/GED/Pages/default.aspx and its "Relevant Statutes and Rules" page (F)

## 5. HSE: what Oregon's sources say, side by side

| Point | Rule or statute | Agency or vendor page |
|---|---|---|
| Approved test | GED only (OAR 589-007-0400, F) | HECC page: GED (F) |
| Minimum age | 18; 16-17 with parent/guardian consent (ORS 350.176; OAR 589-007-0400, F) | GED: "You must be 18 years old to test in Oregon"; 16/17 if in a GED Option Program, with parent/guardian permission, emancipated or married (F) |
| Residency | "Oregon residency is not required" (rule, F) | GED: no residency requirement (F) |
| Fee | "$38 per test" including "$8.00 state administration fee" (OAR 589-007-0500, F) | GED: "$44 per subject" (F). Differs from the rule; the vendor's price includes its own fee |
| Subtests | "four subtests" (OAR 589-007-0500, F) | — |
| Under-age approval | — | GED page: ODE's Alternative Education Options Specialist approves the consent form (F) |

## 6. What the existing OregonAI corpora already hold

| Instrument | Held in | Proposal |
|---|---|---|
| ORS 344.760, 344.765, 350.175, 350.176, 341.317; OAR 589-007-0400, -0500, -0600 | ERF (E) | **Likely already mirrored there, to be cross-referenced not duplicated.** Flag for the boundary register. Corpus 1 chose to hold its own copies with an ERF id because `compare` and `coverage` see one corpus only (corpus 1 spec, Corpus rules 3); the owner decides whether corpus 2 follows that |
| ORS 344.760-344.770 inside ORS ch. 344 | Corpus 1 (`or-ors-344`, whole chapter) | Corpus 1 holds the chapter whole and names these sections out of scope; corpus 2 would hold them as a slice. Flag for the register: a whole-chapter document in one corpus and a slice in another |
| WIOA (Pub. L. 113-128) | federal-reference (E) | Refer, do not copy |
| HB 2708 (2025R1) | oregon-legislature (E) | Not enacted; no action |

## 7. Questions for the owner

1. Hold Oregon's ORS and OAR again here with ERF ids (corpus 1's rule), or refer to ERF only?
2. Are the ABS Policy Manual, Assessment Policy and AHSD Manual all in (as `procedure`)? Are the IET toolkit and the
   standards handbooks in, or are they instructional material?
3. ODE's GED Option Program: in this corpus (HSE for 16-17 year olds), or corpus 1/none as K-12?
4. The NRS tables Oregon reposts: hold the state's copy, or stub the federal file (nrsweb.org refuses)?

## Sources

All 2026-12-13.

- ORS: https://www.oregonlegislature.gov/bills_laws/ors/ors344.html, .../ors350.html, .../ors341.html, .../ors339.html (F)
- OAR: https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0400,
  https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0500,
  https://secure.sos.state.or.us/oard/displayDivisionRules.action?selectedDivision=2686 (WebFetch, F)
- Plan nodes: https://wioaplans.dol.gov/node/585371 and the nodes in §3 (F)
- CCWD and ODE pages and the ABS manual: as listed in §4 (F)
- GED Oregon page: https://www.ged.com/policies/oregon.html (F)
- ERF and legislature mirror: OregonAI corpus gateway `resolve_citation`, `search`, `get_document` (E)
- Corpus 1 `_meta/sources/oregon.yml` and spec: https://github.com/OregonAI/states-career-technical-education (shallow clone, 2026-12-13)

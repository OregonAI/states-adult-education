# 06 — State plan sweep: who runs Title II, plan type and plan period, 57 jurisdictions

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Corpus 1's note of the same number covered Perkins plans;
this one covers the Title II (AEFLA) part of WIOA plans. Every WIOA state plan carries Title II, so one federal host
answers the question for every jurisdiction.

## How to read this

Evidence tags, as in corpus 1's notes:

- **F**: fetched and read in this pass, 2026-12-13.
- **S**: seen only in a secondary listing or search snippet, not in the plan itself.
- **UNVERIFIED**: not confirmed.
- **BLOCKED**: the host refused the fetch.

Method:

- One fetch of the DOL WIOA State Plan Portal home page, https://wioaplans.dol.gov/ (F). Its embedded settings JSON
  (`sp_display.download_plan_form.state_plans`) maps each of 57 jurisdictions and each plan year to a plan node. This
  is the route corpus 1 found (its note 07 §6.3); it avoids the gated `/plan-search`.
- For each jurisdiction, one fetch of the AEFLA "Authorizing or Certifying Representative" node of its newest plan
  (57 fetches, plus 8 re-reads where the first parse found no organisation). The node id is the plan node plus a
  fixed offset: +31,920 for the 2026 plans and +40,760 for the 2024 plans. The offsets were read from Oregon's two
  plan pages (2026 node 585371 links 617291; 2024 node 452086 links 492846). Every fetched page was checked to print
  "Authorizing or Certifying Representative" and "Adult Education". All 57 did. HTTP 200 every time; no refusal.
- Client: `curl` with the User-Agent `research-fetcher/1.0 (automated public-document availability check; low rate;
  curl)`, 2 seconds between requests. Pages were parsed for the "Applicant's Organization" cell, the plan title and
  the plan-type badge, then deleted. Personal names on the pages were not recorded.
- The "Applicant's Organization" is the state's own entry in the AEFLA section of its plan. It is the best public
  evidence of the Title II eligible agency short of the grant award. It is what the state typed, so spelling is
  kept (Oklahoma's "Technolgy").
- Where the node held no organisation (4 jurisdictions), the agency was taken from the NASDAE "Directory of Adult
  Education State and Territory Directors", https://nasdae.org/state-ae-directory/ (S: a membership directory, not
  a plan). Only the agency name was used.
- The "type" column is this note's grouping of the agency, a judgement, not a sourced fact.

## Bottom line

1. **57 rows, 53 verified from the plan itself (F), 4 from a directory (S).** The four are North Dakota, the Northern
   Mariana Islands, Ohio and Wisconsin. Their AEFLA nodes hold, in turn: only the lobbying certification text; a note
   that the generator failed and assurances would be emailed; a submission timestamp; and "Narrative not saved yet."
2. **Title II sits in a K-12 or state education agency in about 29 jurisdictions, a college system or postsecondary
   body in 14, a workforce or labour agency in 10 (11 with Kentucky's education-and-labour cabinet), and a CTE
   agency in 2 (Idaho, Oklahoma).** Counts are this note's grouping of the table below.
3. **39 jurisdictions have a "PYs 2026-2027 (Mod)" plan in the portal map; 18 show only "PYs 2024-2027".** The
   2026 modification is the required two-year review of a four-year plan (34 CFR 463.135(b)(1) and 463.145(a)(1),
   F, eCFR). For the 18, whether a 2026 modification was filed, is pending, or is simply not yet in the map is
   UNVERIFIED. Corpus 1 counted 23 jurisdictions with a 2026 entry on 2026-11-19 (its note 07, "Access problems"),
   so entries are still being added.
4. **39 plans are Combined, 18 Unified, by the badge on the newest plan.** "Combined" means at least one partner
   program beyond the six core programs. It does not mean Perkins is included; that was not checked here.
5. **No 2026 entry has a download file** (0 of 39 in the settings JSON, F). The 2026 text exists only as HTML nodes.
6. **Two agency changes surfaced, both UNVERIFIED as to cause:**
   - Montana's 2024 plan names the Office of Public Instruction (F). The NASDAE directory lists the Montana Department
     of Labor and Industry (S). Montana has no 2026 entry.
   - Indiana's 2026 plan names the Department of Workforce Development (F). The NASDAE directory lists an "Indiana
     Workforce Development Agency" (S). This may be a renaming.

## Table

Columns: jurisdiction; Title II agency as entered in the plan ("Applicant's Organization"); this note's grouping;
plan type badge; newest plan in the portal map; evidence (node fetched).

| Jurisdiction | Title II agency (as entered) | Grouping | Type | Newest plan | Evidence |
|---|---|---|---|---|---|
| Alabama | Alabama Community College System | college | Combined | Alabama PYs 2026-2027 (Mod) | F (DOL node 617091) |
| Alaska | Alaska Department of Labor and Workforce Development | workforce | Combined | Alaska PYs 2026-2027 (Mod) | F (DOL node 617096) |
| American Samoa | American Samoa Adult Education Literacy and Extended Learning | other (territory adult ed office) | Unified | American Samoa PYs 2026-2027 (Mod) | F (DOL node 617101) |
| Arizona | Arizona Department of Education | K-12 | Unified | Arizona PYs 2026-2027 (Mod) | F (DOL node 617106) |
| Arkansas | Arkansas Workforce Connections, Office of Adult Education | workforce | Combined | Arkansas PYs 2026-2027 (Mod) | F (DOL node 617111) |
| California | California Department of Education | K-12 | Unified | California PYs 2024-2027 | F (DOL node 492671) |
| Colorado | Colorado Department of Education, Office of Adult Education initiatives | K-12 | Combined | Colorado PYs 2024-2027 | F (DOL node 492676) |
| Connecticut | CT State Department of Education | K-12 | Unified | Connecticut PYs 2026-2027 (Mod) | F (DOL node 617126) |
| Delaware | Delaware Department of Education | K-12 | Combined | Delaware PYs 2026-2027 (Mod) | F (DOL node 617131) |
| District of Columbia | DC Office of the State Superintendent of Education | K-12 | Unified | District of Columbia PYs 2026-2027 (Mod) | F (DOL node 617136) |
| Florida | Florida Department of Education | K-12 + college (one board) | Combined | Florida PYs 2026-2027 (Mod) | F (DOL node 617141) |
| Georgia | Technical College System of Georgia | college | Combined | Georgia PYs 2026-2027 (Mod) | F (DOL node 617146) |
| Guam | Guam Community College | college | Combined | Guam PYs 2024-2027 | F (DOL node 492706) |
| Hawaii | Hawaii State Department of Education | K-12 | Unified | Hawaii PYs 2026-2027 (Mod) | F (DOL node 617156) |
| Idaho | Idaho Division of Career Technical Education | CTE agency | Combined | Idaho PYs 2026-2027 (Mod) | F (DOL node 617161) |
| Illinois | Illinois Community College Board | college | Unified | Illinois PYs 2024-2027 | F (DOL node 492721) |
| Indiana | Indiana Department of Workforce Development | workforce | Unified | Indiana PYs 2026-2027 (Mod) | F (DOL node 617171) |
| Iowa | Iowa Workforce Development | workforce | Unified | Iowa PYs 2026-2027 (Mod) | F (DOL node 617176) |
| Kansas | Kansas Board of Regents | postsecondary board | Combined | Kansas PYs 2026-2027 (Mod) | F (DOL node 617181) |
| Kentucky | Office of Adult Education (OAE)Kentucky Adult Education (KYAE), Education & Labor Cabinet | education-labor cabinet | Combined | Kentucky PYs 2026-2027 (Mod) | F (DOL node 617186) |
| Louisiana | Louisiana Community & Technical College System | college | Combined | Louisiana PYs 2024-2027 | F (DOL node 492746) |
| Maine | Maine Department of Education | K-12 | Unified | Maine PYs 2024-2027 | F (DOL node 492751) |
| Maryland | Maryland Department of Labor | workforce | Combined | Maryland PYs 2024-2027 | F (DOL node 492756) |
| Massachusetts | Department of Elementary and Secondary Education | K-12 | Combined | Massachusetts PYs 2024-2027 | F (DOL node 492761) |
| Michigan | Department of Labor and Economic Opportunity, Employment and Training (LEO-E&T) | workforce | Combined | Michigan PYs 2026-2027 (Mod) | F (DOL node 617211) |
| Minnesota | Minnesota Department of Education | K-12 | Combined | Minnesota PYs 2026-2027 (Mod) | F (DOL node 617216) |
| Mississippi | Mississippi Community College Board | college | Combined | Mississippi PYs 2024-2027 | F (DOL node 492776) |
| Missouri | Missouri Department of Elementary and Secondary Education AEL | K-12 | Combined | Missouri PYs 2026-2027 (Mod) | F (DOL node 617226) |
| Montana | Montana State Office of Public Instruction | K-12 (2024 plan); see note | Combined | Montana PYs 2024-2027 | F (DOL node 492786) |
| Nebraska | Nebraska Department of Education | K-12 | Combined | Nebraska PYs 2024-2027 | F (DOL node 492791) |
| Nevada | Nevada Department of Education | K-12 | Unified | Nevada PYs 2026-2027 (Mod) | F (DOL node 617241) |
| New Hampshire | NH Department of Education | K-12 | Combined | New Hampshire PYs 2026-2027 (Mod) | F (DOL node 617246) |
| New Jersey | NJ Department of Labor | workforce | Combined | New Jersey PYs 2026-2027 (Mod) | F (DOL node 617251) |
| New Mexico | New Mexico Higher Education Department | postsecondary agency | Combined | New Mexico PYs 2024-2027 | F (DOL node 492811) |
| New York | New York State Education Department - Adult Education | all-levels education dept | Combined | New York PYs 2026-2027 (Mod) | F (DOL node 617261) |
| North Carolina | North Carolina Community College System Office | college | Unified | North Carolina PYs 2024-2027 | F (DOL node 492821) |
| North Dakota | North Dakota Department of Public Instruction | K-12 | Unified | North Dakota PYs 2026-2027 (Mod) | S (NASDAE directory; DOL node 617271 has no organisation) |
| Northern Marianas | Northern Marianas College | college | Unified | Northern Marianas PYs 2026-2027 (Mod) | S (NASDAE directory; DOL node 617276 has no organisation) |
| Ohio | Ohio Department of Education and Workforce | K-12 / workforce dept | Combined | Ohio PYs 2026-2027 (Mod) | S (NASDAE directory; DOL node 617281 has no organisation) |
| Oklahoma | Oklahoma Career and Technolgy Education [sic] | CTE agency | Combined | Oklahoma PYs 2026-2027 (Mod) | F (DOL node 617286) |
| Oregon | Oregon Higher Education Coordinating Commission / Office of Community Colleges and Workforce Development | postsecondary agency | Combined | Oregon PYs 2026-2027 (Mod) | F (DOL node 617291) |
| Palau | Ministry of Education | education ministry | Unified | Palau PYs 2024-2027 | F (DOL node 492851) |
| Pennsylvania | Pennsylvania Department of Education | K-12 | Combined | Pennsylvania PYs 2026-2027 (Mod) | F (DOL node 617301) |
| Puerto Rico | Puerto Rico Department of Education | K-12 | Unified | Puerto Rico PYs 2026-2027 (Mod) | F (DOL node 617306) |
| Rhode Island | Rhode Island Department of Elementary & Secondary Education | K-12 | Combined | Rhode Island PYs 2024-2027 | F (DOL node 492866) |
| South Carolina | South Carolina Department of Education | K-12 | Combined | South Carolina PYs 2026-2027 (Mod) | F (DOL node 617316) |
| South Dakota | South Dakota Department of Labor and Regulation | workforce | Combined | South Dakota PYs 2026-2027 (Mod) | F (DOL node 617321) |
| Tennessee | Tennessee Department of Labor and Workforce Development | workforce | Combined | Tennessee PYs 2024-2027 | F (DOL node 492881) |
| Texas | Texas Workforce Commission | workforce | Combined | Texas PYs 2026-2027 (Mod) | F (DOL node 617331) |
| Utah | Utah State Board of Education | K-12 | Combined | Utah PYs 2026-2027 (Mod) | F (DOL node 617336) |
| Vermont | Vermont Agency of Education | K-12 | Combined | Vermont PYs 2026-2027 (Mod) | F (DOL node 617341) |
| Virgin Islands | Virgin  Islands Department of Education | K-12 | Unified | Virgin Islands PYs 2026-2027 (Mod) | F (DOL node 617346) |
| Virginia | Virginia Department of Education | K-12 | Combined | Virginia PYs 2024-2027 | F (DOL node 492906) |
| Washington | State Board for Community and Technical Colleges | college | Combined | Washington PYs 2026-2027 (Mod) | F (DOL node 617356) |
| West Virginia | WV Department of Education | K-12 | Combined | West Virginia PYs 2026-2027 (Mod) | F (DOL node 617361) |
| Wisconsin | Wisconsin Technical College System | college | Combined | Wisconsin PYs 2024-2027 | S (NASDAE directory; DOL node 492921 has no organisation) |
| Wyoming | Wyoming Community College Commission | college | Unified | Wyoming PYs 2026-2027 (Mod) | F (DOL node 617371) |

Row notes:

- **Florida, Montana, New Mexico, Oklahoma:** the organisation sits in a differently labelled cell; read on the second
  pass (F).
- **American Samoa:** the plan names "American Samoa Adult Education Literacy and Extended Learning" (F); NASDAE lists
  American Samoa Community College as the agency (S). The program may sit inside the college; UNVERIFIED.
- **Delaware:** the plan names the Delaware Department of Education (F). NASDAE prints "Delaware Department of Public
  Instruction" (S).
- **Kentucky:** "Office of Adult Education (OAE) Kentucky Adult Education (KYAE), Education & Labor Cabinet" (F).
- **Oregon:** HECC, Office of Community Colleges and Workforce Development (F). A 2025 bill to move WIOA duties from
  HECC to the Bureau of Labor and Industries, HB 2708 (2025R1), stayed in House committee with no chapter number
  (live status read through the OregonAI Session Gateway's legislature mirror, 2026-12-13, which queried
  https://api.oregonlegislature.gov/odata/odataservice.svc). Whether it touched Title II was not checked.

## Gaps

- The 2026 plan text for the 18 jurisdictions without a 2026 entry: not found here.
- Perkins inclusion in each Combined plan: not checked (corpus 1's job; its note 06 has its own count).
- Approval dates of the plans: the portal pages read do not print them; UNVERIFIED.
- The DOL portal's own terms of use: not read (as in corpus 1).
- The Marshall Islands and other freely associated states appear on HiSET's state list
  (https://hiset.org/get-started/state-requirements/, F) but not in the WIOA portal map (F).

## Sources

All read 2026-12-13.

- DOL WIOA State Plan Portal home page and settings JSON: https://wioaplans.dol.gov/ (F)
- AEFLA "Authorizing or Certifying Representative" nodes: `https://wioaplans.dol.gov/node/<id>` with the ids in the
  table (F)
- Oregon plan pages used to derive the offsets: https://wioaplans.dol.gov/node/585371 and
  https://wioaplans.dol.gov/node/452086 (F)
- 34 CFR 463.135 and 463.145 (modification rules), eCFR versioner API, part 463 as of 2026-12-01:
  https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-34.xml?part=463 (F)
- NASDAE state directory: https://nasdae.org/state-ae-directory/ (S for agency names)
- Corpus 1 note 07: https://github.com/OregonAI/states-career-technical-education/blob/main/docs/research/07-plan-structure.md (read 2026-12-13)

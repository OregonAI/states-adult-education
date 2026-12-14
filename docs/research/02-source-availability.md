# 02 — Source availability: where the primary documents live, and whether they fetch

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Not legal advice.

## How to read this

- **F**: fetched and read in this pass, 2026-12-13.
- **S**: seen only in a search-result snippet or a secondary summary.
- **E**: read in an OregonAI mirror (ERF, federal-reference, the legislature mirror) through the corpus gateway;
  the official URL is given.
- **UNVERIFIED**: not confirmed.
- **BLOCKED**: the host refused the fetch, or served a challenge, firewall page or script shell instead of the page.

Method:

- **Clients.** `curl` with the honest User-Agent `research-fetcher/1.0 (automated public-document availability
  check; low rate; curl)`, about 2 seconds apart; and the session's WebFetch tool for Oregon's rule database only,
  because corpus 1 found that host serves curl a firewall page (its note 02 §3.3). No browser User-Agent, no
  headless browser, no mirror of a blocked page, no certificate checks turned off.
- **Not retried.** Hosts corpus 1 recorded as blocked were not fetched again: `www.ed.gov`, `www.dol.gov`
  (newsroom), `ecs.org`, `fldoe.org`, `flrules.org` (curl), `rules.ok.gov` (corpus 1 note 02 §3.3 and note 09 §1;
  its issue #11).
- **Robots.txt** was not read for the sample hosts in this pass. Corpus 1's spec sets robots aside for its pilot
  (spec, Corpus rules 9); whether that carries over is an owner decision (00).
- **Sample.** Oregon plus four states chosen to differ (§3). One or two page fetches each.
- Nothing was mirrored. Files were read in a scratch folder and deleted.

## Bottom line

1. **The Title II plan sections are reliably fetchable for every jurisdiction.** The DOL WIOA portal served every
   page asked of it (about 80 requests, all HTTP 200, no gate), and the home page's settings JSON lists every plan
   node (F). This is the same route corpus 1 uses for Perkins blocks; Title II needs no new access work.
2. **The state layer is fetchable where it is plain HTML or PDF on an agency site.** Oregon (oregon.gov),
   Massachusetts (doe.mass.edu), Washington (sbctc.edu, lawfilesext.leg.wa.gov) and Indiana (in.gov) served every
   page tried (F).
3. **Three hosts in the sample refused or hid their content, all on the rules or K-12 side:**
   - California's regulations host `govt.westlaw.com` (Title 5 CCR, where the HSE rules sit): 403, Cloudflare
     "Sorry, you have been blocked" (BLOCKED).
   - `www.cde.ca.gov`: the first page served; the second request was redirected to a Radware bot challenge at
     `validate.perfdrive.com` (BLOCKED).
   - Indiana's Administrative Code app `iar.iga.in.gov`: a 735-byte "You need to enable JavaScript" shell (BLOCKED
     for a plain fetcher). Corpus 1 met the same shell (its issue #121, Indiana).
4. **Three federal or federally sponsored data hosts refused:** `nrsweb.org` (403, Azure WAF), `lincs.ed.gov` (403)
   and `careeronestop.org` (403, Cloudflare challenge).
5. **Most operative adult education text is sub-statutory.** Oregon has two short statute groups and three rules
   for this domain (04), against a 112-page Title II policy manual. Indiana runs HSE testing through numbered DWD
   policies (2019-01, now at Change 8) under a statute. This matches corpus 1's finding for CTE (its note 02 §4).
6. **Legal footing: corpus 1's analysis carries over** (its note 02 §1). Plans and state guidance are state works,
   not federal works, even on a federal host. Statutes and rules are edicts. New for this domain: **HSE test content,
   vendor policy pages and the CASAS and other NRS-approved tests are private copyright** and stay out. GED Testing
   Service reserves text and data mining rights in its footer (F).

## 1. The federal layer

| Item | Host | Format | Fetch result | Evidence |
|---|---|---|---|---|
| Title II plan sections, 57 jurisdictions | `wioaplans.dol.gov` node pages | HTML; prompt and answer in separate elements | 200 every time (about 80 requests over 2026-12-13); home page settings JSON gives the plan map | F; see 06, 07 |
| 2024 plan downloads | `wioaplans.dol.gov/sites/default/files/pdfs/state-plan/...` | DOCX (some PDF) | Listed in the settings JSON; not downloaded | F (listing) |
| 2026 modification downloads | — | none | 0 of 39 2026 entries have a file | F |
| Portal search `/plan-search` | `wioaplans.dol.gov` | — | Gated (corpus 1 note 02); not needed and not retried | corpus 1 |
| WIOA Title II statute | `www.govinfo.gov` (USCODE-2023, 29 U.S.C. ch. 32 subch. II) | HTML | 200 | F |
| 34 CFR part 463 | `www.ecfr.gov` versioner API | JSON structure; XML full text | 200; the full-text endpoint returns 406 unless the request accepts a compressed response, then 200 | F |
| AEFLA allocation memos, appropriations | `octae.ed.gov`, `aefla.s3.amazonaws.com` | HTML, PDF | 200 (pages); memos listed, not opened | F |
| OCTAE program memoranda index | `www.ed.gov/...program-memoranda` | — | Not fetched (corpus 1: `www.ed.gov` 403) | — |
| PM 26-3 (ED-DOL co-administration) | `s3.amazonaws.com/PCRN/docs/` | PDF, text layer | 200 | F |
| NRS | `nrsweb.org` | — | **403**, Azure WAF page | F (refusal) |
| LINCS | `lincs.ed.gov` | — | **403** Forbidden | F (refusal) |
| CareerOneStop state HSE table | `www.careeronestop.org` | — | **403**, Cloudflare "Just a moment..." | F (refusal) |

## 2. Oregon

| Item | Host | Format | Fetch result | Evidence |
|---|---|---|---|---|
| ORS 344.760-344.770 (Adult Literacy Act), ORS 350.175-350.176 (HSE certificates), ORS 341.317 (education in correctional facilities) | `www.oregonlegislature.gov/bills_laws/ors/ors344.html`, `ors350.html`, `ors341.html` | HTML, whole chapter per page | 200 (curl) | F |
| OAR 589-007-0400, -0500, -0600 (GED program, GED fees, Adult High School Diploma) | `secure.sos.state.or.us/oard/...` | HTML | Served to WebFetch (curl not tried here; corpus 1 found curl gets a firewall page with HTTP 200, and the toolkit Fetcher gets the real page, its note 09 §1) | F (WebFetch) |
| WIOA plan, Title II sections (PYs 2026-2027 Mod) | `wioaplans.dol.gov` | HTML | 200 | F |
| ABS Policy Manual 2026-2027 | `www.oregon.gov/highered/.../Documents/adult-basic-skills/2026-2027%20ABS%20Policy%20Manual%20updated%20formatting%20only%207.30.pdf` | PDF, text layer, 112 pages, made with "Acrobat PDFMaker 26 for Word" | 200 | F |
| ABS resources page (assessment policy, data manual, IET toolkit, calendar) | `www.oregon.gov/highered/about/community-colleges-workforce-development/pages/abs-resources.aspx` | HTML index of PDF, DOCX, XLSX | 200 | F |
| High School Equivalency program page | `.../pages/hs-equivalency.aspx` | HTML | 200 | F |
| Adult High School Diploma provider page and manual | `.../pages/ahsd-resources.aspx` | HTML index; manual and appendices A-K as PDFs | 200 | F |
| ODE GED Option pages | `www.oregon.gov/ode/learning-options/GED/...` | HTML | 200 | F |

One Oregon quirk: the ABS manual is posted twice, as a PDF under `Documents/adult-basic-skills/` and as a DOCX named
"final (2)" under `Documents/ahsd-resources/` (S, search results). Which one is the edition of record is
UNVERIFIED.

## 3. The four sample states

Chosen to differ by where Title II sits (agency per 06):

| State | Why chosen | Title II agency (06, F) |
|---|---|---|
| Massachusetts | Title II in the K-12 agency | Department of Elementary and Secondary Education |
| Washington | Title II in the community college system; Oregon's nearest peer; a corpus 1 pilot state | State Board for Community and Technical Colleges |
| Indiana | Title II in a workforce agency; HSE governed by agency policy | Indiana Department of Workforce Development |
| California | The large state; Title II in the K-12 agency, with HSE rules in Title 5 CCR | California Department of Education |

### 3.1 Fetch log

| State | URL | Result | What it is |
|---|---|---|---|
| MA | https://www.doe.mass.edu/acls/ | 200, HTML | Adult and Community Learning Services index: "Adult Education Policies", "Current Funding Opportunities", "High School Equivalency", "Workforce Innovation and Opportunity Act" |
| MA | https://www.doe.mass.edu/hse/ | 200, HTML | HSE testing program. "Effective November 23, 2022, Massachusetts High School Equivalency candidates will be able to combine ... GED® and ... HiSET® subtest scores" |
| WA | https://www.sbctc.edu/colleges-staff/programs-services/basic-education-for-adults/beda-handbook/eligible-students | 200, HTML | BEdA handbook: adults "may not be denied participation ... because they do not have state residency, do not have U.S. citizenship" |
| WA | https://lawfilesext.leg.wa.gov/Law/WAC/WAC%20131%20%20TITLE/WAC%20131%20-%2048%20%20CHAPTER/WAC%20131%20-%2048%20%20CHAPTER.htm | 200, HTML | Chapter 131-48 WAC, "HIGH SCHOOL EQUIVALENCY CERTIFICATE", 11 sections (131-48-010 to -140), "Last Update: 1/20/17" |
| IN | https://www.in.gov/dwd/career-training-adult-ed/adult-ed/amplifyae/program-policy-and-guidance/ | 200, HTML | "In Indiana, adult education is administered by the Department of Workforce Development (DWD)"; links IC 22-4.1-20 (Adult Education), IC 22-4.1-18, and DWD policies 2013-07, 2015-12, 2017-15 and the HSE testing policy |
| IN | https://www.in.gov/dA/8ddf38bca2/2019-01-PC8_HSE_Testing.pdf | 200, PDF, text layer | DWD Policy 2019-01, Change 8, "High School Equivalency Testing", dated July 1, 2026; rescinds Change 7 |
| IN | https://iar.iga.in.gov/code/2026/511/11 | 200, 735 bytes | **Script shell** ("You need to enable JavaScript to run this app") — BLOCKED for a plain fetcher |
| CA | https://www.cde.ca.gov/sp/ae/ | 200, HTML | CDE adult education section (navigation-heavy page) |
| CA | https://www.cde.ca.gov/TA/Tg/gd/hseligibilityreqs.asp | **Redirected to `validate.perfdrive.com`** (Radware bot manager) | BLOCKED on the second request to the host |
| CA | https://govt.westlaw.com/calregs/... (Title 5 CCR) | **403**, Cloudflare "Sorry, you have been blocked" | BLOCKED |

Leads from search snippets, not opened (S): California's HSE rules are 5 CCR 11530-11532, amended in a 2024
rulemaking whose documents CDE posts as DOCX at `cde.ca.gov/Re/lr/rr/documents/`; Massachusetts runs an Adult
Diploma Program funded by ACLS; Washington's BEdA enrolment rule cites SBCTC Policy Manual 3.20.10.F; Indiana's
Title 511 IAC Article 11 covers adult education.

### 3.2 Where each layer lives in the sample

| State | Statute | Rules | Plan | Policy manual / guidance | HSE rule | Access |
|---|---|---|---|---|---|---|
| OR | ORS 344.760-.770; 350.175-.176 | OAR 589-007-0400 to -0600 | DOL portal | ABS Policy Manual; assessment policy; AHSD manual | OAR 589-007-0400, -0500 | All fetch (OARD via WebFetch or the toolkit Fetcher) |
| MA | UNVERIFIED (not located in this pass) | UNVERIFIED (no 603 CMR HSE regulation found, S) | DOL portal | ACLS "Adult Education Policies" page (linked, not opened) | DESE HSE program pages | Fetch |
| WA | UNVERIFIED (RCW not opened) | WAC 131-48 (HSE) | DOL portal | SBCTC BEdA handbook; SBCTC Policy Manual ch. 3 (S) | WAC 131-48 | Fetch (`app.leg.wa.gov` has `Disallow: /` per corpus 1; `lawfilesext` served) |
| IN | IC 22-4.1-18, 22-4.1-20 (linked, not opened) | 511 IAC 11 (S) | DOL portal | DWD policies (numbered, with changes) | DWD Policy 2019-01 | Agency site fetches; IAC is a script shell |
| CA | Education Code 51421 (S) | 5 CCR 11530-11532 (S) | DOL portal | CDE adult education pages | 5 CCR | CDE: bot challenge on second request; CCR host 403 |

## 4. Instruments that would be stubs, and why

| Instrument | Reason |
|---|---|
| California Title 5 CCR text on `govt.westlaw.com` | Host refuses (403). CDE posts the 2024 rulemaking text as DOCX (S), which is not the code of record |
| CDE pages beyond the first request | Bot challenge |
| Indiana Administrative Code (511 IAC 11) | Script shell, no text (as corpus 1 found) |
| NRS federal tables and TA guide on `nrsweb.org` | Host refuses. Oregon reposts the NRS tables on oregon.gov (F, ABS resources page); whether a state repost may stand in for the federal file is an owner decision |
| HSE test content, CASAS and other assessment content, vendor policy pages | Private copyright; out by type |
| Grant applications, provider files, monitoring records | Not public on the web (assumed from corpus 1's pattern; UNVERIFIED here) |
| The four plans whose AEFLA representative node is empty (ND, CNMI, OH, WI) | The node is empty, not refused; the other Title II nodes of those plans were not checked |

## 5. Legal footing: what is new for this domain

Corpus 1's note 02 §1 applies as written: statutes and rules are edicts; state plans and agency guidance are state
works whose status rests on inference, not a holding. Points specific to corpus 2:

| Instrument | Position | Risk |
|---|---|---|
| Title II plan sections on the DOL portal | State-authored text on a federal host, like the Perkins blocks | Low-medium (as corpus 1) |
| State adult education policy manuals, assessment policies, RFAs | Agency staff works; no notice found on Oregon's manual in the pages read | Low-medium |
| Vendor HSE policy pages (GED, HiSET) | Private; GED reserves text and data mining rights (F) | High: exclude |
| HSE and NRS-approved tests (GED, HiSET, CASAS and others) | Private copyright | High: exclude |
| Federal NRS guidance | US Government work | Low on copyright; access refused |

## Gaps

- Robots.txt and terms for the sample hosts: not read.
- The toolkit's own Fetcher was not run on any host in this pass. curl results are the closer proxy for an
  automated crawler; WebFetch results (OARD) are not.
- Massachusetts and Washington statutes, Indiana statutes and California's Education Code: not opened.
- The ABS manual DOCX/PDF duplication in Oregon: not resolved.

## Sources

All 2026-12-13; F unless marked.

- https://wioaplans.dol.gov/ and node pages (06)
- https://www.govinfo.gov/content/pkg/USCODE-2023-title29/html/USCODE-2023-title29-chap32-subchapII.htm
- https://www.ecfr.gov/api/versioner/v1/structure/current/title-34.json?part=463 and
  https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-34.xml?part=463
- https://octae.ed.gov/aefla/grants/state-grants; https://s3.amazonaws.com/PCRN/docs/FINAL_Aligning_WIOA_Perkins_03.26.2026.pdf
- https://nrsweb.org/ (BLOCKED); https://lincs.ed.gov/ (BLOCKED); https://www.careeronestop.org/FindTraining/Types/state-hse-options.aspx (BLOCKED)
- Oregon: https://www.oregonlegislature.gov/bills_laws/ors/ors344.html, .../ors350.html, .../ors341.html;
  https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0500,
  https://secure.sos.state.or.us/oard/view.action?ruleNumber=589-007-0400,
  https://secure.sos.state.or.us/oard/displayDivisionRules.action?selectedDivision=2686 (WebFetch);
  the oregon.gov pages listed in §2
- Massachusetts, Washington, Indiana, California: the URLs in §3.1
- Corpus 1 notes 02 and 09, spec, issues #11 and #121: https://github.com/OregonAI/states-career-technical-education

# Kansas: what `src/states/kansas.py` is, what was found beyond the research notes, what was not held

Dated 2026-12-15 (UTC; the documents' `retrieved` field shows the toolkit's local date, 2026-12-14). Every fetch was made through
`src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host rate limit, curl transport on a challenge). No host refused or challenged
a request. One request answered 404 (section 5). This note is the record the header of `src/states/kansas.py` points to.

## 1. The code

**`src/states/kansas.py`** is corpus 1's file at `a4bc969` adapted. Four functions and three constants are corpus 1's text, byte for byte,
and are hashed by `tests/kansas/test_kansas_adapted_file.py` (computed from corpus 1's file, not from this one): the Revisor of Statutes'
section reader (`ksa_html_to_text`, `_check_statute`), the link-target writer and skip classes of the Board of Regents' page reader, and the
rule identity check (`_check_rule`). What changed:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1's file, commit and this note | `src/COPIED.md` rule for a derived file |
| The Perkins plan readers, the PDF slice readers and the Board Policy Manual slice are not carried | no Perkins plan is held; the manual prints no adult education policy (section 5) |
| `kbor_html_to_text` reads a category page's description (`category-desc`) when there is no article body, and keeps the `<h2>` title printed under a site-category `<h1>` | the Board's high school equivalency pages use two other Joomla templates than corpus 1's rule pages |
| New `_check_rule_set` | the GED rules page prints two rules (`88-24-1` with no full stop after the number, `88-24-2`) and is one document |
| New `_check_page` | a page entry is the cited page when its `identity_text` is the heading or the title under it |
| `to_text`, `check_identity`, `effective_date`, `source_version`, `snapshot`, `notes`, `extra_notes`: branches for `title_ii_plan` (the shared `src/title_ii_plan.py`), a rule's version (not set for a page of two rules) and the pages | the sources this corpus holds |

Word and PDF sources use the shared readers. Tests in `tests/kansas/` use real bytes fetched on 2026-12-15: three sections of K.S.A. chapter
74, two AO-K to Work rule pages and the GED rules page, four Board pages in three templates, and five portal nodes.

## 2. Counts

48 seed entries: 38 documents, 2 stubs, 8 watched index pages; 9 `left_out` items. Documents by type: statute 13, rule 6, procedure 8,
title_ii_plan 11. Stubs by cause: a blank form 1 (the Pathway to Career requirements checklist), a legacy `.xls` workbook 1 (the AO-K
Pathways and Credentials List, not fetched).

Hosts and requests of this state (the portal home page counted once for the five states): `kansasregents.gov` 28, `www.ksrevisor.gov` 20,
`wioaplans.dol.gov` 16 (the plan page and 15 nodes) and the home page. 65 requests, all HTTP 200 but one 404.

## 3. Done-check, the five classes

- (a) Title II plan items: held, 11 documents from 15 nodes of the Combined State Plan for PYs 2026-2027 (Mod), the newest the portal shows
  (G9); the forms are merged from 5 nodes (G4).
- (b) Statutes: K.S.A. 74-32,143 (the 1999 transfer of adult education to the Board of Regents), 74-32,253 to 74-32,263 (the adult education
  act: definitions, federal law and state plan, funds, programs, agreements, entitlements, the local tax levy, rules, supplementary programs,
  teachers, GED credentials) and 74-32,267 (the AO-K to Work program). No statute of the education of adults in custody was found
  (left_out).
- (c) Rules: K.A.R. 88-24-1 and 88-24-2 (the GED, one page, whole article) and 88-25-1 to 88-25-5 (the AO-K to Work program, which is the
  Kansas pathway to career high school equivalency), from the Board's own pages.
- (d) Policy, manuals and other sub-statutory documents: the Title II Policy Manual (2025-2030), the FY2027 Assessment Policy, the AO-K
  Handbook (updated July 2026), the practitioner roles descriptions, and four Board pages on high school equivalency. The Board Policy Manual
  prints no adult education policy.
- (e) Grant competition: none posted on the pages read (left_out).

## 4. G6, the pasted-prompt scan

For each of the 15 nodes the answer was compared with the node's federal prompt by eight-word sequences. Eleven nodes share none. Item b
shares runs of 8 and 12 words, item c a run of 14, item d seven runs (66, 10, 34, 37, 11, 47 and 38 words: the state's answer repeats the
Guide's wording for the IELCE items it describes), the first Section 427 node one run of 8. The portal prints the answer apart from its
prompt and the mirror holds every answer whole.

## 5. Found beyond the research notes

- The Board's GED rules and the AO-K to Work rules are posted on the Board's own site (Joomla), one rule a page for the second set, so they
  are held from there; the Kansas Administrative Regulations site was not fetched. The AO-K to Work rules are the high school equivalency
  rules of the Kansas pathway to career: K.A.R. 88-25-4 sets the math, English and civics demonstrations and 88-25-5 the credential fee.
- K.A.R. 88-25-2 adopts by reference the Board's "AO-K career pathways: approved credentials and pathways list" dated August 30, 2019. The AO-K
  page links a list dated February 11, 2026 as a `.xls` file; the entry is a stub (the corpus reads `.xlsx`), and its note says the rule adopts
  the 2019 list, not this one.
- The Adult Education Resources page's link for the AO-K Handbook (`/resources/2025_AO-K_policy_manual.pdf`) answers 404; the AO-K page
  links the July 2026 Handbook, which is held. The Handbook's two postings are one document at its newest edition.
- The Board Policy Manual (a PDF of 186 pages, last revised November 23, 2026) was read and prints none of 'adult education', 'high school
  equivalency', 'adult basic', 'adult learner', 'GED' or 'AO-K'. The Board's adult education policy is the Title II Policy Manual.
- K.A.R. 88-25-3 lists the career readiness certificates that count toward the credential, among them the ACT WorkKeys National Career
  Readiness Certificate. The rule is part of the high school equivalency rules and is held; the certificate itself is out of scope.
- A page's `<h1>` on the Board's site can be the site category: the Pathway to Career page's heading is "Kansas GED Information" and its
  title is the `<h2>` under it. Both lines are kept, as printed.
- The email notice "This email address is being protected from spambots" is the page's own text where the site hides an address; it is kept.

## 6. Stubs, and what would lift each

| Stub | Why | Lift |
|---|---|---|
| ks-pathway-to-career-requirements-checklist | blank form | the owner rules that blank forms are held |
| ks-ao-k-pathways-and-credentials-list | legacy `.xls`, not fetched | a `.xls` reader in corpus-toolkit, or an `.xlsx` or PDF copy from the Board |

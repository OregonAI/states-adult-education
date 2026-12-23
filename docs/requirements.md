# Requirements: states-adult-education

Status: APPROVED by the owner on 2026-12-14. Written 2026-12-13; updated 2026-12-14 for the owner's rulings of that day
(`docs/research/10-owner-decisions.md`, "Rulings of 2026-12-14"), which are folded in below. Nothing else here is
decided until the owner approves it; where a requirement rests on a proposal and not on a decision, it says so.

This file says what the corpus must do and why. The spec (`docs/spec.md`, not written yet) records what the owner
decides after reading this. No code, seed list, config or document exists yet, and no source was fetched to write
this file: every fact comes from `docs/research/` (fetched 2026-12-13 and tagged there, plus the first fetch of
2026-12-14 in note 11), from the owner's decisions and rulings, or from public files of corpus 1 and federal-reference
read on 2026-12-13.

## How to read the sources

Each requirement ends with `Source:` and one or more of these:

| Label | Means |
|---|---|
| `D1` to `D9` | Owner decision 1 to 9, `docs/research/10-owner-decisions.md` (2026-12-13) |
| `Ruling G1` etc. | The owner's ruling of 2026-12-14 on that item, same file ("Rulings of 2026-12-14"). Where a ruling differs from a decision, the ruling governs. `Ruling PR`, `Ruling Approval` and `Ruling Done` are its three all-corpora rulings |
| `Note NN §x` | `docs/research/NN-*.md`, section x. `00` is the summary |
| `REPO` | This repo's own rules: `CLAUDE.md`, `docs/CLAUDE.md`, `_meta/CLAUDE.md`, `src/CLAUDE.md`, `.claude/rules/documents.md` |
| `C1 <file>` | A file of corpus 1, `OregonAI/states-career-technical-education`, main at `a4bc969` (read 2026-12-13) |
| `FR <file>` | A file of `OregonAI/federal-reference`, main at `0d62cd7` (read 2026-12-13) |
| `Reg #11` | The boundary register, `OregonAI/.github#11`, comment of 2026-11-19 |
| `Plan #4`, `#6` | `OregonAI/.github#4` (the six-corpus plan) and `#6` (corpus 2) |

A requirement that rests on a research judgement and not on an owner decision is marked **(proposal)**. A point where
sources disagree or say too little is not decided here: it is in "Conflicts and gaps for the owner" (G1 to G13) and the
requirement points to it. G1, G2, G7, G9, G10 and G11 were ruled on 2026-12-14 and are in section 12.1 (Settled); G3,
G4, G5, G6, G8, G12 and G13 are still open (section 12.2).

## 1. Purpose and reader

**R1. Purpose.** The corpus is a full-text, non-authoritative mirror of how state governments govern adult education
and high school equivalency (HSE), including the Title II (Adult Education and Family Literacy Act, AEFLA) sections of
their WIOA state plans, served to AI agents for cross-state comparison. It is a research tool, not a product.
Source: REPO `CLAUDE.md` (opening); C1 `docs/spec.md` Purpose; Plan #4 (corpus 2 row), #6.

**R2. Reader.** The first reader is a policy analyst in HECC/CCWD, working through an AI agent. They need passages with
citations that they can open at the official source. No staff were consulted: the questions this reader asks are
inferred from public evidence, and are a scoping aid only (R44).
Source: REPO `CLAUDE.md` Hard rule 13; Note 05 "The user"; C1 `docs/spec.md` User.

**R3. Non-authoritative.** Every document says it is a copy, names the official source URL and the retrieval date, and
tells the reader to verify at the source. Every search result carries the document's citation and source URL.
Source: C1 `docs/spec.md` Tools; C1 `_meta/templates/document.md`.

## 2. Scope

### 2.1 In

**R4. States.** The pilot states are Oregon, Washington, Massachusetts and Indiana. Each state is one seed file in
`_meta/sources/`, named for the state. The owner's merge of the PR that holds a state's proposed seed file and its
documents is the approval (R45). States after the pilot are not in scope until the owner approves them (see Open
question 2).
Source: D (Pilot line); REPO `_meta/CLAUDE.md`; Ruling Approval.

**R5. Title II plan sections.** The Title II (AEFLA) sections of each held state's WIOA plan are in, including the two
funding items in the plan's common elements (III.b.5.B.i and III.b.5.B.ii). The unit is in section 3.
Source: D3; Note 07 §2, §4; Note 08 §1.1 (adopted), §1.2.

**R6. Adult education statutes and rules.** State statutes and rules on adult education and literacy, on the Title II
eligible agency's governance and funding of adult education, and on integrated education and training and English
language instruction for adults, are in when in force. Federal law is not copied (R15).
Source: Note 03 §2; Note 04 §1, §2; Note 08 §2.2; REPO `CLAUDE.md` Boundaries.

**R7. HSE and adult diplomas.** HSE (the approved tests, certificate issuance, fees and fee waivers, age and eligibility
rules) and adult high school diploma programs are in, as state law, rule, numbered agency policy or program manual.
Source: D5; Note 03 §2, §5 Q3; Note 08 §6.1 and §7.2 (both among the seven approved rows).

**R8. Sixteen- and seventeen-year-olds.** HSE rules for 16-17 year olds are in by subject, whichever agency issues them
(the approved boundary row, Note 08 §7.1, stands). In Oregon, ORS 350.176 and OAR 589-007-0400 (CCWD's) are in, and so
are the instruments of ODE's GED Option Program that pass R10 and R11; ODE's rule was not found (UNVERIFIED). This
replaces the wording of decision 5 on this point.
Source: Ruling G1 (2026-12-14); Note 08 §7.1; Note 04 §0 point 4; D8.

**R9. Corrections.** Statutes on the education of adults in custody are in by subject (the approved boundary row, Note
08 §4.2, stands). ORS 341.317 and 341.441 are candidates for the Oregon seed list; what they say is read from the
official page after the seed list's merge and its fetch (R45). This replaces the wording of decision 5 on this point.
Source: Ruling G2 (2026-12-14); Note 08 §4.2; D8; Note 04 §1.

**R10. Sub-statutory documents, in.** These are in: manuals, assessment policies, data manuals and standards handbooks
that a state agency issues for its adult education program. IET toolkits are in only where the state requires their
use. Numbered agency or board policies with binding effect are in (type `policy`; proposal, Note 03 §3).
Source: D6; Note 03 §3 (`policy`, `procedure`); Note 04 §4. Classes D6 does not name: G3.

**R11. Sub-statutory documents, out.** Calendars and provider lists are out. A blank form or template is a stub, not a
document.
Source: D6; REPO `.claude/rules/documents.md` ("A blank form or template stays a stub").

**R12. Grant competitions.** Grant competition documents (the Title II notice of funding opportunity or request for
applications, and what the owner rules into the same class) are in, as their own type. See G8 for the type's name,
its unit and what "in force" means for a time-limited competition.
Source: D4; Note 03 §3 (`grant_guidance` proposed), §5 Q2; Note 04 §4 (Grant guidance).

**R13. Index pages.** The official index page of each class of instrument is a `watch_only` seed entry, not a document.
Source: REPO `_meta/CLAUDE.md` (Index pages).

### 2.2 Out

**R14. Out by owner decision.** The National Career Readiness Certificate (OAR 589-007-0700 in Oregon) is out. So are
calendars and provider lists (R11).
Source: D5; D6; Note 08 §8.3.

**R15. Federal law.** The federal statute and rules (WIOA Title II, 29 U.S.C. 3271-3333; 34 CFR part 463; 34 CFR part
462) are not copied here. They live in federal-reference and this corpus links to them (section 6).
Source: REPO `CLAUDE.md` Boundaries; Note 08 §8.4 (proposal only); C1 `docs/spec.md` Out ("Federal requirements").

**R16. WIOA Title I and shared plan sections.** WIOA Title I, eligible training provider lists, one-stop operation and
the shared plan sections that only mention Title II (strategy, State Board, one-stop, data systems; Oregon's State
Board coordination item is node 612161) are out of every state corpus.
Source: Note 08 §1.3 and §8.1; Plan #4 ("Not built as corpora"); D8 (row 1 of the seven).

**R17. Test content and vendor pages.** HSE and assessment test content (GED, HiSET, CASAS and other NRS-approved tests)
and the vendors' state policy pages are not mirrored. A vendor page may be read as a lead to a state's rule. GED Testing
Service reserves text and data mining rights in its footer. This is a legal-risk judgement in the research, not an
owner decision (G13).
Source: Note 01 §2; Note 02 §5; Note 08 §8.5 (proposal only).

**R18. Not an instrument.** Bills not yet enacted, instruments of individual colleges and school districts, grant
applications, provider files and monitoring records are out. Interagency agreements and memoranda are stubs.
Source: C1 `docs/spec.md` Out (the same classes); Note 02 §4 (grant applications and provider files are not public,
assumed from corpus 1's pattern, UNVERIFIED here). Not an owner decision for this corpus: Open question 3.

## 3. Document types, units, ids and frontmatter

### 3.1 Types

**R19. Types.** The corpus holds these `doc_type` values: `statute`, `rule`, `policy`, `procedure` (the toolkit's own
type), `title_ii_plan` and one type for grant competitions. `title_ii_plan` and the grant type are declared in
`_meta/corpus.yml` under `schema: doc_types` with `verbatim: true`, and nowhere else; the toolkit does not change. The
grant type's name is the spec's; `grant_guidance` is the research's proposal (proposal). `executive_order` is declared
only if the spec finds one in force: none was found (Open question 8).
Source: D4; Note 03 §3; Note 09 §1, §2; C1 `_meta/corpus.yml`.

**R20. Content folders are provisional.** The six content folders in the repo frame (`statutes`, `rules`, `policies`,
`procedures`, `title-ii-plans`, `grant-competitions`) follow corpus 1's layout and decisions 3 and 4. The spec fixes the
final set; the folders and the `paths:` list in `.claude/rules/documents.md` are corrected in the same PR.
Source: REPO `.claude/rules/documents.md`; REPO `CLAUDE.md` (Where this repo is).

### 3.2 The unit of a document

**R21. Plan items (D3).** One document per Title II plan item, with the forms merged. The narrative items are:
III.b.5.B.i, III.b.5.B.ii, a, b, c, d, e.1, e.2 and f: nine documents per state, each cut at the portal's own node.
The form-like nodes (certifications, assurances, authorizing representative, GEPA 427) are one merged document. Where
the performance indicators and the "Compliance can be found on ..." pointer go is open: G4.
Source: D3; Note 07 §2, §4 (option A with forms merged); REPO `.claude/rules/documents.md`.

**R22. Plan editions.** Each plan cycle replaces the last under the same ids; git history is the record. Superseded
cycles are not ingested. The text of the newest plan in the portal is mirrored as published: Oregon's 2026 item b still
calls the plan "Unified" and refers to the 2022 competition, and the corpus does not correct it. The newest plan the
portal shows is the one held for every state, and the plan cycle is recorded on each document. For Massachusetts that
is PYs 2024-2027 (the portal's map showed no 2026 entry on 2026-12-14, Note 11); the plan is re-fetched when a
modification appears.
Source: Note 07 §3; C1 `docs/spec.md` Perkins plans 3; Note 06 bottom line 3; Ruling G9 (2026-12-14); Note 11.

**R23. Statutes and rules: cut as corpus 1 cuts.** A statute chapter is taken whole when the whole chapter is in this
domain (Washington's chapter 131-48 WAC, all 11 sections HSE, is such a case). Provisions in a mixed chapter are section
slices cut from the same official page (ORS 344.760-344.770 in chapter 344; ORS 350.175-350.176 in chapter 350). A rule
division is taken whole only when every rule in it is in scope; otherwise single rules (Oregon's OAR 589-007 division has
15 rules, three in scope: -0400, -0500, -0600; -0700 is out by R14). A slice records the out-of-scope sections that
come with the page.
Source: C1 `docs/spec.md` Corpus rules 4; Note 02 §3.1 (WAC 131-48); Note 04 §1, §2; C1 `_meta/sources/oregon.yml`.

**R24. Policy series.** A numbered policy that is reissued with numbered changes (Indiana DWD Policy 2019-01, now Change
8, effective 2026-07-01, which rescinds Change 7) is one document held at its newest change; the replaced change is
removed.
Source: Note 02 §3.1; Note 03 §3 (`policy`); C1 `docs/spec.md` Corpus rules 8.

**R25. Manuals and handbooks.** A manual is mirrored in full, one document per published file. Oregon's 2026-27 ABS
Policy Manual is 112 pages and about 25,900 words (measured in the research with `pdftotext`) and is one document. A
manual's appendices published as separate files are separate entries, each tested against R10 and R11 (proposal, adapted from corpus 1's rule for plan appendices). A manual is held
at the newest edition its issuer publishes (proposal).
Source: Note 04 §4; C1 `docs/spec.md` Scope (Procedures; Editions); REPO `.claude/rules/documents.md`.

### 3.3 Ids and frontmatter

**R26. Ids.** An id is lowercase letters, digits and hyphens, equals the file name, and starts with the state's USPS
code (`or-`, `wa-`, `ma-`, `in-`); a watched index page starts `watch-<code>-`. Corpus 1's pattern is `or-ors-344`,
`or-oar-581-017-0287`, `or-perkins-plan-app-a`. The id pattern for plan items, for example `or-title-ii-plan-b`, is the
spec's (proposal).
Source: REPO `_meta/CLAUDE.md`; REPO `.claude/rules/documents.md`; C1 `_meta/sources/oregon.yml`.

**R27. Corpus 1's frontmatter, unchanged.** Documents carry corpus 1's fields: `schema_version`, `corpus`,
`jurisdiction`, `id`, `title`, `doc_type`, `citation`, `authority_level`, `issuing_body`, `source_url`, `source_format`,
`retrieved`, `source_sha256`, `effective_date`, `source_version`, `status`, `content_mode: verbatim`,
`conversion_notes`, `last_verified`, `verified_by`, `maintainer`, `relationships` and `tags`.
Source: C1 `_meta/templates/document.md`; REPO `CLAUDE.md` Hard rules 5 and 12.

**R28. What this domain needs beyond corpus 1's fields.** Four facts have no field today. The spec must say, for each,
whether it is a tag, an existing field or an extra field under `mcp:` in `corpus.yml` (never `plugins:`):
1. `erf_id`, the id of the matching ERF record: corpus 1's extra field, carried over (D2; R32);
2. the plan cycle and plan type of a `title_ii_plan` (portal label "PYs 2026-2027 (Mod)"; Combined or Unified); the
   cycle must be recorded on each plan document (Ruling G9); corpus 1 marks a combined plan with the tag
   `combined-plan` (Note 03 §4 proposes the same tag);
3. the label "repost" on a state's copy of a federal file, with the state's URL (R38);
4. which agency issued the instrument, when a state has two (the Title II agency and the HSE agency): research found
   that only `tags`, `doc_type`, `jurisdiction` and `issuing_body` are filters, so `issuing_body` must be filled with
   the issuing agency's own name, never with the corpus default.
Source: D2; D7; Ruling G9; Note 06; Note 07 §3; Note 09 §1 (`erf_id`), §4 Q4; REPO `CLAUDE.md` Hard rule 12.

**R29. Dates.** Dates are transcribed from the source. A date the source does not print stays empty.
`last_verified` and `verified_by` stay empty strings; the owner fills them at review.
Source: REPO `.claude/rules/documents.md`; REPO `CLAUDE.md` Hard rule 5.

**R30. Tags.** Tags are per document, set in the seed list, and come only from `_meta/domain.yml`. The research proposes
13: `governance`, `funding`, `providers`, `accountability`, `standards-instruction`, `english-language`,
`iet-career-pathways`, `corrections`, `hse`, `adult-diploma`, `youth-16-17`, `learner-eligibility`, `combined-plan`
(proposal). There is no level split, so there are no `level-*` tags; corpus 1's seed-list check requires them, and the copy of that
framework file is adapted (Ruling G11; R56).
Source: Note 03 §4; Ruling G11; Note 09 §2 (Level tags); C1 `docs/spec.md` Corpus rules 5; REPO `_meta/CLAUDE.md`.

**R31. Domain pack.** `_meta/domain.yml` carries the scope, the inclusion test, a term list of adult education terms
(for example "adult basic education", "adult education", "high school equivalency", "GED", "English as a second
language", "integrated English literacy and civics"), the tags and the types. It is written from the approved spec. A
term is added in the same PR as the seed entry that needs it, and the owner approves it in the review (a term from one
state applies to every state).
Source: Note 09 §2 (Term list); C1 `docs/playbook-add-a-jurisdiction.md` §2; REPO `_meta/CLAUDE.md`.

## 4. Relationships to other corpora

**R32. ERF.** Oregon's ORS and OAR in scope are fetched again here from the official sites, and each such document
records the matching ERF id in `erf_id` (one id or a list). The ids resolved in the research (E): `ors-344.760`,
`ors-344.765`, `ors-350.175`, `ors-350.176`, `ors-341.317`, `oar-589-007-0400`; `oar-589-007-0500` and `-0600` were
seen in search only. Not resolved: ORS 344.770, 341.441, 350.018, 339.030. An id is entered only after
`resolve_citation` returns it at seed time; none is guessed.
Source: D2; Note 04 §1, §2, §6; C1 `docs/spec.md` Corpus rules 3; C1 `tests/test_erf_id.py` exists.

**R33. Corpus 1.** ORS 344.760-344.770 ride inside corpus 1's whole-chapter document `or-ors-344`, which records them
as out of scope ("adult literacy; corpus 2"). This corpus holds them as a slice cut from the same official page and
records `or-ors-344` in the slice's relationships. This is a row in the boundary register (section 11, row 3).
Source: D2; Note 04 §1 (boundary note); Note 08 §3.1; C1 `_meta/sources/oregon.yml`.

**R34. Combined plans.** A combined plan is split by section: Perkins sections go to corpus 1, Title II sections here. A
Title II document names its portal node in `source_url`, so the two corpora's cuts of one plan do not overlap.
Source: Reg #11 (WIOA combined state plans, adopted); Note 08 §1.1.

**R35. federal-reference, today.** Checked 2026-12-13 on main (`0d62cd7`):
- Held: `pl-113-128`, Pub. L. 113-128 (WIOA) as enacted, the whole law with 157 section anchors; Title II is inside it.
- Not held: 34 CFR part 463 (its 34 CFR documents are parts 76, 99, 300 and 303); 34 CFR part 462; 29 U.S.C. 3271-3333
  (its U.S. Code documents are 20 U.S.C. 1232g and sections of chapter 44). ADR-0006 there says it holds the U.S. Code
  sections Oregon cites, on demand.
- Open ticket federal-reference#137 (Perkins and its regulations) says "WIOA Title II and 34 CFR part 463 for the adult
  education corpus: same shape, a later ticket".
This corpus therefore needs added there: 34 CFR part 463 (the research maps 463.20-463.26, 463.35-463.38 and 463.115 to
this domain: Note 03 §2), the WIOA Title II sections as codified (the plan's federal prompts cite "section 231" and
"section 243": Note 07 §2), and possibly 34 CFR part 462
(NRS test suitability). Filing that ticket is the owner's call (Open question 7); it is not filed.
Source: FR `instruments/` listing, `_meta/source-manifest.yml`, `docs/adr/0006-hold-cited-us-code-sections.md`; Note 03 §2; Note 07 §2; Note 01
§1; Note 09 §2 (Federal frame).

**R36. Links to federal-reference.** A document links to a federal-reference id only once that id exists. Until then it
names the federal citation in its text and links to nothing. A link target is never guessed.
Source: C1 `src/build_graph.py` (a reference to another corpus is expected, not an error); REPO `CLAUDE.md` Boundaries.

## 5. Access and provenance

**R37. Access rule (D7).** Corpus 1's access rule carries over unchanged: every fetch goes through `ingest.make_fetcher`
(the toolkit's honest User-Agent, per-host rate limit, and its curl transport when a host challenges the Python client),
one GET per address, one at a time. Nothing else is done to get past a refusal: a refused source becomes a stub. The
rule has three parts and all three carry over (Ruling G10): the fetcher's identity and rate limit apply; robots.txt is
set aside for this pilot, as in corpus 1; refusals and content signals are honoured.
Source: D7; Ruling G10 (2026-12-14); REPO `CLAUDE.md` Hard rule 7; C1 `docs/spec.md` Corpus rules 9; C1 playbook §4.

**R38. Reposts (D7).** A state's repost of a federal NRS file may be held only when labelled a repost, with the state's
URL as `source_url`, and never presented as the federal original. The document says so in its curator note and the
label is queryable (R28 item 3). The federal file on `nrsweb.org` (HTTP 403) stays a stub. Whether the repost is held at
all is decided entry by entry in the seed list ("may be held"), not by this requirement. Oregon's "NRS Federal Reporting
Tables (May 2026)" on oregon.gov is the known case.
Source: D7; Note 02 §4; Note 04 §4, §7 Q4; REPO `CLAUDE.md` Hard rule 8.

**R39. Official sources only.** Text comes from the official state or federal host, never from a third-party copy, a
vendor page or a mirror.
Source: C1 `docs/spec.md` Corpus rules 2; Note 01 §2.

**R40. Full text, never summaries.** `## Full text` is verbatim from the committed snapshot, complete, in source order,
and the provenance gate diffs it. The curator's own words go only in `## At a glance`, `## Curator notes` and
`## Cross-references`. Where the source cannot be read with certainty (a scan with no text layer, a legacy `.doc`,
undecodable bytes, a doubtful column layout) the entry is a stub; there is no OCR.
Source: REPO `.claude/rules/documents.md`; REPO `src/CLAUDE.md`; REPO `CLAUDE.md` Hard rule 1.

**R41. Stubs.** A known instrument that is not public, is out by type, or whose host refuses an honest fetch is a stub:
a seed entry with `stub: true`, a `stub_reason` that names what would lift it, and a non-empty `issuing_body`; no
document file. No unofficial copy stands in. The hosts the research met refusing: `govt.westlaw.com` (California Title 5
CCR, 403), `www.cde.ca.gov` (bot challenge on the second request), `iar.iga.in.gov` (a 735-byte script shell),
`nrsweb.org` and `lincs.ed.gov` (403), `www.careeronestop.org` (403). Blank forms, a legacy `.doc` and a scanned PDF are
stubs.
Source: Note 02 §3.1, §4; C1 `docs/spec.md` Corpus rules 6; REPO `_meta/CLAUDE.md` (Stub); REPO
`.claude/rules/documents.md`.

**R42. Check the bytes.** An HTTP 200 is not proof. The ingester refuses bytes that do not print the cited instrument
(its title or number), since firewall pages, soft 404s, redirects to a bot challenge and script shells all answer 200.
Source: C1 `docs/spec.md` Corpus rules 10; Note 02 §3.1 (CDE, IAC); Note 09 §3.

**R43. Provenance and currency.** Every document carries its source URL, fetch date, content hash and, where the source
gives one, an effective date. Only what is in force is held; a replaced instrument is removed with its document in the
same PR, and git history is the record. A 404 is not a withdrawal: before a document is removed or a source declared gone,
read the listing of record and the number, and check that a replacement says what it replaces (the last clause is a
proposal in corpus 1's playbook, not yet a rule there).
Source: C1 `docs/spec.md` Corpus rules 7 and 8; C1 playbook §5; REPO `_meta/CLAUDE.md` (In force only).

## 6. Hard rules carried from corpus 1

**R44. No permanent retrieval test set (D9).** `docs/research/05` stays a scoping aid. No question list, no expected
documents, no baseline and no `_meta/eval/` folder is added without the owner's explicit yes. A search measurement made
to decide something is a one-off kept outside the repo. Corpus 1's `src/eval_questions.py` and its gate step are not
copied.
Source: D9; REPO `CLAUDE.md` Hard rule 10; REPO `docs/CLAUDE.md`; REPO `_meta/CLAUDE.md` (No `eval/`).

**R45. Seed list before any document fetch; the owner's merge is the approval.** A fetch is made only for an address a
proposed seed list names; an agent may fetch what its proposed seed list names, through the fetcher (R37), and the
owner's merge approves the list and the documents together. Nothing enters by crawling, and "just checking" an address
no seed list names is a fetch that is not allowed. An address that no fetched page prints is not requested: node and
file addresses are copied from a page the Fetcher returned, never built from a pattern or from memory. Every official
index row ends as an entry, a stub or a `left_out:` item with the reason. The one fetch made before any seed list was
the portal's home page and the four pilot plan pages, approved by Ruling G7 (the record is Note 11).
Source: Ruling Approval (all state corpora, 2026-12-14); Ruling G7; C1 playbook §1, §3. Replaces REPO `CLAUDE.md` Hard
rule 2 and `_meta/CLAUDE.md` ("the owner approves the seed list before any fetch").

**R46. Fetching.** Only through `src/ingest.py` `make_fetcher` (R37). No drift run (`corpus-detect-changes`) from a build
or review task. No API endpoints.
Source: REPO `CLAUDE.md` Hard rules 7 and 9; C1 playbook §4.

**R47. Pins are the owner's.** The toolkit pin, the embeddings model pin and any crosswalk the spec adds. A state PR does
not move a pin. `_meta/ligature-clearances.yml` is not edited to make a gate pass; it starts with no clearances.
Source: REPO `CLAUDE.md` Hard rule 11; C1 playbook §9.

**R48. Names and personal details.** Names in mirrored records are public record and are committed as published. The
repo is public: no personal details, local user names or home paths, secrets, or content from private repos appear in any
file, commit, issue or PR. The reader is "a policy analyst in HECC/CCWD". The authorizing-representative node holds a
named person: G5.
Source: REPO `CLAUDE.md` Hard rules 6 and 13; Note 07 §4 (last paragraph).

**R49. Gates and PRs.** `scripts/gates.sh` is the gate and its output is reported as printed, failures included. Test
first, and a check must be able to fail (a test proves it). A PR holds one state or several, capped at five
states: one commit per state, then a final commit that regenerates the generated files (`scripts/regen.sh`). It is off
`main`, rebased and never merged with `main`. The owner merges, and the merge is the approval (R45).
Source: Ruling PR (all state corpora, 2026-12-14); REPO `CLAUDE.md` Hard rule 4; REPO `src/CLAUDE.md`.

## 7. Pilot

### 7.1 The four states

What the research recorded (no seed list is proposed here). Plan period and type are the portal badge on the newest
plan in the portal's map.

| State | Title II agency (Note 06) | Newest plan | What fetched, what did not (Note 02) |
|---|---|---|---|
| Oregon | HECC, Office of Community Colleges and Workforce Development | PYs 2026-2027 (Mod), Combined | Everything tried fetched; OARD serves curl a firewall page, so the toolkit Fetcher is the route. HSE runs in two agencies: CCWD (adults) and ODE (GED Option, 16-17). Which of two postings of the ABS manual (PDF on one path, DOCX on another) is the edition of record: UNVERIFIED |
| Washington | State Board for Community and Technical Colleges | PYs 2026-2027 (Mod), Combined | WAC 131-48 on `lawfilesext.leg.wa.gov` and the BEdA handbook fetched. `app.leg.wa.gov` has `Disallow: /` (corpus 1's finding). RCW not opened. Also a corpus 1 pilot state |
| Massachusetts | Department of Elementary and Secondary Education | **PYs 2024-2027 only**, Combined | ACLS and HSE pages fetched. Statute and regulation UNVERIFIED (not located; no 603 CMR HSE regulation found, snippet only). Adult Diploma Program: snippet only |
| Indiana | Department of Workforce Development | PYs 2026-2027 (Mod), Unified | DWD pages and Policy 2019-01 Change 8 fetched. IC 22-4.1-18 and 22-4.1-20 linked, not opened. `iar.iga.in.gov` is a script shell |

Source: Note 00 (Suggested pilot); Note 06 table; Note 02 §2, §3.

**R50. Known risks, each handled by a stub or a ruling, never a workaround.**
1. **Indiana's administrative code** (511 IAC article 11) is a script shell: its rules are stubs with a true reason.
   Corpus 1 held 29 Indiana Code sections from `iga.in.gov` and stubbed the code of rules for the same reason
   (corpus 1 issue #121, Indiana), so Indiana's statutes are likely to fetch; the HSE rule itself is DWD Policy 2019-01.
2. **Massachusetts has no 2026 modification in the portal's map** (settled by Ruling G9: hold the 2024-2027 plan, R22)
   and no statute or rule located (UNVERIFIED).
3. **Washington pasted the Plan Guide's prompts into its Perkins answers** in corpus 1; its Title II answers may too (G6).
4. **Two issuers in a state** (Oregon: CCWD and ODE) make `issuing_body` load-bearing (R28 item 4) and put ODE's GED
   Option instruments in scope (R8, Ruling G1).
5. **Scope creep in the sub-statutory layer.** Without a firm inclusion test the seed lists balloon, and a "done" line
   can pass with classes missing (corpus 1 issue #121).
6. **Plan text is uneven**: four jurisdictions' AEFLA nodes hold no plan answer (Note 06 bottom line 1; not pilot
   states), and Oregon's 2026 text is stale in places (R22).
Source: Note 00 (Five biggest risks); Note 02 §3.2, §4; Note 06; Note 07 §3; Note 09 §3; C1 issue #121 (read).

### 7.2 What "done" means for a state

**R51. Done-check (adopted, all state corpora, Ruling Done, 2026-12-14).** The owner's wording: a state is done when the
gate passes, each document kind is held or has a stated reason, every stub names what would lift it, the closing note
lists the stubs, and the owner closes the ticket. This corpus's expansion of it, adapted from corpus 1's playbook, is:
A state is done when:
1. `env -u PYTHONPATH scripts/gates.sh` prints `ALL GATES PASSED` on the clean tree; and
2. for each of five classes the seed file holds a document or says why none is held (a stub, or a `left_out:` item
   naming the instrument and the reason): (a) the Title II plan items; (b) adult education and HSE statutes;
   (c) rules; (d) agency policy, manuals and other sub-statutory documents; (e) the Title II grant competition; and
3. every stub is a blank form or template (out by type), or has a true reason that names what would lift it (a host to
   ask about, a reader gap with its issue number, an owner decision); and
4. the state's ticket closes with a list of each stub and its reason; and
5. a ticket with an owner decision outstanding stays open. The owner closes the ticket, not the PR.
Classes (a) to (d) adapt the three that note 09 §3 names (plan sections; HSE statute and rule; policy or manual), split as corpus 1's four things, with (b) widened to adult education statutes by R6; class (e) is added here because of D4.
The pilot as a whole is done when each pilot state is done, `coverage` reports the stubbed share of each state, and the
server is live (R54). Corpus 1's third condition, its test questions, does not apply (R44).
Source: Ruling Done (2026-12-14); Note 09 §3 (first row); C1 playbook "Done"; C1 `docs/spec.md` Done (pilot).

## 8. Serving

**R52. Its own endpoint.** The corpus is served from its own endpoint, not from the Oregon gateway, because it spans
states. Hostname and path are the spec's.
Source: REPO `CLAUDE.md` Boundaries (Serving). Corpus 1's spec says its server is added to corpus-gateway after its pilot;
this corpus does not follow that.

**R53. Index built in the image, toolkit v1.41.0.** The search index is built inside the image build, not by hand and not
mounted, on the pinned CPU model, by the toolkit's convention at v1.41.0. Corpus 1 uses the static model
`minishlab/potion-retrieval-32M` (model2vec) at the commit `_meta/corpus.yml` names, checked against
`_meta/semantic-model.manifest.json`; the final image takes only the built folder. v1.41.0 was the newest toolkit tag on
2026-12-13. The model and its revision are the owner's pin (R47); this corpus starts from corpus 1's values (proposal).
Source: REPO `CLAUDE.md` Boundaries; C1 `docs/spec.md` Architecture (Search index); C1 `_meta/corpus.yml`; C1
`requirements.txt`; Note 09 §1, §4 Q5.

**R54. Tools.** The toolkit's four tools with no new tool: `search` (hybrid keyword and semantic, filtered by state, tag
and document type), `get_document`, `compare` and `coverage` (stubs counted separately). The server returns text and the
agent reasons; there are no coded per-state answers. Search, filters, `compare` and `coverage` are toolkit features: a
change to them is a toolkit change.
Source: C1 `docs/spec.md` Tools; REPO `src/CLAUDE.md` (last bullet).

## 9. Shared code (D1)

**R55. Copy for the pilot, ticket the move.** Corpus 1's readers are copied here for the pilot, unchanged, with their
tests; the framework files around them are copied and adapted, each change listed (Ruling G11). No toolkit release is
needed to start. Each copied file keeps its tests, carries a header naming the corpus 1 commit it came from, and brings
the matching paragraph of corpus 1's `src/CLAUDE.md` (the reader's contract: what it refuses, what it writes that is not
literal page bytes). A copied reader's behaviour is not changed here; a defect found here goes to corpus 1 as an issue.
Word and Excel files are read by the toolkit (`corpus_toolkit.docx_to_text`, `xlsx_to_text`) and are not copied.
Source: D1; Ruling G11; REPO `CLAUDE.md` Hard rule 3; REPO `src/CLAUDE.md`.

**R56. Files to copy.** (Since 2026-12-23 the format readers and their tests are the toolkit's, R58; `src/COPIED.md` is the current record.) Corpus 1 `src/` at `a4bc969`, line counts measured on that commit. Note 09 was written at
`948e7eb`; the header names the commit current on the day of the copy.

| File | Lines | What it is | Note |
|---|---|---|---|
| `src/html_reader.py` | 431 | The HTML tree reader | Note 09 §3 |
| `src/dol_portal.py` | 441 | DOL portal reader (`portal_blocks_to_text` reads the answer element and leaves out the prompt) | Note 09 §3. Its docstring says Perkins; it reads `plan_guide_prompts.txt` only if the file exists, so that file is not copied |
| `src/ingest_common.py` | 176 | PDF reading, dates, identity text | Note 09 §3. Carries a `RESTORED_SNAPSHOTS` table keyed to corpus 1 ids; how the copy handles it is the spec's (Ruling G11) |
| `src/pdf_pages.py` | 580 | Pages `pdftotext -layout` cannot read in order | Note 09 §3. Imports `perkins_pdf`, so that file is copied too (Ruling G11) |
| `src/pdf_ligatures.py` | 346 | Ligature-glyph check for PDFs | Note 09 §3 |
| `src/perkins_pdf.py` | 234 | PDF helpers (`pdftohtml_xml`, `cut_between`, `cut_lines`) | Not in note 09's list; imported by `pdf_pages.py` and `states/__init__.py`; copied unchanged (Ruling G11) |
| `src/states/oregon.py` | 260 | Oregon ORS and OAR readers, identity checks, dates | Note 09 §3; becomes this corpus's Oregon hooks |

Tests and fixtures: those the copied files need (`tests/test_html_reader.py`, `tests/test_dol_portal.py`,
`tests/test_pdf_*.py`, `tests/pdfsynth.py`, `tests/conftest.py`, `tests/fixtures/pdf-pages/` as needed,
`tests/fixtures/oregon/`). Not copied: the Perkins crosswalk and its check, `plan_guide_prompts.txt`,
`src/eval_questions.py` and every other state's module. The ingest framework (`src/ingest.py`, `src/states/__init__.py`,
`src/check_seed_list.py`, the three `build_*.py` files, `scripts/`, CI) is not a reader: by Ruling G11 it is copied and
adapted to this domain, and each change is listed in the spec (section "Shared code").
Source: Note 09 §3, §2; C1 `src` (read); Ruling G11 (2026-12-14).

**R57. New code stays in this corpus's state hooks, test first.** Per-source cleanup lives in `src/states/<state>.py`,
one function per source format, each with a test built from a real snapshot. Corpus 1's check that treats the portal's
"Narrative not saved yet." as an empty answer is in its Washington module, not in a shared reader, so the copy does not
carry it; Title II needs the same check here (Note 07 §4 names it as a shared behaviour). It is new code in this
corpus's state hooks, not an edit to a copied reader (Ruling G11). Whether `portal_blocks_to_text` reads Title II nodes
(tables in the certification and assurance nodes, the plan-modification label) is proven by a fixture from a real
snapshot before any Title II document is written.
Source: REPO `src/CLAUDE.md`; Note 07 §4; C1 `src/states/washington.py` (read); Ruling G11.

**R58. Ticket text for the later move** (filed 2026-12-22 as corpus-toolkit#267, narrowed by the owner to the PDF and HTML format readers; done here 2026-12-23). Title: "Move the shared source readers into corpus-toolkit".

> **What is wrong.** The readers that fetch-and-read HTML, DOL portal pages and PDFs live in
> `OregonAI/states-career-technical-education` `src/` and, since the pilot of `OregonAI/states-adult-education`, as a
> copy there: `html_reader.py`, `dol_portal.py`, `ingest_common.py` (PDF reading), `pdf_pages.py`, `pdf_ligatures.py`,
> `perkins_pdf.py` (its PDF helpers) and the Oregon ORS and OAR readers in `states/oregon.py`. Two copies of reader code
> will diverge: a fix in one corpus does not reach the other.
>
> **How it was found.** Owner decision 1 of 2026-12-13 chose to copy for the pilot and to ticket the move
> (`docs/requirements.md`, section 9). Each copy carries a header naming the corpus 1 commit it came from.
>
> **What it breaks.** A reader defect found in one corpus (corpus 1 issues #100, #108 and #116 are the pattern) is fixed
> once there and stays open in the copy until someone remembers.
>
> **What would fix it.** Move the files, with their tests and fixtures, into `corpus-toolkit`; release; both corpora move
> their pin in a PR of their own and delete their copies in the same PR. Keep each reader's contract text (the
> paragraph of corpus 1's `src/CLAUDE.md`) with the code.
>
> **Trigger.** The first of: a reader defect fixed in either copy; the third corpus (`states-*` corpus 3 onward) needing a
> reader; or the end of the pilot.

Source: D1; REPO `CLAUDE.md` Hard rule 3 and "Found a defect?" (an issue states what is wrong, how found, what it breaks,
what would fix it, and its trigger); C1 playbook §6.

## 10. Keeping current

**R59. Not decided.** Corpus 1 runs a monthly drift run over every document and each state's watch pages, and an annual
re-fetch of plans in the spring revision cycle, whether or not a page changed. This corpus's rule is the spec's. Until
then no drift run is made (R46).
Source: C1 `docs/spec.md` Keeping current; REPO `CLAUDE.md` Hard rule 9; Open question 5.

## 11. Boundary register: text to post to OregonAI/.github#11 (not posted)

Owner decision 8 approved the seven rows proposed in note 08 for #11, "open to revision when the pilot finds a problem".
The text below is note 08's own, copied as written (the bold row headings are the items of note 08's "Rows to add" list; the section numbers in the first column are note 08's, and its
"Corpus numbering" is that of `OregonAI/.github#4`). The only line that is not note 08's is the first, and the last line
under row 7.

> Proposed rows for the cross-corpus boundary register, from `states-adult-education` (corpus 2) research note 08, approved by the owner 2026-12-13 (decision 8), open to revision when the pilot finds a problem.
>
> **1. Title II items in the common plan elements (1.2) and shared plan sections (1.3).**
>
> | # | Proposal | Test | Example in corpus 2 | Example elsewhere |
> |---|---|---|---|---|
> | 1.2 | Title II items in the common elements go to 2 | The item's prompt is about title II funds only | III.b.5.B.i and .ii (Oregon nodes 600191, 600476, F) | III.b.5.A (Title I funding) → none |
> | 1.3 | Shared sections that mention Title II go nowhere | The item serves all core programs (strategy, State Board, one-stop, data systems) | — | Oregon node 612161 (State Board coordination of title I with title II, F) → none |
>
> **2. IELCE (2.2) and braided career pathways instruments (2.3).**
>
> | # | Proposal | Test | Example in corpus 2 | Example elsewhere |
> |---|---|---|---|---|
> | 2.2 | IELCE is always corpus 2 | Sec. 243 is AEFLA only | Plan item d (F) | — |
> | 2.3 | Braided instruments go to the issuing program's corpus, and the other refers | Who issues it and under which authority it is made | — | Oregon's state "Career Pathways grants", which ask recipients "to partner with Title II Adult Basic Skills and Perkins-funded CTE program providers" (plan item b, F). Issuer and authority not checked: UNVERIFIED which corpus |
>
> **3. Whole-chapter documents spanning corpora (3.1).**
>
> | # | Proposal | Test | Example |
> |---|---|---|---|
> | 3.1 | When a corpus holds a whole chapter because the source serves it as one page, the sections it records as out of scope may be held by the owning corpus as slices | The slice is cut from the same official page and records the other corpus's document id | ORS 344.760-344.770 (Adult Literacy Act) sit inside corpus 1's `or-ors-344`, recorded there as "adult literacy; corpus 2" (corpus 1 `_meta/sources/oregon.yml`). Corpus 2 holds them as a slice |
>
> This bends "one document lives in exactly one corpus" (OregonAI/.github#4). The owner must decide whether the whole chapter counts as one document (so corpus 2 only refers) or the sections count as instruments (so corpus 2 may hold a slice). Recommended: the slice, because `compare` and `coverage` see one corpus only (corpus 1 spec, Corpus rules 3).
>
> **4. Education of adults in custody (4.2).**
>
> | # | Proposal | Test | Example in corpus 2 | Example in corpus 3 |
> |---|---|---|---|---|
> | 4.2 | Statutes on education of adults in custody go to 2 | The subject is education services to people in custody, the sec. 225 topic | ORS 341.317, 341.441 (F) | Alternative: 341.317 is a CCSF reimbursement rule → 3. Owner decision |
>
> **5. HSE fees and state-paid testing (6.1).**
>
> | # | Proposal | Test | Example |
> |---|---|---|---|
> | 6.1 | HSE test fees, fee waivers and state-paid testing go to 2 | The rule sets or waives the HSE fee | OAR 589-007-0500 (F); ORS 350.175(3) hardship waiver (F); Massachusetts covering residents' GED and HiSET costs (S, press release title) |
>
> **6. HSE rules for 16-17 year olds (7.1) and adult diploma programs (7.2).**
>
> | # | Proposal | Test | Example |
> |---|---|---|---|
> | 7.1 | HSE testing rules for 16-17 year olds go to 2, whichever agency issues them | Subject is HSE eligibility | ORS 350.176 (F); ODE GED Option Program instruments (rule not found, UNVERIFIED) |
> | 7.2 | Adult high school diploma programs go to 2 | A diploma program for adults or out-of-school youth | OAR 589-007-0600 and the AHSD manual (F) |
>
> **7. Oregon ORS/OAR already in ERF: hold again with ERF ids, or refer (04 §6).**
>
> Resolved by the owner (decision 2, 2026-12-13): hold again with `erf_id`, as corpus 1 does.

Notes for the owner before posting. Row 7's last line is the owner's decision 2, not note 08's text. Rows 4 and 6 are
where decision 5's wording differed from the approved row; the owner ruled on 2026-12-14 that the rows stand (G1, G2,
section 12.1). Row 3.1 and row 7 go against the adopted first row
of the register, "Others refer to it, never copy it" (G12). Source: D8; Note 08 §1.2, §1.3, §2.2, §2.3, §3.1, §4.2,
§6.1, §7.1, §7.2 and its "Rows to add to OregonAI/.github#11"; D2.

## 12. Conflicts and gaps for the owner

Each item gives the note section, both readings, and what turns on it. The six settled items are kept as the record.

### 12.1 Settled (rulings of 2026-12-14)

Each item keeps the question as it stood on 2026-12-13, under the ruling. The requirement it governed now states the rule.

**G1. The GED Option for 16-17 year olds: decision 5 against an approved row.**
- **Ruling 2026-12-14: the approved boundary row stands; HSE rules for 16-17 year olds are in by subject, whichever agency issues them. This replaces the wording of decision 5. Reading B. Now R8.**
- The question as it stood (2026-12-13):
  - D5 says "in only where the adult education agency runs it".
  - Approved row 7.1 (Note 08 §7.1, one of the seven in D8) says rules for 16-17 year olds go to corpus 2 "whichever
    agency issues them", test "Subject is HSE eligibility".
  - Oregon is the case: ORS 350.176 and OAR 589-007-0400 are CCWD's and are in under both readings. ODE runs the "GED
    Option Program" (Note 04 §0 point 4; Note 08 §7.1), and its rule was not found (UNVERIFIED).
  - Reading A (D5 as worded): ODE's GED Option instruments are out in Oregon. Reading B (row 7.1): they are in.
  - Turns on: whether ODE's GED pages and rule enter the Oregon seed list, and the same question in any state where the
    K-12 agency runs the youth route.

**G2. Corrections: decision 5 against an approved row.**
- **Ruling 2026-12-14: the approved boundary row stands; statutes on the education of adults in custody are in by subject. This replaces the wording of decision 5. Reading B. Now R9.**
- The question as it stood (2026-12-13):
  - D5 says "in only where they name adult education"; the test is the statute's words.
  - Approved row 4.2 (Note 08 §4.2) says statutes on education of adults in custody go to corpus 2; the test is the
    subject. Its own alternative is corpus 3, because ORS 341.317 is a Community College Support Fund reimbursement rule
    (Note 04 §1).
  - Whether ORS 341.317 or 341.441 names adult education is not recorded in the notes (Note 04 read the heading of 341.441
    only): UNVERIFIED. The words can be read only after a fetch, and a fetch needs an approved seed entry.
  - Reading A (D5): in only if the text names adult education; the proposal goes to the owner as a candidate and ends as an
    entry or a `left_out:` item once read. Reading B (row 4.2): in by subject.

**G7. Plan nodes of Washington, Massachusetts and Indiana are not known.**
- **Ruling 2026-12-14: first fetch approved (the portal's home page and the plan page of each pilot state, through the fetcher, read only to list plan items for the seed lists; no plan text ingested before a seed list is approved). Done 2026-12-14: the record is `research/11-portal-plan-pages.md`. Now R45.**
- The question as it stood (2026-12-13): Note 06 recorded only each state's
  representative node (Oregon's item nodes are all listed in Note 07 §2). Note 06's node ids come from an offset that was
  read from Oregon's two plan pages; it was checked on the representative node only. R45 forbids building an address from
  a pattern. So the seed list for the other three states cannot name their item nodes, nor confirm that III.b.5.B.i and .ii
  exist as separate nodes in each, without first fetching the portal's home page and each plan page. That is a fetch before
  approval. The owner can approve those pages as the first fetch (Open question 1).

**G9. Which plan edition for Massachusetts.**
- **Ruling 2026-12-14: hold the newest plan the portal shows for each state, record the plan cycle on each document, re-fetch when a modification appears. Reading A. Now R22 and R28 item 2.**
- The question as it stood (2026-12-13): Note 06 bottom line 3: 18 jurisdictions show only a 2024 plan; whether a 2026
  modification was filed, is pending, or is not yet in the map is UNVERIFIED. Massachusetts is one of the pilot states.
  Reading A: hold the newest plan in the portal (2024-2027) and re-fetch when a modification appears. Reading B: hold
  only 2026 modifications and make Massachusetts's plan items a stub, with the reason, until one is filed.

**G10. Access: "unchanged" against what the repo says.**
- **Ruling 2026-12-14: same as corpus 1. Robots.txt is set aside for this pilot; the fetcher's identity and rate limit apply; refusals and content signals are honoured. Reading A. Now R37.**
- The question as it stood (2026-12-13): D7 says corpus 1's rule carries over unchanged. Corpus 1's rule
  (C1 `docs/spec.md` Corpus rules 9) has three parts: the Fetcher's User-Agent, rate limit and curl transport; robots.txt
  "set aside for the pilot"; content signals honoured. REPO `CLAUDE.md` Hard rule 7 and `src/CLAUDE.md` state only the first
  part. Corpus 1's robots exception was "for the pilot" and its open item says "whether robots handling changes after the
  pilot" (C1 spec Open). Washington's `app.leg.wa.gov` has `Disallow: /` (corpus 1). The research did not read robots.txt or
  terms for its sample hosts, nor the portal's or OCTAE's terms of use (Note 01 Gaps; Note 02 Gaps; Note 06 Gaps).
  Reading A: all three parts carry over, so robots is set aside for this corpus's pilot as well. Reading B: only the part
  `CLAUDE.md` states carries over, and robots.txt is honoured.

**G11. Shared code: what decision 1 covers.**
- **Ruling 2026-12-14: readers are copied unchanged with their tests. The framework files around them (seed-list check, gate script, ingest flow) are copied and adapted to this domain, each change listed. The toolkit move stays ticketed. Reading A for the framework files (items 2 and 3). Now R55 to R57; the list of changes is in the spec.**
- The question as it stood (2026-12-13): D1 says "readers". Four things the notes do not settle:
  1. Note 09 §2 says corpus 1's PDF logic for Perkins "does not carry over", but `pdf_pages.py` and `states/__init__.py`
     import `perkins_pdf` (R56), so `perkins_pdf.py` must be copied, unchanged.
  2. `ingest_common.py` carries a table of restored snapshots keyed to corpus 1 ids, and `check_seed_list.py` requires a
     `level-*` tag on every non-watch entry (and all levels on a `perkins_plan`). This corpus has no levels (R30). Copied
     unchanged, the check fails every entry; adapting it is a change of behaviour that `src/CLAUDE.md` forbids for readers.
     Reading A: these files are framework, not readers, and are adapted. Reading B: the corpus adds a level tag to satisfy
     the check, or the toolkit move comes first.
  3. The framework files (R56) are not readers, and `scripts/gates.sh` there runs a crosswalk check and an analyst-question
     check that this corpus must not carry (R44).
  4. "Narrative not saved yet." handling is in corpus 1's Washington module, not a shared reader (R57).

### 12.2 Still open

Each is answered by a proposal in the spec's Open table (`spec.md`, "Open"), which the owner rules on in one pass.

**G3. Sub-statutory classes that decision 6 does not settle.**
- D6: IET toolkits "only where the state requires their use". Approved row 2.1 (adopted in Reg #11; Note 08 §2.1) uses
  Oregon's IET Toolkit as the corpus 2 example without saying it is required. Note 03 §3 lists IET toolkits under
  `procedure` with no condition. Note 04 §4 says the toolkit is "published by the ABS team for Title II providers"; no
  note shows that Oregon requires it (UNVERIFIED). Note 04 §7 Q2 asked whether the toolkit and the standards handbooks
  are instruction material.
- Reading A: the Oregon toolkit is in, as a manual. Reading B: it is out until a manual or the plan is shown to require
  it.
- Also not named by D6, found on Oregon's resources page (Note 04 §4): the manual's change list, the data quality
  checklist, the IET FAQ and the "IETs in Oregon 2026" brief, "IETs offered by college" (a list), the budget timeline
  (XLSX, calendar-like), financial report forms, and the AHSD appendices A to K (some may be forms). The owner rules
  these class by class, or accepts a default of "left_out with the reason" for any class not named in R10.

**G4. Plan unit: what "forms merged" covers.** D3: "one document per Title II plan item, forms merged".
- Note 07 §2 lists 15 nodes. Its bottom line 2 calls five of them form-like: certifications, assurances, authorizing
  representative, GEPA 427 and performance indicators. Its option B puts the first four in one group and the performance
  indicators in a separate group; its recommendation (§4) merges "the form-like nodes (B's group 7)", which is the four.
  The "Compliance can be found on ..." pointer (about 25 words) is in neither list. Note 07 §5 Q3 (hold the performance
  table as a document or as fields) was never answered, and D3 does not answer it.
- Reading A: four forms merged; performance indicators and the pointer are each their own document (11 per state).
  Reading B: performance indicators merged too (all five); the pointer own document or merged (10 or 11). Reading C: the
  pointer and indicators are merged with the forms and a state's cross-reference is not a document.
- Also: Note 07 counts "about 14" documents; its table has 15 nodes; 9 narrative plus the merged forms is 10 before
  the two open items.

**G5. The authorizing representative's name.** Note 07 §4 suggests the corpus "needs the agency, not the person" and
leaves it to the owner. REPO `CLAUDE.md` Hard rule 6 says names in mirrored records are public record and are committed
as published; R40 says the full text is verbatim. Reading A: the merged forms document keeps the node whole, with the
name as published. Reading B: the node is left out of the verbatim text (the document would then not be complete and
the omission would be declared in `conversion_notes`). The rules point to A.

**G6. Plan prompts pasted into a state's answer.** Note 07 §4 says to take the answer element and leave out the federal
prompt. REPO `.claude/rules/documents.md` leaves the federal prompt out "unless the spec says otherwise". Corpus 1 had
to remove prompts that states pasted into their own answers (Washington did, C1 `src/states/washington.py`; `dol_portal`'s
`OverlapPrompt` does it for Perkins prompts only). Nobody has measured pasted prompts in Title II answers. Reading A:
the answer is mirrored whole (`portal_blocks_to_text` keeps every word) and the pilot measures what is pasted. Reading B:
a Title II prompt-removal rule is written first, as corpus 1 did, which means new code and a list of the Title II prompts.
Hard rule 1 (source or stop) favours A until measured.

**G8. Grant competitions: name, unit, and "in force".**
- D4 says "held, as their own type" and does not name the type; Note 03 §3 proposes `grant_guidance` and asked whether
  `procedure` would do; the decision picked a separate type.
- Unit: Note 03 §3 lists "NOFO/RFA, rubric, continuation application"; the unit (one file per published document?) is
  not set. Blank application forms are stubs (R11).
- "In force only" (C1 spec Corpus rules 8; REPO `_meta/CLAUDE.md`) against a time-limited competition: Oregon's runs
  2022-2027 and the NOFO was not located in the research (Note 04 §4; UNVERIFIED whether still posted).
- Reading A: the competition that governs the current grant period is in force until the period ends, open or not.
  Reading B: only a competition open for applications is in force.

**G12. Register wording.** The adopted first row of Reg #11 says any instrument lives "where its own focus is" and that
"others refer to it, never copy it". Owner decisions 2 and 8 (row 3.1 slice; row 7 hold ORS/OAR again with `erf_id`)
copy. Corpus 1 already does this for ERF. The register needs an exception line or the first row needs rewording. Reading
A: the rows 3.1 and 7 are exceptions to row 1, stated as such in the post. Reading B: row 1 is reworded.

**G13. Proposals in note 08 that are not among the seven approved rows.** D8 approved seven rows. Not approved: 1.4, 2.4, 4.1, 4.3,
4.4, 5.1, 5.2, 5.3, 6.2, 6.3, 7.3, 8.2, 8.4, 8.5 (8.1 is adopted in #4; 8.3 is covered by D5). R15, R16, R17 and R18 rely on
adopted rows, decisions or corpus 1's practice and not on these. R17 (test content and vendor pages out) rests on the
legal-risk rating in Note 02 §5 and Note 08 §8.5, not on a decision. Until the owner rules, no pilot seed entry relies on
an unapproved row: where an instrument turns on one (for example general K-12 credit rules cited on ODE's GED page, row
5.3, or general college funding formulas, row 4.1), the instrument is a `left_out:` item that names the row.

## 13. Open questions for the owner

1. **First fetch.** Settled 2026-12-14 (Ruling G7): approved and made; see `research/11-portal-plan-pages.md`.
2. **States after the pilot.** All 57 jurisdictions in the portal (outlying areas included), or the 50 states, DC and
   Puerto Rico as corpus 1 does? (Corpus 1 left the outlying areas out; the portal's map lists 57 and HiSET's list holds
   jurisdictions that are not in it.)
3. **Out by type, not decided here.** Confirm R17 and R18 (test content and vendor pages; applications, provider files and
   monitoring records) as out (G13).
4. **Rulings** on G3, G4, G5, G6, G8, G12 and G13 (G1, G2, G7, G9, G10 and G11 were ruled on 2026-12-14).
5. **Keeping current.** (Still open.) A monthly drift run and an annual plan re-fetch as in corpus 1, or something else (R59)?
6. **Pins.** Toolkit v1.41.0 (the newest tag on 2026-12-13) and corpus 1's embeddings model and revision (R53).
   Licence for content and tooling, and when the repo is created on GitHub, are the owner's; corpus 1 uses CC0-1.0 for
   content and MIT for tooling.
7. **federal-reference.** File a ticket for 34 CFR part 463 and WIOA Title II as codified (R35)? Before the pilot's
   documents link to them, or after?
8. **Executive orders.** The repo frame has no folder for them and none was found. Declare the type only if the spec finds
   one (R19)?
9. **Where the extra facts live** (plan cycle and type, repost label, issuing agency): spec decision (R28).
10. **Done-check.** Settled 2026-12-14 (Ruling Done): adopted for all state corpora; R51 is no longer a proposal.

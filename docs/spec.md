# Spec: states-adult-education pilot

Status: APPROVED by the owner on 2026-12-14, with every proposal in the Open table accepted as written. Written 2026-12-14. It follows corpus 1's spec
(`OregonAI/states-career-technical-education`, `docs/spec.md`) and rests on `requirements.md` (R numbers), the owner's
decisions and rulings (`research/10-owner-decisions.md`: D1 to D9 of 2026-12-13; the rulings of 2026-12-14, cited as
"Ruling G1" and so on, and "Ruling PR", "Ruling Approval", "Ruling Done" for the three all-corpora rulings) and the
research notes (`research/NN`). Every statement names its source in brackets. Where the owner has not ruled, the spec
states a PROPOSAL, marks it "Accepted by the owner, 2026-12-14", and lists it in one table at the top of "Open".

No code, seed list, config or document exists. The only source fetched so far is the first fetch of 2026-12-14
(`research/11-portal-plan-pages.md`).

## Purpose

An MCP server over the full text of how states govern adult education and high school equivalency (HSE), including the
Title II (Adult Education and Family Literacy Act, AEFLA) sections of their WIOA state plans, so that an AI agent can
compare how states handle the same problem. A research tool, not a product. [R1]

It is corpus 2 of the postsecondary policy corpora (OregonAI/.github#4 and #6). Like corpus 1, it must need a new repo
of content and no new shared code, except the recorded copy of corpus 1's readers (D1). [R1; R55]

## User

A policy analyst in Oregon's Higher Education Coordinating Commission (HECC), Office of Community Colleges and Workforce
Development (CCWD), working through an AI agent. They need passages with citations they can open at the official source.
No staff were consulted; the questions the corpus must answer are inferred from public evidence in `research/05`, a
scoping aid and not a test set (D9). [R2; R44]

## Scope

**States.** The files in `_meta/sources/`, one per state, named for the state. The pilot is Oregon, Washington,
Massachusetts and Indiana (D, "Pilot"). The pilot differs on who runs Title II: Oregon's is a postsecondary agency (HECC
CCWD), Washington's a college system (SBCTC), Massachusetts's a K-12 agency (DESE), Indiana's a workforce agency (DWD).
[R4; requirements §7.1 table; Note 06; Note 00]

**Inclusion test** (to be written into `_meta/domain.yml`, text below). An instrument is in when both hold:
1. **Obligated party:** a state-level body acting for adult education or HSE, or a provider bound by a state instrument.
2. **Subject:** adult education and literacy, English language instruction for adults, integrated education and
   training (IET), HSE, or adult high school diplomas (R5 to R10); or a Title II item of a state's WIOA plan (R5).

A provision that applies to all programs goes to the corpus that owns its subject (boundary register, #11). A provision
counts for the subject when it uses a term in the maintained list in `_meta/domain.yml` (text below). [R31; Note 09 §2]

**In** (each is a requirement; the ruling or decision that settles the edge is named):
- the Title II sections of each held state's plan, including III.b.5.B.i and III.b.5.B.ii [D3; R5];
- state statutes and rules on adult education and literacy, the Title II eligible agency's governance and funding of it,
  IET and English language instruction for adults, in force [R6];
- HSE (approved tests, certificate issuance, fees and waivers, age and eligibility) and adult high school diplomas, as
  law, rule, numbered agency policy or program manual [D5; R7];
- HSE rules for 16-17 year olds, by subject, whichever agency issues them [Ruling G1; R8];
- statutes on the education of adults in custody, by subject [Ruling G2; R9];
- manuals, assessment policies, data manuals and standards handbooks an agency issues for its adult education program;
  IET toolkits only where the state requires their use; numbered agency policies with binding effect [D6; R10];
- grant competition documents, as their own type [D4; R12].

**Out:**
- calendars and provider lists; the National Career Readiness Certificate; blank forms and templates (stubs) [D5; D6;
  R11; R14];
- federal law (WIOA Title II, 34 CFR parts 463 and 462), which lives in federal-reference [R15];
- WIOA Title I, eligible training provider lists, one-stop operation, and the shared plan sections that only mention
  Title II (Oregon's node 612161) [R16; Note 08 §1.3];
- HSE and assessment test content and the vendors' state policy pages: PROPOSED (Open, question 3) [R17];
- bills not yet enacted, instruments of individual colleges and school districts, grant applications, provider files and
  monitoring records: PROPOSED (Open, question 3); interagency agreements and memoranda are stubs [R18].

## Document types and content folders

**Final set.** Six types in six content folders, one folder per state inside each (`statutes/oregon/`). This is the
provisional six of the repo frame, unchanged: the research found no executive order in force and no seventh type, so
no folder or `paths:` entry is added or removed. `.claude/rules/documents.md` stands as written, with its opening
paragraph corrected to say so. [R19; R20; Note 03 §3; D4]

| `doc_type` | Folder | Declared where | What it holds |
|---|---|---|---|
| `statute` | `statutes/` | toolkit | Enacted state law in scope; whole chapter or section slice (R23) |
| `rule` | `rules/` | toolkit | Administrative rule, one rule or a whole division only when every rule in it is in scope (R23) |
| `policy` | `policies/` | toolkit | Numbered board or agency policy with binding effect; a reissued series is held at its newest change (R24) |
| `procedure` | `procedures/` | toolkit | Manuals, assessment policies, data manuals, standards handbooks, AHSD manuals, IET toolkits where required (R10, R25) |
| `title_ii_plan` | `title-ii-plans/` | `_meta/corpus.yml`, `schema: doc_types`, `verbatim: true` | One Title II item of a state's plan (below) |
| `grant_competition` | `grant-competitions/` | `_meta/corpus.yml`, `schema: doc_types`, `verbatim: true` | A Title II competition document (below). PROPOSED name |

`title_ii_plan` and the grant type are declared in `corpus.yml` and nowhere else; the toolkit does not change. `procedure`
is the toolkit's own type and is not declared. No `executive_order` type or folder is declared: none was found, and the
type is declared only if one is (Open, question 8). [R19; Note 09 §1, §2]

## The unit of each type

- **`title_ii_plan`.** One document per Title II plan item, cut at the portal's own node, forms merged (D3). The first
  fetch shows what that means in the four pilot plans (`research/11`): the page of each state lists 15 Title II nodes
  (Massachusetts 17), the same nine narrative items in every state (III.b.5.B.i, III.b.5.B.ii, a, b, c, d, e.1, e.2, f),
  then the form-like nodes. PROPOSED (G4; Open table): the four form groups (certifications, assurances, authorizing or
  certifying representative, and the Section 427 GEPA group with the "Compliance can be found on ..." pointer inside it)
  are one merged document; the performance indicators are their own document. That is 11 documents per state. The
  Section 427 group is two nodes in the three 2026 plans and four numbered question nodes in Massachusetts's 2024 plan
  (Note 11, finding 3); the merge is the same either way. [D3; R21; Note 07 §2, §4; Note 11]
- **`statute`.** A chapter whole when the whole chapter is in scope; otherwise a section slice cut from the same official page and recording the out-of-scope sections that
  come with it. [R23]
- **`rule`.** One rule; a whole chapter or division only when every rule in it is in scope (Washington's chapter 131-48
  WAC, all 11 sections HSE, is whole; Oregon's OAR 589-007 holds 15 rules,
  three in scope: -0400, -0500, -0600; -0700 is out). [R23; Note 04]
- **`policy`.** One document per numbered policy, held at its newest change; the replaced change is removed (Indiana DWD
  Policy 2019-01, Change 8, effective 2026-07-01). [R24]
- **`procedure`.** One document per published file, in full: Oregon's 2026-27 ABS Policy Manual (112 pages, about 25,900
  words) is one. A manual's appendices published as separate files are separate entries, each tested against R10 and
  R11. Held at the newest edition the issuer publishes. [R25; the last two sentences are proposals in R25, carried]
- **`grant_competition`.** PROPOSED (G8): one document per published file of the competition (the NOFO or RFA, and a
  scoring rubric or continuation notice where the issuer publishes one); a blank application form is a stub. [R12; Note
  03 §3]

## Ids and frontmatter

- **Ids.** Lowercase letters, digits and hyphens; equals the file name; starts with the state's USPS code (`or-`, `wa-`,
  `ma-`, `in-`); `watch-<code>-` for a watched index page. [R26]
- **Plan ids.** PROPOSED: `<code>-title-ii-plan-<item>` with item one of `b5b-i`, `b5b-ii`, `a`, `b`, `c`, `d`, `e1`,
  `e2`, `f`, `forms`, `indicators` (for example `or-title-ii-plan-b5b-i`). [R26, "the spec's (proposal)"]
- **Plan `source_url`.** The item's portal node (`https://wioaplans.dol.gov/node/600191`), so corpus 1's and this
  corpus's cuts of one combined plan do not overlap. The merged forms document names its first node in `source_url` and
  lists every other node's address in `conversion_notes`. [R34; the forms rule is PROPOSED with G4]
- **Frontmatter.** Corpus 1's fields, unchanged: `schema_version`, `corpus`, `jurisdiction`, `id`, `title`, `doc_type`,
  `citation`, `authority_level`, `issuing_body`, `source_url`, `source_format`, `retrieved`, `source_sha256`,
  `effective_date`, `source_version`, `status`, `content_mode: verbatim`, `conversion_notes`, `last_verified`,
  `verified_by`, `maintainer`, `relationships` and `tags`. `last_verified` and `verified_by` stay empty strings. [R27;
  R29; Hard rule 5]
- **The four facts with no field today** (R28), PROPOSED (Open, question 9):
  1. `erf_id`: corpus 1's extra field, carried over under `mcp.extra_document_fields` in `corpus.yml`, never `plugins:`
     [R28 item 1; D2; Hard rule 12].
  2. Plan type: the tag `combined-plan` on a Combined plan's documents, as corpus 1 does; a Unified plan has no tag.
     Plan cycle: `source_version`, written as the portal prints it ("PYs 2026-2027 (Mod)"; "PYs 2024-2027"), which also
     meets Ruling G9's "record the plan cycle on each document" [R28 item 2; Ruling G9; Note 11].
  3. Repost: a tag `repost` on a state's copy of a federal file, plus the curator note and the state's URL as
     `source_url` [R28 item 3; D7; Hard rule 8]. This adds one tag to the 13 of R30.
  4. Issuing agency: `issuing_body` is filled on every entry with the issuing agency's own name, never with the corpus
     default; no tag [R28 item 4; Note 09 §4 Q4].
- **Dates** are transcribed from the source; a date the source does not print stays empty. [R29]

### `_meta/domain.yml` (the text to be written; not written here)

```
scope: >
  Instruments that govern how a state organizes, funds, staffs and holds accountable adult education and literacy,
  English language instruction for adults, and high school equivalency (HSE) and adult high school diploma programs,
  including the Title II (AEFLA) sections of the state's WIOA plan.

inclusion_test:
  - >
    Obligated party: a state-level body acting for adult education or HSE, or a provider bound by a state instrument.
  - >
    Subject: adult education and literacy, English language instruction for adults, integrated education and
    training, HSE, or adult high school diplomas; or a Title II item of the state's WIOA plan. A provision that
    applies to all programs goes to the corpus that owns its subject. A provision counts for the subject when it uses
    one of the terms in adult_education_terms below.

adult_education_terms:      # starting list; a term is added in the PR whose seed entry needs it, and the owner approves it (R31)
  - adult education
  - adult basic education
  - adult basic skills
  - adult literacy
  - adult high school diploma
  - high school equivalency
  - GED
  - HiSET
  - English as a second language
  - English language acquisition
  - integrated English literacy and civics
  - integrated education and training
  - Adult Education and Family Literacy Act
  - Title II

instrument_types:
  statute: Enacted state law
  rule: Administrative rule
  policy: Numbered board or agency policy with binding effect
  procedure: Manuals, assessment policies, data manuals, standards handbooks, and IET toolkits where a state requires their use
  title_ii_plan: One Title II item of a state's WIOA plan, forms merged
  grant_competition: A Title II competition document (NOFO or RFA, rubric, continuation notice)

tags:   # the only values allowed in `tags`; one or more per document, set in the seed list
  governance: Eligible agency, advisory bodies, coordination
  funding: The section 222 split, the section 231 competition, formulas, match, maintenance of effort
  providers: Eligible provider rules, staff qualifications, local administrative costs
  accountability: Performance indicators, NRS, assessment, data quality, monitoring
  standards-instruction: Content standards, state leadership, professional development
  english-language: English language acquisition and IELCE (section 243)
  iet-career-pathways: Integrated education and training and career pathways under Title II
  corrections: Section 225 and state law on the education of adults in custody
  hse: HSE tests, credentials, fees, testing centres
  adult-diploma: Adult high school diploma programs
  youth-16-17: Under-age testing and enrolment rules
  learner-eligibility: Age, residency, citizenship for enrolment
  combined-plan: The document is part of a WIOA combined state plan
  repost: A state's repost of a federal file (PROPOSED, Open question 9)

out_of_scope:
  - "owned by federal-reference: WIOA Title II, 34 CFR parts 463 and 462"
  - "in no corpus: WIOA Title I, eligible training provider lists, one-stop operation, shared plan sections that only mention Title II"
  - "calendars and provider lists"
  - "the National Career Readiness Certificate"
  - "instruments of individual colleges and school districts"
  - "bills not yet enacted"
  - "kept as stubs, not documents: blank forms and templates, a legacy .doc, a scanned PDF, interagency agreements and memoranda"
  # PROPOSED lines, Open question 3: "HSE and assessment test content and vendor pages"; "grant applications, provider files and monitoring records"
```

The 13 tags and their meanings are `research/03` §4 (R30). There are no `level-*` tags. `states` is not listed: a state
is a file in `_meta/sources/`. [R30; R31; Note 03 §4; Note 09 §2]

## Corpus rules

1. **Seed list per state.** An agent proposes it in the PR; the PR's merge by the owner approves the list and the
   documents together. Nothing enters by crawling. [Ruling Approval; R45]
2. **Official sources only.** Text comes from the official state or federal host, never from a third-party copy, vendor
   page or mirror. [R39]
3. **Own copies of Oregon's law.** Oregon's ORS and OAR in scope are fetched again here from the official sites, each
   recording the matching ERF id in `erf_id`; an id is entered only after `resolve_citation` returns it at seed time. [D2;
   R32]
4. **Cutting.** As corpus 1 cuts (R23). ORS 344.760 to 344.770 are a slice of the chapter corpus 1 holds whole as
   `or-ors-344`; the slice records that document in `relationships`. [R33; D2; D8 row 3.1]
5. **Tags are per document**, set in the seed list, from `domain.yml` only. [R30]
6. **Stubs.** A known instrument that is not public, is out by type (blank form, template), or whose host refuses an
   honest fetch is a seed entry with `stub: true`, a `stub_reason` that names what would lift it, and a non-empty
   `issuing_body`; no document file, no unofficial copy. A legacy `.doc` and a scanned PDF are stubs; there is no OCR. [R41;
   R40]
7. **Provenance.** Source URL, fetch date, content hash, and an effective date where the source gives one. [R43]
8. **In force only.** A replaced instrument is removed with its document in the same PR. A 404 is not a withdrawal: read
   the listing of record and the number, and check that a replacement says what it replaces, before removing anything.
   [R43; C1 playbook §5]
9. **Plans.** Each cycle replaces the last under the same ids; the newest plan the portal shows is held, its cycle is
   recorded on each document, and it is re-fetched when a modification appears. Oregon's 2026 text is mirrored as
   published, stale places included. [Ruling G9; R22]
10. **Access.** All three parts of corpus 1's rule (see Access). [Ruling G10; R37]
11. **Check the bytes.** An HTTP 200 is not proof: the ingester checks that the bytes print the cited instrument (title or
    number). The Indiana code application answers 200 with a script shell. [R42; Note 02 §3.1]
12. **No permanent test set.** No question list, expected documents, baseline or `_meta/eval/` folder; a search
    measurement made to decide something is a one-off kept outside the repo. [D9; R44; Hard rule 10]
13. **Names are public record** and are committed as published; the repo is public, so no personal details, local user
    names, home paths or secrets. [R48; Hard rules 6 and 13]
14. **Full text, never summaries.** `## Full text` is verbatim from the committed snapshot; the curator's words go only in
    `## At a glance`, `## Curator notes` and `## Cross-references`. [R40]
15. **Reuse notices (owner ruling, 2026-12-15).** Statutes and rules are held even where the official site prints a general
    reuse notice, and the state's own notice is printed on the document, in its curator notes, word for word, with its source
    named: as the document's own snapshot prints it where it does; otherwise as the state's disclaimer page or the seed file
    records it, and the note says which. Nothing is removed. Done for 22 Pa. Code section 4.72 (the Pennsylvania Code and
    Bulletin: "No part of the information on this site may be reproduced for profit or sold for profit.", printed by the section
    page itself) and for the South Carolina Code of Laws chapter 59-43 and S.C. Code Regs. 43-237.1 and 43-259 (the Legislative
    Services Agency's disclaimer page: "This information is intended for personal, not commercial, uses."; neither the Code page
    nor the regulations PDF prints the sentence, and each note says so). The four Utah Code sections stay stubs, for another
    reason: the Legislature's terms of use no longer block them, but the address each entry names answers with a script shell
    that holds no text and prints no address that serves it (Access: no composed address is requested). Not decided, and not
    touched or written about as if decided: agency documents whose terms forbid copying (South Carolina's ed.sc.gov, North
    Dakota's Department of Public Instruction, Alaska's Department of Labor and Workforce Development, West Virginia's wvde.us).
    Decided (owner ruling, 2026-12-16): a site that asks not to be scraped is read from the official bulk download it points to,
    and no page of the site is requested again, by a source or a watch entry. Maryland's COMAR 09.37 regulations (regs.maryland.gov
    prints a CC BY-NC-SA 4.0 licence and "Please do not scrape.") are read from the Division of State Documents' XML
    (github.com/maryland-dsd/law-xml-codified) at the one commit whose `license.md` promises (it "will be dedicated") to dedicate the content to the public domain under
    CC0 1.0 180 days after its publication on 2026-06-19, that is from 2026-12-16 (the owner's ruling relies on that promise; the date is computed, not printed in the file); later commits are under a licence that does not fit
    this corpus and nothing is held from them. The District of Columbia's code (code.dccouncil.gov prints "in the public domain. Please do
    not scrape. Instead, bulk download the HTML or XML.") is read from the Council's XML (github.com/DCCouncil/law-xml-codified), pinned
    to a commit. Each document's `source_url` is the pinned file and its curator note names the repository, the commit, the licence
    words (the repository's own words for Maryland, the site's notice for the District) and the official page's address as text. The two
    sites' index pages are not watched: a new publication is checked by hand (the seed files' `left_out`). The two files are read by
    `src/open_law_xml.py`, copied unchanged from corpus 1 (`src/COPIED.md`). Still not decided: the agency documents named above.

## Relationships

- **ERF (executive-regulatory-frameworks).** Via `erf_id`, one id or a list. The ids the research resolved: `ors-344.760`,
  `ors-344.765`, `ors-350.175`, `ors-350.176`, `ors-341.317`, `oar-589-007-0400`; `oar-589-007-0500` and `-0600` were seen
  in search only; ORS 344.770, 341.441, 350.018 and 339.030 were not resolved. None is entered unresolved. [R32]
- **Corpus 1 (CTE).** A slice of a chapter corpus 1 holds whole names corpus 1's document in `relationships`
  (`or-ors-344`). In a combined plan, Perkins sections are corpus 1's and Title II sections are here; each plan document's
  `source_url` is its own node. The boundary-register text for #11 is `requirements.md` section 11 and is not posted. [R33;
  R34; D8]
- **federal-reference.** Holds Pub. L. 113-128 (WIOA) as enacted (`pl-113-128`); it does not hold 34 CFR part 463, part
  462 or 29 U.S.C. 3271-3333 (read 2026-12-13). A document names the federal citation in its text and, in
  `relationships.references_external`, as a citation string; it links to a federal-reference id only once that id exists
  and never guesses one. The ticket to add 34 CFR 463 and Title II as codified is the owner's call (Open, question 7). [R35;
  R36; template note on cross-corpus references]

## Access

All three parts of corpus 1's rule apply (Ruling G10): [R37]
1. Every fetch goes through `src/ingest.py` `make_fetcher` (toolkit v1.41.0): the toolkit Fetcher's User-Agent and
   per-host rate limit as shipped, and its curl transport when a host challenges the Python client; one GET per address,
   one at a time.
2. robots.txt is set aside for this pilot, as in corpus 1.
3. Refusals and content signals are honoured. A refusal or challenge is recorded and the entry becomes a stub; nothing
   else is done to get past it.

A fetch is made only for an address a proposed seed list names; an address no fetched page prints is not requested
(Corpus rules 1). Reposts of federal NRS files are labelled reposts and never presented as the federal original; the
file on `nrsweb.org` (HTTP 403) stays a stub. [D7; R38; R41; R45] The fetcher's shipped User-Agent names corpus 1's
repository (`research/11`, finding 6); whether this corpus sets its own is a configuration question for the owner (Open,
row "User-Agent").

## Shared code (D1; Ruling G11)

**Copied unchanged, with their tests and fixtures, each with a header naming the corpus 1 commit** (the commit current on
the day of the copy; `a4bc969` on 2026-12-13), and with the matching paragraph of corpus 1's `src/CLAUDE.md`: [R55; R56]
- `src/html_reader.py` (431 lines), `src/dol_portal.py` (441), `src/pdf_pages.py` (580), `src/pdf_ligatures.py` (346),
  `src/perkins_pdf.py` (234; imported by `pdf_pages.py` and `states/__init__.py`, so it comes too).
- Tests and fixtures those files need: `tests/test_html_reader.py`, `tests/test_dol_portal.py`, `tests/test_pdf_*.py`,
  `tests/pdfsynth.py`, `tests/conftest.py`, `tests/fixtures/pdf-pages/` as needed.
- Not copied: `plan_guide_prompts.txt` (`dol_portal` reads it only if it exists), the Perkins crosswalk and its check,
  `src/eval_questions.py`, and every other state's module. [R56]
- `src/open_law_xml.py` (202 lines; the reader of the Open Law XML of the official bulk downloads of Maryland's regulations and the D.C.
  Code), with its test and the real files the test reads, added by the owner's ruling of 2026-12-16 (Corpus rules 15), at corpus 1's
  commit `e71e4d0` (branch `feat/official-bulk-copies`).
- Word and Excel are read by the toolkit (`corpus_toolkit.docx_to_text`, `xlsx_to_text`); nothing is copied for them.

**Copied and adapted (framework files), each change listed.** Any change not in this list is not made. [Ruling G11; R55;
R56; `src/CLAUDE.md`]

| File | Change | Why |
|---|---|---|
| `src/ingest_common.py` | Copied unchanged, as a reader (R56; Ruling G11), unless the owner says yes to one EXCEPTION: emptying its `RESTORED_SNAPSHOTS` table. Needs the owner's yes (Open table, row "ingest_common") | The table is keyed to corpus 1 document ids. A corpus 2 id equal to one of them (for example corpus 1's `ma-603-cmr-4` against a Massachusetts id here) would be stamped with corpus 1's restored provenance |
| `src/check_seed_list.py` | The rule that every non-watch entry carries a `level-*` tag, and the rule that a `perkins_plan` carries every level, are removed; the allowed `doc_type` values become the six of this spec; the allowed tags are read from `domain.yml` | This corpus has no levels and no `perkins_plan` (R30; R19) |
| `src/ingest.py` | `doc_type` set and content roots follow this spec; the seed-list comments and docstrings say adult education | Same flow otherwise; `make_fetcher` is unchanged (R37) |
| `src/states/__init__.py` | None; copied unchanged (the hook contract, its docstring and its import of `perkins_pdf` stay) | The framework dispatch is shared (R56) |
| `src/build_graph.py`, `src/build_llms.py`, `src/build_changelog.py` | Corpus name, id and wording only | Generated files keep their `--check` modes (`src/CLAUDE.md`) |
| `scripts/gates.sh`, `.github/workflows/ci.yml` | The `crosswalk` step and the `analyst questions` step are removed from both; `tests/test_gates_parity.py` keeps them equal | This corpus has neither (R44; Ruling G11 item 3) |
| `scripts/regen.sh` | Corpus-specific names only | Rebuilds the generated files |
| `tests/test_corpus_config.py`, `tests/test_domain.py`, `tests/test_check_seed_list.py` and the other shared tests | Follow the changes above; do not pin today's counts | `src/CLAUDE.md`; R49 |

**State modules.** `src/states/oregon.py` (260 lines, the ORS and OAR readers, identity checks and dates) is copied
unchanged as the starting point of this corpus's Oregon hooks. New Oregon Title II code, and every other state's module,
are new code in `src/states/<state>.py`, written test first, one function per source format, each with a test built from
a real snapshot; a change to the copied ORS and OAR functions is not made here, a defect found goes to corpus 1 as an
issue. The portal's "Narrative not saved yet." check is new code in the state hooks, not an edit to `dol_portal`; whether
`portal_blocks_to_text` reads Title II nodes (the tables in the certification and assurance nodes, the plan-modification
label) is proven by a fixture from a real snapshot before any Title II document is written. [R55; R57]

**Update, 2026-12-23:** the HTML and PDF format readers (`html_reader.py`, `pdf_pages.py`, `pdf_ligatures.py`, the PDF reading in
`ingest_common.py`) moved into the toolkit (corpus-toolkit#267, v1.42.0) with their tests and fixtures, and are no longer copied here. What
is still copied, and at which commit of corpus 1, is recorded in `src/COPIED.md`.

**Ticket for the later move (filed 2026-12-22 as corpus-toolkit#267, narrowed by the owner to the format readers):** `requirements.md` R58 holds its text. Its trigger is the first reader defect
fixed in either copy, a third corpus needing a reader, or the end of the pilot. [D1; R58]

## Serving

- **Its own endpoint,** not the Oregon gateway, because it spans states. PROPOSED path (R52 leaves it to the spec):
  `https://oregonai.morficflux.com/states-adult-education/mcp`, on the pattern corpus 1's spec names for its server;
  how it is deployed follows corpus 1's deployment at build time (Open table, row "Hosting"). [R52]
- **Tools.** The toolkit's four, no new tool: `search` (hybrid keyword and semantic, filtered by state, tag and document
  type), `get_document`, `compare`, `coverage` (stubs counted separately). Every result carries the document's citation
  and official source URL, and the server says it is non-authoritative. Search, filters, `compare` and `coverage` are
  toolkit features. [R54; R3]
- **Index.** Built inside the image build, not by hand and not mounted, on the pinned CPU model, by the toolkit's
  convention at v1.41.0; corpus 1's model (`minishlab/potion-retrieval-32M`) and the revision its `corpus.yml` names are
  the starting values, the owner's pin (Open table, row "Pins"). [R53; R47]
- **Toolkit pin** in `requirements.txt` alone, every dependency exactly pinned with its reason. [R47; `src/CLAUDE.md`]

## Architecture

- **Domain pack:** `_meta/domain.yml` (text above), `_meta/corpus.yml` (declares the two types, the six content roots,
  `mcp.extra_document_fields: [erf_id]`, the model pin), `_meta/sources/<state>.yml`, `_meta/templates/document.md`.
  No `_meta/eval/`, no crosswalk. [R44; R19; R28]
- **Per state:** `src/states/<state>.py`, `tests/<state>/`, `tests/fixtures/<state>/`, `changelog.d/<state>-*.md`;
  `scripts/regen.sh` rebuilds the generated files (`graph.json`, `STATUS.md`, `llms.txt`, `CHANGELOG.md`);
  `scripts/gates.sh` runs every gate and prints `ALL GATES PASSED` on a clean tree. [R49; R51]
- **No toolkit change.** Every attribute that is filtered or counted is a tag, `doc_type`, `jurisdiction` or
  `issuing_body`; the two new types are declared in corpus config. [R19; Note 09 §1, §4 Q4]
- **Licence.** Corpus 1 uses CC0-1.0 for content and MIT for tooling; this corpus's licence and the day its repo is
  created on GitHub are the owner's (Open table, row "Pins and licence"). [R53 source; Open question 6]

## Keeping current

PROPOSED (Open question 5): as corpus 1 does, a monthly drift run over every document and each state's watch pages, run
by the scheduled job and never from a build or review task, and an annual re-fetch of plans in the spring revision
cycle, plus a re-fetch of a state's plan when the portal shows a modification (Ruling G9). Watch pages: each state's
plan page, and each class's index page as a `watch_only` entry. Until the owner rules, no drift run is made. [R59; R13;
R46; Ruling G9]

## Pilot and build order

1. **Scaffold PR, no documents:** the domain pack and corpus config from this spec, the copied readers and tests, the
   adapted framework files with the change list above, gates. [R55; R56]
2. **Oregon end to end:** seed list, ingest, gates, search. The first state because the user's state, all sources fetched
   in the research, and the ORS and OAR readers are copied. [requirements §7.1 table; Note 00]
3. **Washington, Massachusetts and Indiana** in one PR (five states is the cap; three is within it), one commit per state
   and a final regenerate commit. [Ruling PR]
4. **Deploy** to its own endpoint; `coverage` reports each pilot state's stubbed share. [R51; R52]
5. **After the pilot:** further states in waves of at most five, each PR one commit per state and a regenerate commit; the
   set of states is Open question 2. [Ruling PR; R4]

Per PR, the approval is the owner's merge of the seed list and documents together; an agent fetches what its proposed
seed list names, through the fetcher. [Ruling Approval]

**Known risks, each handled by a stub or a ruling, never a workaround** (R50): Indiana's administrative code
(511 IAC article 11) is a script shell, so its rules are stubs and Indiana Code sections and DWD Policy 2019-01 carry the
HSE law; Massachusetts has no 2026 plan modification in the portal's map and no statute or rule located (the 2024-2027
plan is held, Ruling G9); a Washington Title II answer may paste federal prompts (G6); Oregon has two issuers, CCWD and
ODE, so `issuing_body` carries the agency; the sub-statutory layer can balloon without the inclusion test and the done-check.
[R50]

## Done

Adopted for all state corpora (Ruling Done). A state is done when: [R51]
1. `env -u PYTHONPATH scripts/gates.sh` prints `ALL GATES PASSED` on the clean tree; and
2. each document kind is held or has a stated reason, for each of five classes: (a) the Title II plan items; (b) adult
   education and HSE statutes; (c) rules; (d) agency policy, manuals and other sub-statutory documents; (e) the Title II
   grant competition. The reason is a stub or a `left_out:` item naming the instrument; and
3. every stub is a blank form or template (out by type), or names what would lift it (a host to ask about, a reader gap
   with its issue number, an owner decision); and
4. the closing note on the state's ticket lists each stub and its reason; and
5. the owner closes the ticket, not the PR. A ticket with an owner decision outstanding stays open.

The pilot is done when each pilot state is done, `coverage` reports the stubbed share of each state, and the server is
live. There is no test-question condition (D9). [R51]

## Open

### Points the owner has not ruled: one table, one pass

Each row states a PROPOSAL and its reason. "Accepted by the owner, 2026-12-14" means no later work depends on it as settled; a
build step that needs the answer waits for the ruling or follows the proposal only if the owner approves this spec as
written. The "Rule" column is for the owner.

| Point | Proposal | Reason | Status | Rule |
|---|---|---|---|---|
| **G3** sub-statutory classes D6 leaves open (IET toolkit; manual change list; data quality checklist; IET FAQ and brief; "IETs offered by college"; budget timeline; financial report forms; AHSD appendices A to K) | The Oregon IET Toolkit is held only if the ABS Policy Manual, a rule or the plan is read to require its use; no note shows that it does (UNVERIFIED), so it starts as a `left_out:` item naming that test. Of the rest: a change list or an appendix is held only as part of its parent file or, if published separately, only if it passes R10 and is not a form; a list ("IETs offered by college"), a calendar-like file (budget timeline) and blank forms are `left_out:` or stubs. Any class not named in R10 defaults to `left_out:` with the reason | D6 says IET toolkits only where the state requires their use, and calendars, lists and blank forms are out; Note 04 §4 names the toolkit "published by the ABS team for Title II providers" without saying it is required; a default of "left out with the reason" keeps the seed list from ballooning (R50 item 5) | Accepted by the owner, 2026-12-14 | |
| **G4** what "forms merged" covers | Merge the form groups (certifications, assurances, authorizing or certifying representative, the Section 427 group with its "Compliance can be found on ..." pointer) into one document `<code>-title-ii-plan-forms`; hold the performance indicators as their own document `<code>-title-ii-plan-indicators`. 11 documents per state. The merged forms document names its first node in `source_url` and lists every other node's address in `conversion_notes` | D3 says forms merged; Note 07 option B separates the indicators as a table with different use; the first fetch shows the pointer is a node under the Section 427 heading in the 2026 plans (Note 11), so it belongs to that form group and is not a stand-alone item | Accepted by the owner, 2026-12-14 | |
| **G5** the authorizing representative's name | Keep the node whole in the forms document, with the name as published | Hard rule 6 (names in mirrored records are public record) and R40 (full text verbatim); omitting it would make the document incomplete and need a `conversion_notes` declaration | Accepted by the owner, 2026-12-14 | |
| **G6** federal prompts pasted into a state's answer | Mirror the answer whole (`portal_blocks_to_text` keeps every word). While reading the pilot's plan nodes, record in the PR what prompt text each state pasted. Write no prompt-removal code until the owner rules on what was found | Hard rule 1 (source or stop) favours mirroring until measured; nobody has measured pasted prompts in Title II answers (G6 text) | Accepted by the owner, 2026-12-14 | |
| **G8** grant competitions: name, unit, "in force" | Type `grant_competition`, folder `grant-competitions`; one document per published file; a blank application form is a stub. A competition that governs the current grant period is in force until the period ends, open for applications or not, and its document records the period | D4 says "own type" without a name; Note 03 §3 listed NOFO/RFA, rubric and continuation application; Oregon's competition runs 2022-2027 and the NOFO was not located (UNVERIFIED whether still posted), so "open only" would hold nothing | Accepted by the owner, 2026-12-14 | |
| **G12** register wording (row 1 "refer, never copy" against rows 3.1 and 7) | State rows 3.1 and 7 as exceptions to row 1 in the post to #11; do not reword row 1. The post is not made here | Corpus 1 already holds ORS and OAR again with `erf_id`; two exceptions are narrower than a rewording | Accepted by the owner, 2026-12-14 | |
| **G13** note 08 proposals that are not among the seven approved rows (1.4, 2.4, 4.1, 4.3, 4.4, 5.1 to 5.3, 6.2, 6.3, 7.3, 8.2, 8.4, 8.5) | No pilot seed entry relies on one. An instrument that turns on one is a `left_out:` item that names the row (for example general K-12 credit rules cited on ODE's GED page, row 5.3; general college funding formulas, row 4.1) | D8 approved seven rows only | Accepted by the owner, 2026-12-14 | |
| **Question 2** states after the pilot | The 50 states, DC and Puerto Rico, as corpus 1 does; the outlying areas are out | Corpus 1 left them out and `compare` and `coverage` are read across corpora; the portal's map lists 57 | Accepted by the owner, 2026-12-14 | |
| **Question 3** out by type: test content and vendor pages (R17); applications, provider files and monitoring records (R18) | Both out, as written in Scope | R17 rests on the legal-risk rating in Note 02 §5 and Note 08 §8.5, GED Testing Service's reserved text and data mining rights, and is not an owner decision; R18 follows corpus 1's classes, and Note 02 §4 assumes grant applications and provider files are not public (UNVERIFIED here) | Accepted by the owner, 2026-12-14 | |
| **Question 5** keeping current | Monthly drift run and annual spring re-fetch as corpus 1, plus a plan re-fetch when the portal shows a modification | Matches corpus 1; Ruling G9 requires the re-fetch on modification | Accepted by the owner, 2026-12-14 | |
| **Question 6 / Pins and licence** | Toolkit v1.41.0 (the newest tag on 2026-12-13; re-check at scaffold) and corpus 1's embeddings model and revision; CC0-1.0 for content and MIT for tooling, as corpus 1; the repo created on GitHub when the owner says | R53; the pins are the owner's (Hard rule 11) | Accepted by the owner, 2026-12-14 | |
| **Question 7** federal-reference | File a ticket now for 34 CFR part 463 and WIOA Title II as codified (and possibly 34 CFR part 462), before the pilot's documents are written | The plan's federal prompts cite sections 231 and 243; federal-reference#137 already names "WIOA Title II and 34 CFR part 463 for the adult education corpus" as a later ticket (R35); until the ids exist, documents name the citation and link to nothing | Accepted by the owner, 2026-12-14 | |
| **Question 8** executive orders | Declare no `executive_order` type and add no folder; declare it only if one in force is found | None was found (Note 03 §3) | Accepted by the owner, 2026-12-14 | |
| **Question 9** where the extra facts live | As in "Ids and frontmatter": plan cycle in `source_version`; plan type by the existing `combined-plan` tag; a new `repost` tag; `issuing_body` carries the agency | Only `tags`, `doc_type`, `jurisdiction` and `issuing_body` are filters (Note 09 §4 Q4); no new field needed | Accepted by the owner, 2026-12-14 | |
| **User-Agent** (found by the first fetch) | Keep the fetcher as shipped for the pilot; record that its identity string names corpus 1's repository | Ruling G10 says the fetcher's identity applies; changing it is a configuration change that is the owner's | Accepted by the owner, 2026-12-14 | |
| **ingest_common** (classification under Ruling G11) | Treat `ingest_common.py` as a reader and copy it unchanged (R56; Note 09). Exception for the owner's explicit yes: empty its `RESTORED_SNAPSHOTS` table, or reclassify the file as framework in R56, Note 09 and `src/CLAUDE.md`. Until the owner rules, the file is unchanged and the seed-list check rejects any id that is a key of that table | The ruling names "seed-list check, gate script, ingest flow" as framework and "readers" as unchanged; the file mixes both. The reason for the exception is real: corpus 1's restored ids (such as `ma-603-cmr-4`) could collide with an id here and stamp false provenance | Accepted by the owner, 2026-12-14 | |
| **Plan ids** | `<code>-title-ii-plan-<item>`, item one of `b5b-i`, `b5b-ii`, `a`, `b`, `c`, `d`, `e1`, `e2`, `f`, `forms`, `indicators` (Ids and frontmatter) | R26 leaves the pattern to the spec; the items follow the portal's nodes (Note 11) | Accepted by the owner, 2026-12-14 | |
| **Manual editions and appendices** (R25) | Hold a manual at the newest edition the issuer publishes; appendices published as separate files are separate entries, each tested against R10 and R11 | These are the two proposals R25 itself marks; the Oregon manual is one file of 112 pages | Accepted by the owner, 2026-12-14 | |
| **Hosting** | Path proposed in Serving; deployment follows corpus 1's at build time | R52 leaves hostname and path to the spec | Accepted by the owner, 2026-12-14 | |

### Settled, kept for the record

Ruled on 2026-12-13 (D1 to D9) and 2026-12-14 (Ruling G1, G2, G7, G9, G10, G11, PR, Approval, Done); the spec carries each
where it governs. The first fetch (Ruling G7) was made on 2026-12-14: `research/11-portal-plan-pages.md`.

### Outside asks

- Oregon's two postings of the ABS manual (a PDF on one path, a DOCX on another): which is the edition of record is
  UNVERIFIED; the seed list reads both and holds the one the issuer's listing of record names. [requirements §7.1 table; Note 02]
- Whether Massachusetts files a 2026 plan modification: UNVERIFIED; the portal's map shows none (Note 11).
- The portal's and OCTAE's terms of use were not read by any note (Note 01, 02, 06 Gaps).

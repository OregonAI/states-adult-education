# Oregon: what `src/states/oregon.py` changed, what was found beyond note 04, what was stubbed

Dated 2026-12-14. All fetches were made on that day through `src/ingest.py` `make_fetcher` (the toolkit's User-Agent, per-host
rate limit, curl transport on a challenge). No host refused or challenged a request. This note is the record the header of
`src/states/oregon.py` points to.

## 1. `src/states/oregon.py`: copied from corpus 1, then adapted

Corpus 1's `src/states/oregon.py` at `a4bc969` is the starting point (260 lines). Nine of its functions are kept byte for byte
and are hashed by `tests/oregon/test_oregon_adapted_file.py`: `ors_html_to_text`, `_body_headings`, `slice_chapter`,
`oar_html_to_text`, `_check_rule`, `_rule_effective_date`, `_not_yet_operative`, `_check_statute_slice`, `_check_statute_chapter`.
No copied reader (`src/COPIED.md` table) was edited; `tests/test_copied_readers.py` passes.

What changed, and why:

| Change | Why |
|---|---|
| Line 1: header naming corpus 1 file, commit and this note | `src/COPIED.md` rule for a derived file |
| `import dol_portal` | the Title II nodes are read by the copied `portal_blocks_to_text`; no reader code is new |
| `to_text`: a branch for `title_ii_plan` on the portal host, a branch for `procedure` on `www.oregon.gov` | corpus 1's module reads only ORS and OAR pages (html); this corpus's HTML sources also include plan nodes and an agency page |
| (moved) `title_ii_to_text`, `_node_to_text` | one portal node: the shared reader's text, refused when the node has no answer or prints the portal's placeholder `Narrative not saved yet.` (corpus 1's Washington module does the same). A merged document is split at its `<!-- or-node: ... -->` marker lines. These, `_check_title_ii`, the plan-cycle pattern, the notes and the snapshot body now live in `src/title_ii_plan.py`, shared with Washington, Massachusetts and Indiana; `src/states/oregon.py` keeps the marker `MARKER = "or-node"` and thin hooks that call it |
| new `oregon_gov_page_to_text` | the Department of Education's pages (SharePoint): the `h1.or-page-title`, then the content between the site's placeholder comment and the closing poll block, read by the shared tree reader. Refused when either marker is missing |
| `effective_date`: `None` for `title_ii_plan` | a plan node prints no effective date; nothing is invented |
| `source_version`: the plan cycle (`PYs 2026-2027 (Mod)`) for `title_ii_plan` | the portal prints it in each node's first line; spec "Ids and frontmatter" |
| `check_identity`: new `_check_title_ii` for `title_ii_plan` | the node's first line must open with the seed's `identity_text` (the plan name); a single-node entry's heading must be one of its lines; a merged entry must print one title line for each node it names |
| `notes`: `_TITLE_II_NOTES`, `_AGENCY_PAGE_NOTES` | what each reader read and left out |
| new `snapshot` hook | the merged forms document: five portal nodes fetched in order, each behind a marker line, cached with the other snapshots (the pattern is Arkansas's in corpus 1) |
| new `extra_notes` hook | the merged-forms sentence (the node addresses), and the `held_whole_in` sentence below |

PDF, Word and Excel sources use the shared readers and need nothing here. The OACCRS Mathematics handbook needs the seed key
`no_text_pages: [140]`: its last page was rendered and is a blank grey back cover with no text layer.

### Not foreseen by the spec, so an owner decision

1. **`relationships.related` cannot be written.** Spec Corpus rules 4 says the slice of ORS 344.760 to 344.770 records corpus 1's
   `or-ors-344` in `relationships`. `frontmatter_for` in `src/ingest.py` (adapted from corpus 1, not on this change's list of files
   to edit) writes `relationships` as five empty lists. The relation is said in the document's `conversion_notes` instead, from a
   seed key `held_whole_in`. Decision: add `relationships.related` support to `src/ingest.py` (and the toolkit's), or keep the
   sentence.
2. **`or-ors-344` is not a collision**: the slice's id is `or-ors-344-760-770`; `RESTORED_SNAPSHOTS` holds no `or-` id.
3. **The three 2027-2032 RFAs belong to the next grant period** (starting July 2027), not the one now running; the 2022
   competition for the running period is not on the HECC page. G8 holds a competition "in force for the current grant period".
   The RFAs are seeded as `grant_competition`; the 2022 competition is a `left_out` item. Decision: whether a competition in progress
   counts, and whom to ask for the 2022 one (CCWD).
4. **The data manual on the page is the 2025-26 edition** (effective July 1, 2025 to June 30, 2026), and today is after the start
   of the 2026-27 program year. No 2026-27 data manual was found on the HECC page. Held as the one listed; flagged in its
   `why_relevant`.
5. **Printed inconsistencies, mirrored as printed.** RFA covers print `Date Issued: 11/23/2026` and `Applications Due: 2/5/2026`; the
   page says 2/5/2027. The page labels the IELCE RFA `26-295-RFA`, the file prints `#26-095`. The Department of Education prints
   `OAR 589-077-0400`; the link leads to OAR 589-007-0400 (settles note 04's UNVERIFIED point: there is no 589-077-0400).
   OAR 589-007-0600 cites ORS 351.768, which the Legislature's chapter 351 page prints only as `[Formerly 326.550; 2015 c.366 §11;
   renumbered 350.175 in 2015]`.
6. **A seed key `bundle_urls`** (the other portal nodes of a merged document) is new; the toolkit's manifest loader and
   `check_seed_list.py` accept it. `held_whole_in` likewise.
7. **Duplicate ORS chapter fetches.** Each ORS slice is its own seed entry with its own address, so a chapter page that carries
   two or three slices (ORS 341, 350, 421) is requested once per entry by the shared fetcher. The fetch log of this task cached
   the pages it already held; a seed list with no such cache requests ORS 341 twice, 350 twice and 421 three times.

## 2. Title II: what was found, G4 to G6

Fifteen portal nodes were fetched and read (`docs/research/11` named the plan page; the node ids are from that page's own links):

| Document | Node | Heading as printed |
|---|---|---|
| `or-title-ii-plan-b5b-i` | 600191 | III. b. 5. B. i. Describe the methods and factors the eligible agency will use to distribute title II funds. |
| `or-title-ii-plan-b5b-ii` | 600476 | III. b. 5. B. ii. direct and equitable access ... |
| `or-title-ii-plan-a` | 614726 | a. Aligning of Content Standards |
| `or-title-ii-plan-b` | 615011 | b. Adult Education and Literacy Activities (Section 203 of WIOA) |
| `or-title-ii-plan-c` | 615296 | c. Corrections Education and other Education of Institutionalized Individuals |
| `or-title-ii-plan-d` | 615581 | d. Integrated English Literacy and Civics Education Program |
| `or-title-ii-plan-e1`, `e2` | 615866, 616151 | e. 1 required and e. 2 permissible State Leadership Activities (section 223) |
| `or-title-ii-plan-f` | 616436 | f. Assessing Quality |
| `or-title-ii-plan-indicators` | 618146 | Adult Education and Literacy Program Performance Indicators (a table with a footnote) |
| `or-title-ii-plan-forms` (G4) | 616721, 617006, 617291, 617576, 617861 | certifications, assurances, authorizing representative, Section 427 assurance and its pointer |

The spec's rule that a Title II fixture precedes any Title II document is met by `tests/oregon/test_oregon_title_ii_plan.py` and its
five real-byte fixtures. No node prints `Narrative not saved yet.`; the refusal is tested with the portal's own markup.

**G5.** The authorizing representative's name and email print in node 617291 and are kept as published (`Donna Lewelling`,
`ABS State Director`).

**G6, the pasted-prompt scan.** For each of the 15 nodes the answer was compared with its federal prompt (the node's
`plan-description` block plus its heading) by eight-word sequences. No Oregon answer pastes its prompt as a block; every overlap is a run of statutory wording, so the answers are mirrored whole and the runs recorded here. The overlaps found: item (d)
quotes the 25 words of the IELCE purpose, which the answer cites from the statute (`to prepare adults who are English language
learners for, and place such adults in, unsubsidized employment ...`); item (c) shares two statutory phrases (8 and 10 words);
item (b) shares five runs with its prompt (re-measured after review: 24 or 25 shared eight-word sequences depending on how punctuation is tokenised; the runs are 8, 8, 9, 10 and 25 to 27 words, the longest being the section 203 list of activities, `adult education, literacy, workplace adult education and literacy activities, family literacy activities, English language acquisition activities, integrated English literacy and civics education, workforce preparation activities`, the others being the integrated education and training wording, `the considerations specified in section 231(e) of WIOA`, and a purpose clause) and item (f) one 8-word phrase. Those are quotations of law inside the state's own text and are mirrored whole.
The forms (616721, 617006) print the federal wording `The State Plan must include` with the state's `Yes` answers; the representative
node's long prompt (3,437 characters of instructions) is not in the answer. Washington (corpus 1) had pasted prompts; Oregon has none.
The mirror holds the answers whole, and the reader's notes say the federal prompt is not read.

Stale wording in the state's own answer is mirrored as published: item (b) still refers to the 2022 competition and to the
Unified State Plan. A soft hyphen (U+00AD) in node 616436 is in the page's bytes and is kept.

## 3. Found beyond note 04

- **ODE GED pages.** Two ODE resource pages and one FAQ are in (GED Option, in by subject). The ODE landing page and the
  statutes-and-rules page are index pages (`watch_only`). Four ODE forms are stubs (blank forms).
- **Corrections.** OAR 291-113-0005, 0010 and 0035 (Department of Corrections) are held; ORS 341.317, 341.441, 421.074, 421.081 and
  421.084. 0015, 0021 and 0030 go to other corpora (`left_out`).
- **Grant competitions.** Three open 2027-2032 RFAs. Nine attachments (application, budget template, certification sheet for each) are
  blank forms and templates: stubs.
- **IET Toolkit** (seven sections plus a combined file) is out under G3: the Policy Manual does not print the word toolkit, no plan
  node or seeded rule requires it. Only the Professional Development Plan lists it as a resource. Lift: an instrument that
  requires it.
- **Appendices A to K of the AHSD manual** are posted as 11 separate files and are held whole inside the manual (76 to 100 percent of
  each file's six-word sequences are in the manual). They were fetched once to apply G3 and are not seeded.

## 4. Stubs, by cause, with what lifts each

| Cause | Entries | Lift |
|---|---|---|
| blank form or template (spec: no blank forms) | 9 RFA attachments (A, E and F for each of three RFAs), 4 ODE forms | the owner decides to hold blank forms |
| third-party host | `or-abs-pd-handbook` (a Google Doc) | HECC posts it on oregon.gov, or the owner approves the host |
| a state's repost of a federal file, blank (R: labelled repost) | `or-nrs-federal-reporting-tables-2026-05` | the owner decides to hold reposted federal tables, or a filled state table is posted |

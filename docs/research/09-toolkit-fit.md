# 09 — Toolkit fit: what corpus 1's layout gives corpus 2, and what differs

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). No code was written or run. Corpus 1's files were read in a
fresh shallow clone of OregonAI/states-career-technical-education at commit `948e7eb` (2026-12-13 18:20 -0800).

## How to read this

- **F**: read in this pass (file in the clone, or page fetched), 2026-12-13.
- **UNVERIFIED**: not confirmed.

Corpus 1 claims are cited as `path` in that clone.

## Bottom line

1. **The layout carries over almost unchanged.** Corpus 1 is a corpus-toolkit corpus pinned to v1.41.0
   (`requirements.txt`), with a domain pack (`_meta/domain.yml`), one seed list per state (`_meta/sources/<state>.yml`),
   one hooks module per state (`src/states/<state>.py`), six content roots, and `scripts/gates.sh` and
   `scripts/regen.sh` (F). Corpus 2 needs the same shape with a different domain pack.
2. **One corpus-declared type swaps:** corpus 1 declares `perkins_plan` under `schema: doc_types` in
   `_meta/corpus.yml` (F). Corpus 2 would declare `title_ii_plan` the same way (03 §3). No toolkit change, as corpus
   1's note 09 found for `perkins_plan`.
3. **The biggest reuse risk is code that lives in corpus 1, not in the toolkit.** The DOL portal reader
   (`src/dol_portal.py`, 441 lines), the shared HTML tree reader (`src/html_reader.py`), the PDF helpers
   (`src/ingest_common.py`, `src/pdf_ligatures.py`, `src/pdf_pages.py`) and the Oregon ORS and OAR readers
   (`src/states/oregon.py`, 260 lines) would all be needed by corpus 2. Copying them makes multi-repo files, the
   problem the org already has with `federal_ids.py` across three repos. Corpus 1's own CLAUDE.md says "A feature
   another policy domain would need belongs in `OregonAI/corpus-toolkit`" (F). **Moving these readers into the
   toolkit before corpus 2 is scaffolded is the main open question.**
4. **The Perkins-specific pieces do not carry over:** the Perkins crosswalk (`_meta/perkins-crosswalk.yml`,
   `src/check_crosswalk.py`), the Plan Guide prompt list (`src/plan_guide_prompts.txt`) and the Perkins PDF heading
   logic (`src/perkins_pdf.py`). Title II plans come only from the DOL portal (07), so a PDF plan reader may not be
   needed at all.
5. **The domain pack is new content:** scope, inclusion test, a term list in place of `cte_terms`, tags (03 §4),
   and out-of-scope lines mirroring corpus 1's (08).

## 1. Reused unchanged

| Piece | In corpus 1 | Why it fits |
|---|---|---|
| Toolkit pin and corpus config shape | `requirements.txt` (corpus-toolkit v1.41.0), `_meta/corpus.yml` | Same archetype ("document"), same plugins (semantic search, model2vec model pinned by revision), same MCP fields |
| Content roots | `statutes`, `rules`, `executive-orders`, `policies`, `procedures` | Same instrument types (03 §3) |
| `erf_id` extra field | `mcp.extra_document_fields: [erf_id]` | Oregon ORS/OAR already in ERF (04 §6) |
| Seed list format and check | `_meta/sources/README.md`, `src/check_seed_list.py` | Same fields: id, url, format, citation, title, doc_type, jurisdiction, tags, stub, watch_only, slice, `left_out:` |
| Per-state hooks | `src/states/<state>.py`, "hooks only; never imports another state" (rollout playbook, corpus 1 issue #23) | Same |
| Gates and regeneration | `scripts/gates.sh`, `scripts/regen.sh` | Same |
| Corpus rules | spec, "Corpus rules" 1-10: seed list per state, official sources, stubs, provenance, in force only, access rules, check the bytes | Same; nothing in 02 contradicts them |
| Plan versioning | spec, "Perkins plans" 3: each year replaces the last under the same ids | Same (07 §3) |
| Rollout playbook | issue #23: waves, three at a time, one PR per wave, reconcile each official index row by row | Same, with corpus 1's lessons (§3) |

## 2. What differs

| Area | Corpus 1 | Corpus 2 |
|---|---|---|
| Plan type | `perkins_plan`; sources are DOL portal blocks for combined plans and the agency's own file for Perkins-only plans | `title_ii_plan`; **every** jurisdiction's source is the DOL portal (57 of 57, 06) |
| Plan unit | One document per Plan Guide block (II.A-II.D) | One per Title II node, forms merged (07 §4); owner decision |
| Prompt removal | `src/plan_guide_prompts.txt` and a heading-line rule for PDFs (spec, Perkins plans 2) | The portal holds prompt and answer apart; the answer element alone is enough (07) |
| Crosswalk | `_meta/perkins-crosswalk.yml`, keyed by statutory citation | Probably not needed: each Title II node is already one item. Owner decision |
| Term list | `cte_terms` decides whether a provision is CTE | A list of adult education terms (for example "adult basic education", "adult education", "high school equivalency", "GED", "English as a second language", "integrated English literacy and civics"); to be built from seed lists as corpus 1 did |
| Level tags | `level-secondary`, `level-postsecondary` and others | No level split; `youth-16-17` is the nearest (03 §4) |
| Federal frame | Perkins V (in federal-reference) | WIOA Title II and 34 CFR 463 (WIOA in federal-reference, E; 34 CFR 463 UNVERIFIED there) |
| Issuers per state | One eligible agency plus a college system | Often two agencies per state: Title II agency and HSE agency, or adult and K-12 for 16-17 year olds (03 §0, 04) |
| Hard hosts | fldoe.org, flrules.org (curl), rules.ok.gov, Kansas Regents, Texas and Colorado statute hosts (corpus 1 issue #11) | Add `govt.westlaw.com` (California CCR), `www.cde.ca.gov` (bot challenge), `iar.iga.in.gov` (script shell), `nrsweb.org`, `lincs.ed.gov` (02) |

## 3. What corpus 1 learned the hard way, applied here

| Lesson (corpus 1 source) | Implication for corpus 2 |
|---|---|
| Rollout issues were closed when files passed gates while stubs and missing classes remained (issue #121) | Write the "done" line per state as: Title II plan sections held, HSE statute and rule held, adult education policy or manual held, stubs only with true reasons |
| Mirrored text that is faithful to the bytes but not to the page: hidden OCR under screenshots, U+FB01 ligatures in a DOL portal source, a scan read by ClearScan, repeated `&amp;` escapes (issue #120) | The DOL portal reader must already write presentation-form ligatures as letters (issue #120 proposes this for `dol_portal`); check that fix before reuse. Policy manuals are Word-made PDFs (Oregon's is "Acrobat PDFMaker 26 for Word", 02) and should extract cleanly; scanned HSE rules need a conversion note |
| A 200 is not proof: firewall pages, soft 404s, landing pages (note 06; spec, Corpus rules 10) | Same check; 02 met a redirect to a bot challenge (CDE) and a script shell (IAC) that both answer 200 |
| Outside asks and counsel (issue #11) | Corpus 2 adds: whether a state repost of a federal NRS file may stand in for it; vendor HSE pages out by type |
| Blocked hosts become stubs, with no workarounds; content signals honoured (playbook #23) | Same |

## 4. Open questions

1. **Shared readers.** Move `dol_portal.py`, `html_reader.py`, the PDF helpers and the Oregon ORS/OAR readers into
   corpus-toolkit before scaffolding corpus 2, or copy them (and accept multi-repo files)? Recommended: toolkit.
2. **Crosswalk.** Does corpus 2 need a Title II crosswalk, given that the portal already cuts by item?
3. **Term list.** Build the adult education term list from the pilot seed lists, as corpus 1 did?
4. **Two issuers per state.** Does `issuing_body` suffice to tell the Title II agency from the HSE agency, or is a
   tag wanted? (Corpus 1 note 09: only `tags`, `doc_type`, `jurisdiction` and `issuing_body` are filters.)
5. **Pin.** Start at the toolkit version corpus 1 pins (v1.41.0) or the latest release? Not checked which is newest.

## Sources

All 2026-12-13, from the shallow clone of https://github.com/OregonAI/states-career-technical-education (commit
`948e7eb`): `CLAUDE.md`, `_meta/corpus.yml`, `_meta/domain.yml`, `_meta/sources/README.md`, `_meta/sources/oregon.yml`,
`src/states/oregon.py`, `src/dol_portal.py`, `requirements.txt`, `docs/spec.md`, `docs/research/07-plan-structure.md`,
`docs/research/09-toolkit-fit.md`; issues #11, #23, #120, #121 (via `gh`).

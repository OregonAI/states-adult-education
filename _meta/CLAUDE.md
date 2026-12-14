# _meta: the domain pack and the seed list

`domain.yml` (scope, inclusion test, term list, tags, document types) and `corpus.yml` (toolkit configuration) are written from the
approved spec (`../docs/spec.md`, "`_meta/domain.yml`" and "Architecture"). Where this file and the spec differ, the spec wins and
this file is corrected in the same PR. `semantic-model.manifest.json` is the owner's pin of the embeddings model (corpus 1's), read by the
Dockerfile's embeddings stage; do not edit it.

- `domain.yml` carries the tags and `instrument_types` the seed-list check reads; a new tag, type or term is the owner's to approve
  (a term is added in the PR whose seed entry needs it). There are no `level-*` tags.
- `corpus.yml` declares `title_ii_plan` and `grant_competition` under `schema: doc_types` (`verbatim: true`), the six content roots, the
  three semantic keys under `plugins:` (where the toolkit reads them) and `erf_id` under `mcp.extra_document_fields`, never under
  `plugins:` (Hard rule 12). `source_manifest_path` is `null` while `sources/` holds no state file: **the first state's PR sets it to
  `"_meta/sources"`** (`tests/test_corpus_config.py` fails if a state file exists and it is still null).

## Seed list (`sources/<state>.yml`)

- **One file per state; the file name is the `jurisdiction`.** A new state is a new file; the other
  states' files do not change.
- **A file has `sources:` (the entries) and `left_out:`** (a list of `text:` items: what was seen on an
  official page and not seeded, with the reason).
- **An entry exists before its document does.** Propose entries in a PR. An agent may fetch what the proposed
  seed list names, through the fetcher, and the owner's merge approves the list and the documents together
  (owner ruling 2026-12-14). Nothing the seed list does not name is fetched.
- **Find every instrument, then list it.** The order of search for this domain (Title II plan sections,
  adult education and high school equivalency statutes and rules, agency policy, the manuals and other
  sub-statutory documents the owner ruled in, grant competitions, and the index page for each) is fixed by
  the spec. Reconcile each official index row by row: every row ends as an entry, a stub or a `left_out:`
  item with the reason.
- **Scope is the owner's decisions 3 to 6 and the rulings of 2026-12-14** (`../docs/research/10-owner-decisions.md`):
  what is in, what is out, and the unit of a plan document. Where a ruling differs from a decision, the ruling
  governs (HSE rules for 16-17 year olds, and statutes on the education of adults in custody, are in by subject).
  Apply them; do not widen them in a seed list.
- **Every id starts with the state's USPS code:** `<code>-`, or `watch-<code>-` for a watched index page,
  so states built in parallel cannot collide.
- **Each entry carries:** `id`, `url` (the official source), `format` (declared, never inferred),
  `citation`, `title`, `doc_type`, `jurisdiction`, `tags`, `why_relevant`.
- **`doc_type` and `tags` take only the values in `domain.yml`.** A seed id may not be a key of `ingest_common.RESTORED_SNAPSHOTS`
  (corpus 1's restored ids; the check refuses it).
- **Citations and URLs are copied from the source page you fetched.** A candidate from a research note,
  a tracker or a search is a lead to confirm at the official site.
- **Stub** an instrument that is not public, is out by type (agreement, blank form) or whose host refuses
  an honest fetch: `stub: true` and a `stub_reason` that names what would lift it. A stub is a seed entry
  with no document file.
- **Index pages** are `watch_only: true` entries.
- **In force only.** A replaced instrument is removed with its document in the same PR.

## Other files

- `snapshots/` holds what the source served, written by the ingester. Never edit.
- `templates/` holds the document template (`document.md`) and the `llms.txt` template, which `src/build_llms.py` fills with the states in `sources/`.
- Generated files (`graph.json`, `../STATUS.md`, `../llms.txt`, `../CHANGELOG.md`) are rebuilt by
  `scripts/regen.sh`. Regenerate; never edit.
- **No `eval/` folder** (`../CLAUDE.md`, Hard rule 10). Corpus 1 has one; this corpus does not copy it. `ligature-clearances.yml` is
  not carried either: its records are clearances of corpus 1's PDFs; the reader treats an absent file as none.

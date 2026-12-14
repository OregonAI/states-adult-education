# _meta: the domain pack and the seed list

Nothing here is written yet. `domain.yml` (scope, inclusion test, term list, tags, document types) and
`corpus.yml` (toolkit configuration) are written from the approved spec, not before it. The rules below are
corpus 1's, kept because the spec is expected to carry them over; where the spec differs, the spec wins and
this file is corrected in the same PR.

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
- **`doc_type` and `tags` take only the values in `domain.yml`.**
- **Citations and URLs are copied from the source page you fetched.** A candidate from a research note,
  a tracker or a search is a lead to confirm at the official site.
- **Stub** an instrument that is not public, is out by type (agreement, blank form) or whose host refuses
  an honest fetch: `stub: true` and a `stub_reason` that names what would lift it. A stub is a seed entry
  with no document file.
- **Index pages** are `watch_only: true` entries.
- **In force only.** A replaced instrument is removed with its document in the same PR.

## Other files

- `snapshots/` holds what the source served, written by the ingester. Never edit.
- `templates/` holds the document template once the spec fixes the frontmatter.
- Generated files (`graph.json`, `../STATUS.md`, `../llms.txt`, `../CHANGELOG.md`) are rebuilt by
  `scripts/regen.sh`. Regenerate; never edit.
- **No `eval/` folder** (`../CLAUDE.md`, Hard rule 10). Corpus 1 has one; this corpus does not copy it.

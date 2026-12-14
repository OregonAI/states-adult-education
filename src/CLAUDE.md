# src: this domain's ingester and checks

No code yet. It starts after the spec and the build plan are approved. These rules are corpus 1's and
apply from the first file.

- **Test first.** Write the failing test in `tests/`, watch it fail, then write the code. Tests fake the
  network.
- **Use the toolkit's primitives:** `Fetcher` for fetching, `record_snapshot` for snapshots and hashes,
  `write_document` for documents.
- **One module per state: `src/states/<state>.py`**, found by name (no registry to edit). It defines only
  the hooks the state needs. It imports from the shared modules and the toolkit, never from another state.
- **Shared readers are copied from corpus 1 for the pilot** (owner decision 1), not rewritten and not
  imported across repos. For each copied file: copy it with its tests and fixtures it needs, add a header
  naming the corpus 1 commit, and copy the matching paragraph of corpus 1's `src/CLAUDE.md` here, because
  that paragraph is the reader's contract (what it refuses, what it writes that is not literal page bytes).
  Do not change a copied reader's behaviour here: a fix is an issue on corpus 1 and on the toolkit move.
- **Framework files are copied and adapted** (owner ruling 2026-12-14): the seed-list check, the gate script and
  CI, the ingest flow (`ingest.py`, `states/__init__.py`) and the `build_*.py` files are not readers. Copy each
  from corpus 1 with a header naming the corpus 1 commit, adapt it to this domain, and list every change in
  `docs/spec.md` (section "Shared code"). A change not on that list is not made. The readers are not on it.
  Word and Excel files are read by the toolkit (`corpus_toolkit.docx_to_text`, `xlsx_to_text`) and are not
  copied.
- **A reader refuses what it cannot read with certainty** (a scan with no text layer, a legacy `.doc`,
  undecodable bytes, a doubtful column layout); the entry is then a stub. There is no OCR.
- **Fetch honestly:** everything through `ingest.make_fetcher`. A host that still refuses is an error to
  report, and the entry becomes a stub.
- **Per-source cleanup lives in the state's `to_text` hook**, one function per source format, each with a
  test built from a real snapshot in `tests/<state>/` (fixtures in `tests/fixtures/<state>/`).
- **Every generated file has a `--check` mode** and a step in both `scripts/gates.sh` and CI, and is
  rebuilt by `scripts/regen.sh`.
- **A check must be able to fail.** Prove it by running it once against a broken input, and keep that
  proof as a test.
- **Pin every dependency exactly** in `requirements.txt`, with the reason.
- **Shared tests do not pin today's counts.** A state's PR adds files only.
- Search, filters, `compare` and `coverage` are toolkit features: build them in `OregonAI/corpus-toolkit`
  and move this repo's pin (the pin is the owner's).

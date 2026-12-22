# 12: Framework adaptations (the scaffold PR)

Written 2026-12-14 with the scaffold (docs/spec.md, "Pilot and build order", step 1). It lists **every** change from corpus 1's file
(`OregonAI/states-career-technical-education` at `a4bc969`, read-only checkout) in each framework file this repo carries, what is
copied unchanged, and what is not carried. Spec references are to `docs/spec.md`; rows of "Shared code" are written as SC. A
change not on this list was not made. Copied readers and their tests and fixtures are in `src/COPIED.md` with the sha256 of
corpus 1's bytes; `tests/test_copied_readers.py` fails on any difference.

## 1. Copied unchanged (not adaptations)

`src/html_reader.py`, `src/dol_portal.py`, `src/pdf_pages.py`, `src/pdf_ligatures.py`, `src/perkins_pdf.py`, `src/ingest_common.py` (accepted
ruling, SC; its `RESTORED_SNAPSHOTS` table stays, corpus 1's seven ids, and `check_seed_list.py` refuses each as an id here) and
`src/states/__init__.py` (SC: "None; copied unchanged"). Each has one added first line, a comment naming the corpus 1 file and commit;
every byte after it is corpus 1's. The spec asks for that header on each copied reader (SC; CLAUDE.md, Hard rule 3), so the header is
the one added line, and `src/COPIED.md` records the sha256 of corpus 1's whole file, which the bytes after the header must hash to.
`perkins_pdf.py` is copied because `pdf_pages.py` and `states/__init__.py` import it (SC); it holds Perkins-plan code this corpus has
no use for yet, and it is carried only for that reason.

Copied byte for byte with no header (they have no place for one or carry no logic): `.github/workflows/scheduled.yml`,
`publish-index.yml`, `codeowners-validate.yml`, `.github/CODEOWNERS`, `.github/pull_request_template.md`,
`.github/scripts/check-codeowners-paths.py`, `renovate.json`, `_meta/semantic-model.manifest.json` (the owner's pin: corpus 1's model and
revision, SC "Serving"), `tests/test_fetch_identity.py`, `tests/test_build_llms.py`, `tests/test_build_changelog.py`, `tests/test_erf_id.py`.

## 2. Adapted framework files

| File | What changed from corpus 1's | Why | Spec |
|---|---|---|---|
| `src/check_seed_list.py` | (a) The rule that every non-watch entry carries a `level-*` tag is removed. (b) The rule that a `perkins_plan` carries every level tag is removed. (c) New: an entry whose `id` is a key of `ingest_common.RESTORED_SNAPSHOTS` is refused, with a message saying why (this adds `sys.path` setup and one import so the script runs as `python3 src/check_seed_list.py`). (d) Docstring and two comments no longer name Perkins, ED's portal or a state. (e) First-line header. The allowed `doc_type` values and tags were already read from `domain.yml`, so they are now the six types and 14 tags with no code change. | No levels and no `perkins_plan` here; `ingest_common.py` is unchanged, so corpus 1's restored ids could stamp a document here with corpus 1's provenance | SC row `check_seed_list.py`; Open table, row "ingest_common" |
| `src/ingest.py` | First-line header only; corpus 1's later fix for its #151 (what was held is read from the committed raw file) is carried too, its comments saying "corpus 1's #151". `make_fetcher` is byte-identical to corpus 1's (`Fetcher(config, curl_on_challenge=True)`, as shipped). The six types and their roots come from `_meta/corpus.yml` (`config.expected_root_for`), so no `doc_type` set is in the file to change; the docstring already says "official state sources" and names no domain | The flow is shared; the types and roots are configuration | SC row `ingest.py`; Access |
| `src/build_graph.py`, `src/build_llms.py`, `src/build_changelog.py` | First-line header only (after the shebang in `build_graph.py`). No corpus name, id or wording is in any of the three; the corpus name enters through `_meta/templates/llms.txt` and `corpus.yml` | Generated files keep their `--check` modes | SC row `build_*` |
| `scripts/gates.sh` | The `crosswalk` and `analyst questions` steps removed; header comment names corpus 1's commit | This corpus has neither (Hard rule 10) | SC row `gates.sh` |
| `.github/workflows/ci.yml` | The two same steps removed from the `generated` job; `lychee` exclusions are this corpus's six content folders (`statutes rules policies procedures title-ii-plans grant-competitions`), not corpus 1's (`executive-orders`, `perkins-plans`); header comment | Same | SC row `ci.yml` |
| `scripts/regen.sh` | Header comment only | Rebuilds the generated files | SC row `regen.sh` |
| `.github/workflows/image.yml` | The repo name in one comment (the image name `<repo>-mcp` is read from the repository by the reusable workflow) | Corpus name | none listed: a name only |
| `Dockerfile` | Names, mount path (`/states-adult-education/mcp`, spec "Serving") and `--public-hostname` unchanged; `ENV MIN_DOCS=1` instead of 1600 with its comment (the scaffold holds no document, so an image with none is unhealthy and is not rolled out; the first state's PR sets the floor below the count it holds); two corpus 1 byte counts dropped from comments; header | Corpus name and path; the floor cannot exceed what the tree holds | Serving; R53 |
| `.dockerignore` | Comment block on the snapshots rewritten without corpus 1's counts (no snapshots yet); patterns unchanged | Same | none listed: a comment |
| `.gitignore` | Corpus 1's, less its `_meta/tls-chain` exception (no TLS supplement here) and one comment naming `eval_questions.py`; `.pytest_cache/` (a line already on this repo's main, not in corpus 1's file). Corpus 1 ignores `.venv` without a slash; this repo's main had `.venv/`, which does not match a symlink, so the corpus 1 form is used | Corpus 1's file is the toolkit's convention | none listed |
| `_meta/templates/document.md` | `corpus:` is `states-adult-education` | Corpus name | SC "Architecture" |
| `_meta/templates/llms.txt` | New text for this domain, with corpus 1's `@@STATES@@` token and its six-folder list updated | Corpus name and folders | Architecture |
| `_meta/corpus.yml`, `_meta/domain.yml`, `_meta/sources/README.md` | New for this domain, from the spec's text; corpus 1's keys kept: `source_manifest_path: null` until the first state, `plugins:` for the three semantic keys only, `mcp.extra_document_fields` | The spec | "_meta/domain.yml", Architecture |
| `requirements.txt` | Identical to corpus 1's: toolkit v1.41.0 with `[mcp,semantic,xlsx]`, `pytest==9.1.1`, `pypdf==7.2.0` (needed by the copied `pdf_ligatures.py`). No pin was unneeded | Hard rule 11 | Serving |
| `CHANGELOG.md`, `changelog.d/shared-scaffold.md` | New: the header and one `Added` fragment | Generated from fragments | SC row `build_*` |

New, with no corpus 1 counterpart: `pytest.ini` (one line, `testpaths = tests`, which makes the repo-root `conftest.py` load), the repo-root
`conftest.py` and `tests/not_carried.py` (section 4), `src/COPIED.md`, `tests/test_copied_readers.py`, `tests/test_not_carried.py`,
`tests/test_content_roots.py`, `tests/test_build_graph.py`, and this file.

## 3. Adapted tests

The copied reader tests are corpus 1's bytes (section 4). These shared tests were copied and changed; each states its changes in its docstring.

| Test file | What changed | Why |
|---|---|---|
| `tests/test_domain.py`, `tests/test_corpus_config.py`, `tests/test_template.py`, `tests/test_requirements.py` | Rewritten for this domain: literals from the spec (14 tags, 6 types, 14 terms, out list; model and revision; both declared types; `erf_id` under `mcp:`, never `plugins:`; no `_meta/eval/`, no crosswalk, no `executive_order`) | SC row `test_corpus_config`, `test_domain` |
| `tests/test_check_seed_list.py` | Level and all-levels tests replaced by "no level rule" tests; domain types and tags are this corpus's; new tests for the restored-id rule (each of the seven ids, as a document, a stub and a watched page; a new table key is refused too); the tests that read corpus 1's real seed files (`real()`, Connecticut, Illinois, Maryland, South Carolina, Arkansas, Louisiana, Tennessee, Ohio, Pennsylvania entries) are rewritten over synthetic addresses of the same shapes (spaces, parentheses, `%20`, a final full stop) | SC row `test_check_seed_list`; no corpus 1 seed files here |
| `tests/test_gates_parity.py` | One test added: neither dropped gate can come back unnoticed (and the parity check is shown to report one added to either side) | SC row `gates.sh`, `ci.yml` |
| `tests/test_ingest.py` | Plan type `title_ii_plan` and folder `title-ii-plans`; this domain's tags; the six types in the identity test; a grant-competition document through the toolkit gates; the test that spliced a byte into corpus 1's Washington snapshot now uses a throwaway state and a synthetic page | Corpus 1's snapshots are not held |
| `tests/test_ingest_refetch.py` | Tags only (the tag `providers` in place of corpus 1's `program-approval` and `level-postsecondary`); the two tests on the ligature-only PDF republish and on a hook that writes the raw file itself are carried with their helpers (`ligature_pdf`, `PDF_SRC`, `consistent`, `MARKUP_A`/`MARKUP_B`) as corpus 1 wrote them; the test that took one real entry per format from corpus 1's seed list and snapshots now builds one per format from this repo's fixtures (a PDF and a Word file) and a small page and workbook, and ingests each to record the baseline | Same |
| `tests/seedutil.py` | `make_corpus` sets `source_manifest_path` in its temporary copy of `corpus.yml` | The repo's own is `null` until the first state (`test_corpus_config.py`) |
| `tests/test_xlsx_ingest.py` | Four tests that read corpus 1's committed workbooks (NJDOE's credential list and CIP chart, ODE's IRC list, Kentucky's certification list) are not carried; the toolkit tests its own reader | Those files are not held here |
| `tests/test_image.py` | Corpus id and mount path; this corpus's folders; the document-floor test accepts a floor of 1 with no document and never one above the tree's count (and is shown to fail on a zero floor and on one too high); the server-from-the-image test adds one synthetic document to its temporary copy of the context | The tree holds no document; corpus 1 ran over 1,800 |
| `tests/test_image_workflow.py` | `REPO` constant | Corpus name |
| `tests/test_no_replacement_characters.py`, `tests/test_no_leading_space_before_a_table_pipe.py` | This corpus's six folders; corpus 1's `assert files` / `assert docs` is kept from the first state file on (once `_meta/sources/*.yml` exists, an empty scan is an error; before it the scaffold holds none); corpus 1's four named exceptions dropped; each shown able to fail on a temporary tree | The scaffold holds no document |
| `tests/test_states.py` | Copied unchanged | |

## 4. Not carried

- `_meta/eval/`, `src/eval_questions.py`, `tests/test_eval_questions.py`, `src/plan_guide_prompts.txt`, any questions file (Hard rule 10; SC).
- The Perkins crosswalk (`_meta/perkins-crosswalk.yml`), `src/check_crosswalk.py`, `tests/test_perkins_crosswalk.py`, and the `crosswalk` gate (SC).
- Every state module (`src/states/<state>.py`), `tests/<state>/` of corpus 1, its `tests/fixtures/<state>/` folders other than `alaska/` and `new-york/` (those two are carried and hash-checked, being read by copied tests), and `src/states/oregon.py`: the spec carries the Oregon module in at step 2 ("Oregon end to end"), not in the scaffold (SC, "State modules").
- `_meta/ligature-clearances.yml`: its records are sha256 clearances of corpus 1's own PDFs. `pdf_ligatures.load_clearances` returns none when the file is absent; a clearance is added here only from evidence about a PDF this corpus holds.
- `_meta/tls-chain/` and `tests/test_tls_chain.py`: supplements for hosts of corpus 1's states.
- `tests/test_restored_snapshots.py` and `tests/test_state_readers_decode_strictly.py`: both read corpus 1's restored snapshots and state modules. The reader contract the second tests (an undecodable byte is refused, never replaced) is kept by `tests/test_html_reader.py` and the throwaway-state test in `tests/test_ingest.py`.
- `tests/test_pdf_ligature_held_pdfs.py`: it reads every PDF held in corpus 1's `_meta/snapshots` and its District of Columbia module. Corpus 1's check that a held PDF is proven or cleared arrives with the first PDF held here.
- `CONTRIBUTING.md`, `STATUS.md` as corpus 1 wrote them (this corpus's `STATUS.md` is generated).

### Tests of the copied files that are skipped by name

The copied test files are corpus 1's bytes. 43 of their tests read a document, a seed file or a state module of corpus 1 that this corpus does not hold, so they cannot pass here. They are skipped by name, each with its reason shown by `pytest -rs`, in `tests/not_carried.py` (loaded by the repo-root `conftest.py`); `tests/test_not_carried.py` fails if an entry is not a real test, has no reason, or is missing from this list, and shows that a listed test is skipped and an unlisted one runs. None was edited or deleted. A document or state module added here later that makes one runnable lifts its entry in the same change.

**`tests/test_dol_portal.py`**: reads corpus 1's Perkins plan block snapshot or seed file (_meta/snapshots/<id>.html, _meta/sources/<state>.yml), which this corpus does not hold.

- `test_without_a_prompt_rule_every_word_of_the_answer_is_kept`
- `test_a_block_is_the_names_the_page_prints_then_the_states_narrative`
- `test_a_prompt_rule_drops_the_prompt_the_state_pasted_and_keeps_the_states_own_words`
- `test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-b]`
- `test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-c]`
- `test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[de-perkins-plan-d]`
- `test_the_stream_reader_reads_the_answer_as_lines_with_the_page_title_first[id-perkins-plan-a]`
- `test_a_short_line_of_the_states_own_text_is_not_dropped_with_the_prompt_lines_around_it`
- `test_a_numbered_item_of_the_states_keeps_its_number_from_the_portals_list_start`
- `test_a_heading_the_state_set_in_bold_is_kept_though_its_words_are_a_title_of_the_plan_guide`
- `test_the_guides_item_titles_pasted_with_their_label_are_still_left_out`
- `test_a_bullet_of_the_states_own_that_begins_in_the_guides_words_is_kept_whole`
- `test_the_guide_item_labels_the_state_typed_before_its_prompts_do_not_hide_them`
- `test_a_footnote_number_the_state_typed_before_the_guides_footnote_does_not_hide_it`
- `test_the_words_a_state_set_before_a_pasted_text_box_are_dropped_with_it_when_they_read_on_into_it`
- `test_a_heading_the_state_numbered_in_its_own_outline_is_kept_though_it_reads_on_into_the_guides_prompt`
- `test_a_page_that_declares_iso_8859_1_is_read_as_windows_1252_as_browsers_do`
- `test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[sd-perkins-plan-c]`
- `test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[tx-perkins-plan-b]`
- `test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[tx-perkins-plan-c]`
- `test_a_block_that_prints_guide_wording_in_its_body_stays_a_stub_and_its_reason_names_the_lines[va-perkins-plan-c]`
- `test_a_prompt_the_state_retyped_with_career_technical_education_for_cte_is_dropped`
- `test_a_short_heading_that_spells_cte_out_is_not_taken_for_a_prompt`
- `test_a_prompt_of_another_block_pasted_into_the_answer_is_dropped`
- `test_the_guide_prompts_the_reader_knows_are_the_ones_the_held_portal_pages_print`
- `test_a_paragraph_whose_every_sentence_is_a_sentence_of_the_prompt_is_dropped_though_the_state_added_one`
- `test_pennsylvania_block_c_still_carries_the_reserve_funds_prompt_so_it_stays_a_stub`
- `test_a_lifted_block_holds_no_reserve_funds_prompt[oh-perkins-plan-d]`
- `test_a_lifted_block_holds_no_reserve_funds_prompt[pa-perkins-plan-b]`
- `test_a_block_the_reader_now_reads_clean_is_a_document_and_holds_no_long_run_of_the_guides_words[oh-perkins-plan-d]`
- `test_a_block_the_reader_now_reads_clean_is_a_document_and_holds_no_long_run_of_the_guides_words[pa-perkins-plan-b]`

**`tests/test_pdf_columns.py`**: reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold.

- `test_a_two_panel_page_is_the_panel_rules_alone`

**`tests/test_pdf_columns_checks.py`**: needs corpus 1's Missouri state module and snapshots (_meta/snapshots/mo-5-csr-20-200-160.pdf), which this corpus does not hold.

- `test_missouri_refuses_a_chapter_whose_clearance_is_gone`

**`tests/test_pdf_ligature_glyphs.py`**: needs corpus 1's district-of-columbia state module (LIGATURE_HOLES), which this corpus does not hold.

- `test_pdf_to_text_refuses_a_pdf_with_such_a_glyph`
- `test_pdf_to_text_reads_it_when_the_caller_proves_the_glyph`

**`tests/test_pdf_panels.py`**: reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold.

- `test_the_two_lists_are_read_one_after_the_other_each_top_to_bottom`
- `test_no_line_joins_a_program_of_one_list_with_the_other`
- `test_a_title_that_wraps_stays_beside_its_code_in_its_own_list`
- `test_the_full_width_title_is_read_first_and_the_headers_of_both_lists_are_kept`
- `test_the_page_keeps_every_letter_and_digit_that_pdftotext_prints_and_adds_none`

**`tests/test_pdf_tool_output.py`**: needs corpus 1's district-of-columbia or wisconsin state module, which this corpus does not hold.

- `test_output_that_is_not_utf8_is_refused_and_never_replaced[wisconsin raw reader]`
- `test_output_that_is_not_utf8_is_refused_and_never_replaced[district-of-columbia raw page]`

**`tests/test_perkins_pdf.py`**: reads corpus 1's South Carolina snapshot (_meta/snapshots/sc-scde-perkins-v-nontraditional-programs.pdf), which this corpus does not hold.

- `test_a_page_the_shared_reader_would_repair_is_refused_not_published_unrepaired[path1-two panels side by side]`

## 5. Points the owner may want to rule on

1. **The header line on the copied readers.** The spec says "copied unchanged" and also "each with a header naming the corpus 1 commit".
   This scaffold reads both as: one comment line added at the top, nothing else touched, with corpus 1's hash recorded and tested.
   If the owner wants the files byte for byte with no header, delete line 1 of each, and the test's `HEADER` check, and keep the
   recorded sha256 (they then compare to the whole file).
2. **`MIN_DOCS=1`** in the Dockerfile (section 2). The first state's PR raises it.
   **The image cannot be built with no document.** Built 2026-12-14 from a clean clone of this branch: the model fetch (stage 1) passes,
   then `corpus-build-semantic-index` stops with `no embeddable text found in 0 document(s)`. The same Dockerfile built to the end, and
   its image was removed, in a clean clone with one synthetic document added (uncommitted). So `image.yml` (it builds after `ci` passes on a push
   to `main`) would fail on the merge of this PR and stay red until the first state's PR merges; no image is built or promoted meanwhile. The
   toolkit's refusal is the right behaviour for a server; whether to leave the workflow red, or to disable it until the first state, is the owner's.
3. **`src/states/oregon.py`** is not copied by this PR; the spec's "State modules" paragraph carries it in with step 2.
4. **The skipped tests** (section 4) are a standing list; the alternative is to bring the corpus 1 snapshots they read into the repo as fixtures, which means editing the copied tests' paths.

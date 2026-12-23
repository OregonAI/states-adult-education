# Files copied from corpus 1

Copied from `OregonAI/states-career-technical-education` (corpus 1), first at commit `a4bc969` (the commit current on the day of the
copy, as `docs/spec.md` "Shared code" names it) and refreshed at `a693ccf` (corpus 1 PR #155). The PDF and HTML format readers
(`html_reader.py`, `pdf_pages.py`, `pdf_ligatures.py`, and the PDF reading in `ingest_common.py`) are no longer copied: they are the
toolkit's (`corpus_toolkit.html_reader`, `pdf_pages`, `pdf_ligatures`, `pdf_to_text`; corpus-toolkit#267, released in v1.42.0), with their
tests, their fixtures and their contract (`docs/format-readers.md` there). One more file was copied later: `open_law_xml.py`, the reader of the Open Law XML that Maryland's Division of State Documents and the
Council of the District of Columbia publish as their bulk downloads, at corpus 1's commit `e71e4d0` (the last commit of corpus 1's
branch `feat/official-bulk-copies` that changed it; the branch was not yet merged on the day of the copy, so that commit may not survive
corpus 1's squash merge: the sha256 below is what identifies the bytes), by the owner's ruling of 2026-12-16 (`docs/spec.md`, Corpus
rules 15). Its test and the real files the test reads came with it. Each copied file is **unchanged** from corpus 1's (owner decision D1; ruling G11). Each file's first line is a
header naming its corpus 1 file and commit; every byte after that line is corpus 1's. The sha256 below is the hash of corpus 1's
whole file, which is what the bytes after the header must hash to. `tests/test_copied_readers.py` checks all of them, so a
local edit fails the gate. A defect found in one of these files is an issue on corpus 1, never an edit here; a defect in a format reader is an issue on the
toolkit. The contracts of the copied files are the matching paragraphs of `src/CLAUDE.md`.

The tests and fixtures these files need were copied with them (`tests/test_dol_portal.py`, `tests/test_perkins_pdf.py`,
`tests/test_pdf_clearances.py`, `tests/test_pdf_tool_output.py`, `tests/conftest.py`, `tests/fixtures/pdf-pages/`, `tests/fixtures/shared/`);
where one is not carried or differs, `docs/research/12-framework-adaptations.md` says so.

| File | Corpus 1 commit | sha256 of corpus 1's file |
|---|---|---|
| `dol_portal.py` | a693ccf | 889e567fea3d745fb97727214c9919584ad2198169edc976d71c280a359f457d |
| `perkins_pdf.py` | a693ccf | 56983023ee3e3febf68e02f7dc0c7d8010e1f0513dd7c50bcb0227122c21a73e |
| `ingest_common.py` | a693ccf | 43acc8314049a5ddade2fad3dcf5f9806328944d514c7234b51c372f1b177f12 |
| `states/__init__.py` | a693ccf | 91fbd360f064f7d9b82ca760ceee4347fbee87413f9a56662f78e9388b9a87dc |
| `open_law_xml.py` | e71e4d0 | 91be2e481f6865b4354c0f8857929f90155080f679a13bd2ccb6d445979aa8b7 |

## Adapted, not copied: `states/oregon.py`

`src/states/oregon.py` began as a copy of corpus 1's file at `a4bc969` and is this corpus's own file: it gains the agency-page reader and the merged-forms snapshot hook. It is therefore not a row of the table above (that table
is the files that stay byte for byte corpus 1's). Its first line names the commit it came from and the note that lists every
change and why (`docs/research/oregon-title-ii-and-sources.md`); the nine functions it keeps from corpus 1 are
hashed, as source text, by `tests/oregon/test_oregon_adapted_file.py`, so an edit to one of them fails the gate.

## Tests and fixtures

Corpus 1's bytes at `a693ccf`, with no header line (a test file or a fixture is not edited here; `tests/test_not_carried.py`
skips by name, with a reason, the tests that need a document or state module this corpus does not hold).

| File | sha256 of corpus 1's file |
|---|---|
| `tests/conftest.py` | 69697e1799b52cb4bcc3f1b078e8918334c8d24a8aea92be138496ffdab659e3 |
| `tests/test_dol_portal.py` | 66f58c6751fecc673272bef9a8193b8c8453d7eddc8fd67d9a9aa5222bd42b24 |
| `tests/test_perkins_pdf.py` | b957479e06e5b8130b10cb5b70679050f434393eedfcc6d8a3a3e9b429e18f71 |
| `tests/test_pdf_clearances.py` | 4704ddf2769050bbed0c462ea22592e4ad6bcdf41c9b9c3d122daac3c2edf204 |
| `tests/test_pdf_tool_output.py` | beb10d9c2dcf4a5aa0a94b56d02be324dd397f3f5b3042ca89e26839a9443422 |
| `tests/test_open_law_xml.py` | b44f42cf0e471f8358f9eddc3379f833876df574be25a0c7c5950c658d48d975 |
| `tests/fixtures/pdf-pages/al-cos-hosp-2024-page-5.pdf` | 8bfad8dfe6bdc0ef0a7cebe09440926c00244b3eb0d60f1e67384af64f05a3a2 |
| `tests/fixtures/pdf-pages/co-pathways-page-21.pdf` | 21faefa94436da9b74bfb07fd6119911fb4c76d0e78b1cab900f7460e1a8af1c |
| `tests/fixtures/pdf-pages/dc-plan-page-48.pdf` | 70d88764be4084f40bd0c80cd17c79592af2701313c022931d08342c332482bc |
| `tests/fixtures/pdf-pages/mo-csr-200-page-3.pdf` | fbbae4b67be20ca961a588bb14baef30f4ded22f6d14f55588490fd6cb24ad70 |
| `tests/fixtures/pdf-pages/mo-csr-200-pages-3-4-3-4.pdf` | 8e1bd56f76b54486c964a4b8ca95f728d928884e90287a2a9d1a062ceecd67bc |
| `tests/fixtures/pdf-pages/mo-irc-previous-page-2.pdf` | 8efe11e404855973db5ab9242d02cbddbbc7ce5ac265751c0427b79dd99de3b3 |
| `tests/fixtures/pdf-pages/mo-state-plan-page-80.pdf` | 3ceb963bb08124c2f7cf774825acb8084587453d2a0a8899a7f3949b310e851e |
| `tests/fixtures/shared/README.md` | 942b460c783d7f98f03aef7cfe71e592700b63c4d7058554340c844b8f5d785e |
| `tests/fixtures/shared/dol-portal-mn-a.html` | 55d927ad632563340755dae4a4b607f6a26346af2ad66a535c3ce97377a2f5cd |
| `tests/fixtures/shared/eis-memo-cloud.pdf` | 2613310449ce7447bb1a10f6fbf019565491e3f0e4c31dfcfaee6c70c74fd026 |
| `tests/fixtures/shared/wa-metadata-standard-187-10.docx` | a420f95549b76d8e699d3ba582b53fe8d29d94806681e80c96db4ab7a29cd9a3 |
| `tests/fixtures/alaska/perkins-plan-pages.pdf` | 494956248ddc4a65a0280e27b1c0f6eee1f02c778edf9188876c7853dc6e3f01 |
| `tests/fixtures/alaska/perkins-plan-page-36.xml` | 987f92583ee8f93975a332bda090c3bcbbc3d0ce4625d5c7c38f571006804b20 |
| `tests/fixtures/new-york/plan-pages-39-52-55-56-60-67-68.xml` | 508bb316d2ffdbde9fd66353b471c02a94dbf5906d7c7e8b40a3cee8e4781763 |
| `tests/fixtures/maryland/comar-13a-04-02.xml` | abe4de96ba21690a85ce305087499a4fdb56f9555612beece47142acff626261 |
| `tests/fixtures/maryland/comar-13a-04-10.xml` | dce13dbddc969412db4b4fde2ecb0478af6c83b14b5abf896b2e4edd72171a17 |
| `tests/fixtures/maryland/comar-13a-12-03.xml` | 4e43dc1a742866b6cb02c93bddbeb0739e1278716ee679823f33f6a3234e2106 |
| `tests/fixtures/maryland/comar-eo-2023.xml` | 2df09a500b368c5b8343497f33889b88371dfe1ecf791e3838dc0b31d4356aeb |
| `tests/fixtures/district-of-columbia/dc-code-38-1011.05.xml` | 061819d4a7f9438e23c66f4206f0590808b552efe7a23c6d54714b1c9ac937a9 |
| `tests/fixtures/district-of-columbia/dc-code-38-2602.xml` | 727420af221c8ed851c83ce525aecd368a982d5ce0b93e62c7c48ee0e5ea16ce |
| `tests/fixtures/district-of-columbia/dc-code-38-2612.xml` | 7af0dd9c7a2a6509b028266ec000f5304c40aa63ae4a3a0bba064d3fede4d976 |
| `tests/fixtures/district-of-columbia/dc-code-38-2612.01.xml` | f145dcf60492778a833c0b3c5ffc39bbf5f5da3963db2b429020c2a5f943611f |
| `tests/fixtures/district-of-columbia/dc-code-38-2612.02.xml` | 52756fb61e7b8813b79401922a8c77e319f86b756a5dbe7e328eaee2c91bdfb0 |

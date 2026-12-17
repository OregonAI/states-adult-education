# Files copied from corpus 1

Copied from `OregonAI/states-career-technical-education` (corpus 1) at commit `a4bc969` (the commit current on the day of the
copy, as `docs/spec.md` "Shared code" names it), except `html_reader.py`, refreshed at `e860b22` (corpus 1 PR #146, issue #145:
text set directly inside a list is kept; its test and fixture came with it). One more file was copied later: `open_law_xml.py`, the reader of the Open Law XML that Maryland's Division of State Documents and the
Council of the District of Columbia publish as their bulk downloads, at corpus 1's commit `e71e4d0` (the last commit of corpus 1's
branch `feat/official-bulk-copies` that changed it; the branch was not yet merged on the day of the copy, so that commit may not survive
corpus 1's squash merge: the sha256 below is what identifies the bytes), by the owner's ruling of 2026-12-16 (`docs/spec.md`, Corpus
rules 15). Its test and the real files the test reads came with it. Each copied file is **unchanged** from corpus 1's (owner decision D1; ruling G11). Each file's first line is a
header naming its corpus 1 file and commit; every byte after that line is corpus 1's. The sha256 below is the hash of corpus 1's
whole file, which is what the bytes after the header must hash to. `tests/test_copied_readers.py` checks all of them, so a
local edit fails the gate. A defect found in one of these files is an issue on corpus 1 (and on the ticketed move into the
toolkit), never an edit here. The readers' contracts are the matching paragraphs of `src/CLAUDE.md`.

The tests and fixtures these files need were copied with them (`tests/test_html_reader.py`, `tests/test_dol_portal.py`,
`tests/test_perkins_pdf.py`, `tests/test_pdf_*.py`, `tests/pdfsynth.py`, `tests/conftest.py`, `tests/fixtures/pdf-pages/`,
`tests/fixtures/shared/`); where one is not carried or differs, `docs/research/12-framework-adaptations.md` says so.

| File | Corpus 1 commit | sha256 of corpus 1's file |
|---|---|---|
| `html_reader.py` | e860b22 | 11ad944667a79f7c85fa96f14deafaddd00c97690d55920d6c44f4c145caf508 |
| `dol_portal.py` | a4bc969 | bba910b9e3baf014c8a8a53c936b10a3ae288933f5e62e9da596e44cb742ea50 |
| `pdf_pages.py` | a4bc969 | 852f3abdeec7006ddeaec1f8dcdf95955077d629c0b22979123be6aac717c39d |
| `pdf_ligatures.py` | a4bc969 | 3b8392304f317898f8a6ee12bcdc03f2141f551ac2acb9e6f32273435984f503 |
| `perkins_pdf.py` | a4bc969 | 70ba974d059e000d50381bd0944b719d2ec83861ba1e2e0415c474918b793829 |
| `ingest_common.py` | a4bc969 | 7e4cdc5fb71f5c7016f1dcd46ff571ffc66bce5c196354e75139d14fcf7781bc |
| `states/__init__.py` | a4bc969 | 8280ee0aceaf08059c4d06219d519e4582daa5e1845d3a28226e8d29a5759f12 |
| `open_law_xml.py` | e71e4d0 | 91be2e481f6865b4354c0f8857929f90155080f679a13bd2ccb6d445979aa8b7 |

## Adapted, not copied: `states/oregon.py`

`src/states/oregon.py` began as a copy of corpus 1's file at `a4bc969` and is this corpus's own file: it gains the agency-page reader and the merged-forms snapshot hook. It is therefore not a row of the table above (that table
is the files that stay byte for byte corpus 1's). Its first line names the commit it came from and the note that lists every
change and why (`docs/research/oregon-title-ii-and-sources.md`); the nine functions it keeps from corpus 1 are
hashed, as source text, by `tests/oregon/test_oregon_adapted_file.py`, so an edit to one of them fails the gate.

## Tests and fixtures

Corpus 1's bytes at `a4bc969` (except `tests/test_html_reader.py`, `tests/fixtures/shared/README.md` and the fixture `tests/fixtures/shared/ma-acls-policy-memo-01-2020-loose-list-text.html`, which are corpus 1's at `e860b22`), with no header line (a test file or a fixture is not edited here; `tests/test_not_carried.py`
skips by name, with a reason, the tests that need a document or state module this corpus does not hold).

| File | sha256 of corpus 1's file |
|---|---|
| `tests/conftest.py` | d4a81b39ddbbeee0b8f492e38328e1be422501669929ffd8ed94432f265e5baf |
| `tests/pdfsynth.py` | a74928540924b926150183d40bf5968dec34931a60b7e41e19f5e9e06aa1c715 |
| `tests/test_html_reader.py` | bc476c601b5f4c81527b592f75209a46bc798fc6867666d614bf157b39f003f5 |
| `tests/test_dol_portal.py` | 66f58c6751fecc673272bef9a8193b8c8453d7eddc8fd67d9a9aa5222bd42b24 |
| `tests/test_perkins_pdf.py` | b957479e06e5b8130b10cb5b70679050f434393eedfcc6d8a3a3e9b429e18f71 |
| `tests/test_pdf_columns.py` | 2cadd29260df46f42b2467372db048cbb8ef19b4d351611591a54da2fc61bd70 |
| `tests/test_pdf_columns_checks.py` | f42c44addb6da31362f377141a9df3b572cc88017c0819fd6312d9b16ab81e30 |
| `tests/test_pdf_doubled_layer.py` | 8f86c42817ea8c089991c9ec5085147f54473d690b6201abbab66aeb690920cf |
| `tests/test_pdf_ligature_glyphs.py` | 470b9aea9fad07536106c9af065498ab672c332d973c7fc784e6025366f5abbc |
| `tests/test_pdf_panels.py` | c1c90829235e6a2476ce64cc7601d87afe8a20ede83b9ff8cf0c785afe552cbd |
| `tests/test_pdf_replacement_characters.py` | de63663b95a42d7d327be08693ae079449bd7b4088e4ba5f2d86c8cf15cbbc53 |
| `tests/test_pdf_tool_output.py` | b6bec9d1237f05058102413ea2cf450468b2c8285945aa1ca9c9b26b57e75fc1 |
| `tests/test_open_law_xml.py` | b44f42cf0e471f8358f9eddc3379f833876df574be25a0c7c5950c658d48d975 |
| `tests/fixtures/pdf-pages/al-cos-hosp-2024-page-5.pdf` | 8bfad8dfe6bdc0ef0a7cebe09440926c00244b3eb0d60f1e67384af64f05a3a2 |
| `tests/fixtures/pdf-pages/co-pathways-page-21.pdf` | 21faefa94436da9b74bfb07fd6119911fb4c76d0e78b1cab900f7460e1a8af1c |
| `tests/fixtures/pdf-pages/dc-plan-page-48.pdf` | 70d88764be4084f40bd0c80cd17c79592af2701313c022931d08342c332482bc |
| `tests/fixtures/pdf-pages/mo-csr-200-page-14.pdf` | dbe42d73ac35479b2a5233930e26575bd83bea606c6c7cef5f71fbccba33d954 |
| `tests/fixtures/pdf-pages/mo-csr-200-page-3.pdf` | fbbae4b67be20ca961a588bb14baef30f4ded22f6d14f55588490fd6cb24ad70 |
| `tests/fixtures/pdf-pages/mo-csr-200-page-4.pdf` | bf6eff5a6c502b89c0c0fa14dffb3a6feb0b205a009740a7d2afd54a7dd2e538 |
| `tests/fixtures/pdf-pages/mo-csr-200-page-7.pdf` | 7c8c84d8acc54fff8f35982a7f7b96655c6d7ddd37a8509fe3431720dfbd0e6d |
| `tests/fixtures/pdf-pages/mo-csr-200-pages-3-4-3-4.pdf` | 8e1bd56f76b54486c964a4b8ca95f728d928884e90287a2a9d1a062ceecd67bc |
| `tests/fixtures/pdf-pages/mo-csr-400-page-22.pdf` | f9459633669d6d7951ce08c3ae986899c7e508832cd193f58cc96828f222cc7f |
| `tests/fixtures/pdf-pages/mo-csr-400-page-4.pdf` | b66f21856f1fd92ad5326746a99e6be53eba1b1d43fb7b1bde162deceafbb257 |
| `tests/fixtures/pdf-pages/mo-csr-400-page-61.pdf` | 09abfc00c8a059309195388333395d35669cebc4803c2b8c2dd8f4e5f8c9d620 |
| `tests/fixtures/pdf-pages/mo-irc-2026-27-page-2.pdf` | 9e5e6be5c155c6e1768e8db6764ba900653b34dde4f60ac7b7410c48294d7869 |
| `tests/fixtures/pdf-pages/mo-irc-2026-27-page-47.pdf` | c492f5997b50a99e2fc8742cfce040009065897345308f6ef9a215bc83749d8f |
| `tests/fixtures/pdf-pages/mo-irc-2026-27-page-7.pdf` | caa0993df85737f2ce8f58a61b8a7db8e5625188b3a5bd0ea1e2e8642b436183 |
| `tests/fixtures/pdf-pages/mo-irc-previous-page-2.pdf` | 8efe11e404855973db5ab9242d02cbddbbc7ce5ac265751c0427b79dd99de3b3 |
| `tests/fixtures/pdf-pages/mo-irc-previous-page-8.pdf` | 918b82fb720e794fb6f3930cb450305f10ab14962e453f063c8e9d881fb098a6 |
| `tests/fixtures/pdf-pages/mo-perkins-plan-page-2.pdf` | 8b26ea8e4c9de19686765b69b6a14cc643af6247636cf5acd05006571b77bb12 |
| `tests/fixtures/pdf-pages/mo-sdpl-fy21-fy24-page-1.pdf` | b1ac6a24f0f00cf2e8efd8c7b59c3ece43b37d4d1ae0dff5143662ee7f5c549e |
| `tests/fixtures/pdf-pages/mo-state-plan-page-80.pdf` | 3ceb963bb08124c2f7cf774825acb8084587453d2a0a8899a7f3949b310e851e |
| `tests/fixtures/pdf-pages/ny-allocations-page-1.pdf` | 74c7cf55feec5f3156f358d2f7222527a94a584faf9a7265a3c9fc3b0485e2d6 |
| `tests/fixtures/shared/README.md` | 1d512cbc3d11e7fa1a989dd68a30273e330b8b5d554e07f23d872e4b7c6a9e4f |
| `tests/fixtures/shared/al-perkins-plan-c-corner-cell-table.html` | 73a753bb869561d1bf40943ff65d80a7155cb1261e225c03cc90a93716a8c1a5 |
| `tests/fixtures/shared/ar-car-6-pt-300-licence-table.html` | 88633558b61fac730881f2ecb10dd08e50e4c163ff9563ccb995b089b6e6c647 |
| `tests/fixtures/shared/ar-car-6-pt-300-table.html` | b7c250ae96c9f9f53bb808e3f627db4ecb759415217edcc2310976c3cefdda0e |
| `tests/fixtures/shared/ar-car-6-pt-368-table.html` | d372e2b420c67fb4c7a3bed2e9d1c473cdc6e3666d57d63193dd697cf9405a12 |
| `tests/fixtures/shared/dol-portal-mn-a.html` | 55d927ad632563340755dae4a4b607f6a26346af2ad66a535c3ce97377a2f5cd |
| `tests/fixtures/shared/eis-memo-cloud.pdf` | 2613310449ce7447bb1a10f6fbf019565491e3f0e4c31dfcfaee6c70c74fd026 |
| `tests/fixtures/shared/fl-perkins-plan-b-nested-list-cell-row.html` | 7e828197ac4ec810d77b66dd14ef3e4c037aec8489ba9f68c872cfe9b56eea4f |
| `tests/fixtures/shared/ma-603-cmr-4-letters.html` | 10047a539d33f5532685210e2ae1c95628657f00a0e06aa14f7ddc7ef068f172 |
| `tests/fixtures/shared/ma-603-cmr-4-lists.html` | 889d393f58f03f12c681e3e6a8ac64381434007f02f4831c36a829d5033237f7 |
| `tests/fixtures/shared/ma-acls-policy-memo-01-2020-loose-list-text.html` | 0f035bd66aaa0ccc54b2a057d923935311a5119b276a0670e5e14042510b263b |
| `tests/fixtures/shared/mi-eo-2000-07-no-charset.html` | 76fa3ea1a112dc49a808e39a36181771757e20719284a36d9bec5890a7fb7e47 |
| `tests/fixtures/shared/mi-eo-2007-04-layout.html` | 71a5dfc9f484a4798e8222148ea98a2b1c92d14c9dc2e45c6b375f364216d11f |
| `tests/fixtures/shared/mn-procedure-3-36-1-nested-none.html` | 12d33e12a190c77e4553cda2086b0d0790811c59e2cffb7619ac7018e4593552 |
| `tests/fixtures/shared/ny-cte-guideline-self-study-one-cell-table.html` | a3761d7e26fe6ede06dca827b396db1779411647faf9cb12fbecfaafe9fe672e |
| `tests/fixtures/shared/ny-nycrr-100-4-c-contents-table.html` | 10b7eb4d2aca9b6e4e737e0f5ee6671c215304fc73cb224ac88af135d9b29ad0 |
| `tests/fixtures/shared/sd-doe-cte-teacher-certification-buttons-table.html` | 7f6d63e135b1d6cf6b38c57b0fb027dd00d75bc570855fa4abed39094dac4a55 |
| `tests/fixtures/shared/sd-perkins-plan-b-image.html` | a87bce589ab77fab54a8ea9fced56ff0a943edeb86592b74ad98884ca7ecb498 |
| `tests/fixtures/shared/wa-metadata-standard-187-10.docx` | a420f95549b76d8e699d3ba582b53fe8d29d94806681e80c96db4ab7a29cd9a3 |
| `tests/fixtures/shared/wa-sbctc-policy-4-20-10-list.html` | 6b7f84caef91863b7af9d5fe99cc75723524441e9ab6e27a741ff698dda82e9e |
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

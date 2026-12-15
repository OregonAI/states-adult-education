type: Added

Massachusetts: ACLS Policy Memo #01-2020 (`ma-acls-policy-memo-01-2020`) is a document again. Corpus 1 fixed the shared HTML reader so that text set directly inside a list is kept (issue #145, PR #146); `src/html_reader.py` is refreshed here from corpus 1 at `e860b22` (the other copied files stay at `a4bc969`), and the memo's 153 words that the old reader dropped are in `## Full text`, in page order. The page is byte for byte the page held before it was stubbed. The seed list now holds 61 documents and no stub; every other document re-derives unchanged (`src/ingest.py --check`).

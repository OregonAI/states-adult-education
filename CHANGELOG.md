# Changelog — State Adult Education Policy

Keep a Changelog format; ISO dates. Change types: Added, Source-Updated,
Superseded, Repealed, Removed, Verified, Fixed, Security.
Repo-curation dates only — official effective dates live in frontmatter.

## [Unreleased]

### Added
- Oregon, end to end: the seed list (`_meta/sources/oregon.yml`: 69 entries, 42 documents, 15 stubs, 12 watched index pages, and a `left_out` list that reconciles each official index row by row) and the 42 documents it names. 9 statute sections (ORS 336, 341, 344, 350, 421), 8 rules (OAR 589 and the Department of Corrections' 291-113), 11 procedures (the ABS Policy Manual, assessment policy, data manual, the OACCRS and OAELPS standards handbooks, the professional development plan, the Adult High School Diploma manual, three Department of Education GED Option pages), 3 grant competitions (RFA 26-011, 26-094 and 26-095) and 11 Title II items of the 2026-2027 combined plan (the forms merged into one). `src/states/oregon.py` is corpus 1's file adapted with a Title II plan reader, an agency-page reader and a merged-forms snapshot (what changed and why: `docs/research/oregon-title-ii-and-sources.md`); `tests/oregon/` holds its tests and real-byte fixtures. `source_manifest_path` is set and the document floor is raised to 40.
- Corpus scaffold, with zero documents and no seed list: the domain pack (`_meta/domain.yml`: scope, inclusion test, the adult education term list, 6 instrument types, 14 tags, out list), `corpus.yml` (`title_ii_plan` and `grant_competition` declared, six content roots, `erf_id` under `mcp:`, corpus-toolkit v1.41.0), corpus 1's readers copied unchanged with their tests (`src/COPIED.md`), the framework files adapted to this domain (`docs/research/12-framework-adaptations.md`), gates, regen, CI and the Dockerfile.

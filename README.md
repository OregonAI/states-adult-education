# states-adult-education

A full-text, non-authoritative mirror of how state governments govern adult education and high school
equivalency (HSE), including the Title II (AEFLA) sections of their WIOA state plans, for cross-state
comparison by AI agents. Corpus 2 of the postsecondary policy corpora; its model is
[states-career-technical-education](https://github.com/OregonAI/states-career-technical-education).

**State: the scaffold.** The repo holds the research, the requirements, the approved spec, the domain pack
(`_meta/domain.yml`, `_meta/corpus.yml`), corpus 1's readers copied unchanged (`src/COPIED.md`), the framework files adapted to this
domain (`docs/research/12-framework-adaptations.md`) and the gates. It holds **no document and no seed list yet**: Oregon is next,
then Washington, Massachusetts and Indiana (`docs/spec.md`, "Pilot and build order"). See `CLAUDE.md` for the rules and where
the work stands, and run `env -u PYTHONPATH scripts/gates.sh` for the checks.

Every document will cite its official source and carry the text of that source, never a summary. Nothing here is the official text of
any law, rule, policy or plan; see `DISCLAIMER.md`.

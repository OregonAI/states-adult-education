# docs: decisions and research

- **`requirements.md` is what the corpus must do, and why.** Every requirement is numbered and names its
  source: a research note section, an owner decision, or a corpus 1 file. The owner approves it.
- **`spec.md` is the record of what the owner decided.** It is written after the requirements are
  approved. Change it when the owner decides something, in the same PR as the work that depends on it. An
  open question goes in its "Open" section until answered.
- **`research/` files are dated findings.** Every claim cites the primary source it came
  from; a claim you could not confirm is marked UNVERIFIED. Add a new numbered file for
  new research and leave earlier files as written. A note about one state is
  `research/<state>-<slug>.md`, unnumbered, so parallel state PRs never take the same number.
- **`research/10-owner-decisions.md` is the owner's answers of 2026-12-13.** A later decision is a new
  dated entry there or in the spec; do not rewrite an earlier one.
- **`research/05` is a scoping aid, not a test set** (`../CLAUDE.md`, Hard rule 10).
- **Work items are GitHub issues**, not files here, once the repo is on GitHub.
- `agents/` configures the mattpocock-skills workflow (issue tracker, labels, domain docs).

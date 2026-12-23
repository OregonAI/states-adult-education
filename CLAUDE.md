# states-adult-education

Full-text mirror of how state governments govern adult education and high school equivalency, including
their WIOA Title II (AEFLA) state plan sections, served to AI agents for cross-state comparison.
Non-authoritative: every document cites its official source. Corpus 2 of the postsecondary policy corpora
(roadmap: OregonAI/.github#4 and #6). Its sibling and model is corpus 1,
`OregonAI/states-career-technical-education`.

## Where this repo is (update this section as each step lands)

**Phase: build. Step 1 of the spec's build order (the scaffold PR, no documents) is written and in review: the domain pack, the copied readers, the adapted framework files and the gates. There is no state module, no seed list and no document yet.** The order is fixed:

1. Research: done, `docs/research/00-summary.md` to `09-toolkit-fit.md`; the first fetch of 2026-12-14 (the
   portal's home page and the four pilot plan pages) is `11-portal-plan-pages.md`.
2. Owner decisions before requirements: done, `docs/research/10-owner-decisions.md`, with the rulings of 2026-12-14.
3. Requirements: `docs/requirements.md`, approved by the owner 2026-12-14. Updated 2026-12-14 for the rulings.
4. Spec: `docs/spec.md`, approved by the owner 2026-12-14 (every proposal in its Open table accepted). It fixes the document types, the content folders and
   `_meta/domain.yml`. Its "Open" table records each point and the ruling.
5. Build, in the spec's order: the scaffold PR (what it carries, and every change from corpus 1's files:
   `docs/research/12-framework-adaptations.md`; the copied files: `src/COPIED.md`), Oregon end to end, the other three pilot
   states, deploy.

Do not start a step before the owner has approved the one before it. The content folders are the ones the spec names (see `.claude/rules/documents.md`).

Every file the rules below name now exists, except the per-state files (`_meta/sources/<state>.yml`, `src/states/<state>.py`),
which arrive with the first state.

- **What and why:** `docs/requirements.md`, then `docs/spec.md` once written. Until then the record is
  `docs/research/` and `docs/research/10-owner-decisions.md`.
- **Work queue:** GitHub issues on `OregonAI/states-adult-education` (`docs/agents/issue-tracker.md`).
- **Folder rules** load when you work there: `_meta/`, `src/`, `docs/`, and `.claude/rules/documents.md`
  for the content folders.

## Workflow (from the first state on)

Seed list proposed in the PR → the agent fetches what that seed list names, through the fetcher → ingest →
`env -u PYTHONPATH scripts/gates.sh` green → PR → owner review. Branch off `main`, one PR per issue, rebase to
update (the org squash-merges). The owner merges, and the merge is the approval: it approves the seed list and the
documents together (owner ruling 2026-12-14).

**A PR holds one state or several, never more than five.** Each state adds new files only: `_meta/sources/<state>.yml`,
`src/states/<state>.py`, `tests/<state>/`, `tests/fixtures/<state>/`, the documents and snapshots,
`changelog.d/<state>-*.md`. **One commit per state, then a final commit that regenerates the generated files**
(`scripts/regen.sh`: `graph.json`, `STATUS.md`, `llms.txt`, `CHANGELOG.md`), and a new regenerate commit after every
rebase. No other shared file is edited, except what the spec lists as an exception.

**A state is done** when the gate passes, each document kind is held or has a stated reason, every stub names what
would lift it, the closing note lists the stubs, and the owner closes the ticket (owner ruling 2026-12-14;
`docs/requirements.md` R51).

## Hard rules

1. **Source or stop.** Every word of a document comes from the fetched official source.
   When a source is unreachable or unparseable, make the entry a stub and say so. Full text, never a summary.
2. **A fetch is made only for an address a proposed seed list names; the owner's merge is the approval.** An agent
   may fetch what its proposed seed list names, through the fetcher; the merge approves the list and the documents
   together (owner ruling 2026-12-14). Nothing enters by crawling, and "just checking" an address no seed list names
   is not allowed: availability was tested in `docs/research/02`, and the one fetch made before any seed list (the
   portal's home page and the four pilot plan pages, `docs/research/11`) was approved separately.
3. **This repo holds content, not shared code.** A feature another policy domain would need belongs in
   `OregonAI/corpus-toolkit`. The PDF and HTML readers are the toolkit's (corpus-toolkit#267): nothing here
   copies them, and a fix to how they read goes to the toolkit. One recorded exception remains (owner
   decision 1): the corpus 1 files listed in `src/COPIED.md` are **copied** here, unchanged. The framework files around them
   (seed-list check, gate script, ingest flow) are copied and adapted to this domain, each change listed in
   `docs/spec.md` (owner ruling 2026-12-14). A copied file keeps its tests and a header naming the corpus 1
   commit it came from; fixes to a copied file go back to corpus 1 as issues.
4. **Gates are scripts.** `scripts/gates.sh` is the gate. Report its output as it printed, failures included.
5. **Leave `last_verified` and `verified_by` empty.** The owner fills them at review.
6. **Names in mirrored records are public record.** Commit them as published.
7. **Fetch only through `src/ingest.py` `make_fetcher`**, with corpus 1's access rule unchanged (owner
   decision 7), all three parts (owner ruling 2026-12-14): the toolkit's User-Agent, per-host rate limit and curl
   transport on a challenge; robots.txt set aside for this pilot; refusals and content signals honoured. Nothing
   else is done to get past a refusal; the entry becomes a stub.
8. **A state's repost of a federal file is labelled a repost** (owner decision 7): the state's URL as the
   source, said in the document, never presented as the federal original.
9. **No drift runs** from a build or review task (`corpus-detect-changes` writes `DRIFT.md` and state files).
10. **No permanent retrieval test set** (owner decisions 9 and 2026-12-13). `docs/research/05` is a scoping
    aid. A search measurement made to decide something is a one-off kept outside the repo. Do not add an
    `_meta/eval/` folder, a questions file or a baseline without the owner's explicit yes.
11. **Pins are the owner's:** the toolkit pin, the embeddings model pin, and any crosswalk the spec adds.
12. **Extra document fields go under `mcp:` in `corpus.yml`, never `plugins:`** (states-government-it#68).
13. **This repo will be public.** No personal details, local user names or home paths, secrets, or content
    from private repos in any file, commit, issue or PR. The reader is "a policy analyst in HECC/CCWD".

## Boundaries with other corpora

- **Corpus 1 (CTE):** Oregon's statutes and rules are held again here with `erf_id` (owner decision 2).
  This corpus may hold a slice of a chapter corpus 1 holds whole; each case is a row in the boundary
  register (OregonAI/.github#11; the seven approved rows are in `docs/research/08`).
- **federal-reference** holds federal law. Link to it; do not copy federal text here.
- **Serving:** its own endpoint, not the Oregon gateway. The search index is built inside the image on the
  pinned CPU model, by the toolkit's convention at v1.41.0.

## Found a defect? Fix it in the change you are making.

A defect is anything that gives a wrong answer: a check that checks nothing, a documented
command that fails, a stale claim, wrong or incomplete data, a workaround.

Open an issue only when one of these holds:

1. It needs a decision that is the owner's to make. Label it `ready-for-human`.
2. The fix would make this change's diff hard to review.
3. The fix is in a file this change does not touch, or in another repo. File it in the
   repo that owns the fix (toolkit defects go to `OregonAI/corpus-toolkit`).

An issue states what is wrong, how it was found (the command or the data), what it breaks,
what would fix it, and its **trigger**: the condition under which it starts to matter. With
no trigger, write a comment at the site instead. At most two issues per task: more than two
findings is one issue naming the pattern. A review finding fixed in the same change is
already tracked. If you cannot file, hand the owner the issue text in your final message.

## Commands

```
ln -s <a venv with requirements.txt installed> .venv      # or: python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
env -u PYTHONPATH scripts/gates.sh                        # before every commit; prints ALL GATES PASSED on a clean tree
scripts/regen.sh                                          # rebuilds graph.json, STATUS.md, llms.txt, CHANGELOG.md (the last commit of a PR)
python3 src/check_seed_list.py --check                    # the seed list against _meta/domain.yml
python3 src/ingest.py --state <state>                     # fetch and write what the seed list names, through the fetcher
python3 src/ingest.py --check                             # offline: committed texts and documents are current
python3 -m pytest tests/ -q                               # the unit tests (a test of corpus 1's that needs what this corpus lacks is skipped by name: tests/not_carried.py)
```

The gate runs `pdftotext` (poppler) and `pandoc` 3.11 for the Word tests; CI pins both (`.github/workflows/ci.yml`).
Commit identity is repo-local (`git config user.email`); keep it.

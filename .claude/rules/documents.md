---
paths:
  - "statutes/**"
  - "rules/**"
  - "policies/**"
  - "procedures/**"
  - "title-ii-plans/**"
  - "grant-competitions/**"
---

# Documents

**These six folders are the spec's set** (`docs/spec.md`, "Document types and content folders", approved by the owner 2026-12-14). The spec found no
reason to change the six the scaffold started with, so the folders and the `paths:` list above stand as they were, and `_meta/corpus.yml` routes each
type to its folder. The grant type is `grant_competition` and its folder `grant-competitions` (spec "Open", G8, accepted). There is no
`executive-orders` folder: none was found (spec "Open", question 8). No document exists until a state's seed list is proposed and the
owner merges it with its documents (`CLAUDE.md`, Workflow).

One instrument per file at `<type>/<state>/<id>.md`, written by the ingester from an approved seed entry
(`_meta/sources/<state>.yml`).

- **`## Full text` is verbatim** from the committed snapshot, complete, in source order. The provenance gate
  diffs it. Your own words go only in `## At a glance`, `## Curator notes` and `## Cross-references`.
- **Regenerate, don't hand-edit.** To change a document's text, fix the ingester and run it again, so the text
  and its hash stay tied to the snapshot.
- **`jurisdiction` is the state**, the name of its file in `_meta/sources/`, and matches the folder. `tags` come
  from the same file. `doc_type` matches the content folder.
- **`source_url` is the official page** the text was fetched from. For a state's repost of a federal file it
  is the state's URL, and the curator note says it is a repost.
- **Dates are transcribed** from the source. A date the source does not print stays empty.
- **A stub has no document file.** It lives only in the seed list.
- **Title II plans:** one document per plan item, with its forms merged; the III.b.5.B funding items are
  included (owner decision 3). The federal prompt wording is left out, as corpus 1 does for Perkins plans,
  unless the spec says otherwise.
- **A blank form or template stays a stub.** So do a legacy `.doc` and a scanned PDF.
- The file name equals `id`: lowercase letters, digits and hyphens.
- Only documents live in these folders: every `.md` here is validated as one.

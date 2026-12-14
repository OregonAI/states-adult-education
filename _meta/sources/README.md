# _meta/sources

Seed list: one `<state>.yml` per state (see `../CLAUDE.md`). Empty at the scaffold: the pilot states
(Oregon, Washington, Massachusetts, Indiana) arrive one PR each or together (a PR holds at most five states), and the
owner's merge of a state's file is the approval to fetch. Do not add a placeholder file to make a tool happy: the
states are the files here.

```
# <state>.yml
sources:
  - id: ""                # -> _meta/snapshots/<id>.<format>; lowercase letters, digits, hyphens; starts `<state code>-` or `watch-<state code>-` (check_seed_list.py)
    url: ""               # REQUIRED: the official host's page or file
    format: pdf           # html | pdf | docx | ... declared explicitly, never inferred from the url
    citation: ""
    title: ""
    doc_type: ""          # statute | rule | policy | procedure | title_ii_plan | grant_competition
    jurisdiction: ""      # the file name, e.g. oregon
    tags: []              # from _meta/domain.yml (not for watch_only); one or more
    why_relevant: ""
    issuing_body: ""      # the issuing agency's own name on every entry (spec, Ids and frontmatter); required on a stub
    identity_text: ""     # optional: a phrase the file prints, required by the ingester before it writes
                          # anything; used when the printed title differs from `title`
    erf_id: ""            # optional: the matching executive-regulatory-frameworks id (one id or a list), entered only
                          # after resolve_citation returns it at seed time (spec, Corpus rules 3)
    slice: {}             # optional: {section_start: "...", section_end_before: "..."}, a section range of
                          # the file at `url`; the state's to_text hook cuts it
    stub: true            # optional; with stub_reason and a non-empty issuing_body
    stub_reason: ""       # names what would lift the stub (a host to ask about, a reader gap with its issue, an owner decision)
    watch_only: true      # optional: an index page the drift run watches; no document
left_out:                 # required, non-empty
  - text: "What was found on an official page and not seeded, and why."
```

A state with a source shape the shared check does not know (another slice form) adds it to
`src/check_seed_list.py` and its test in a separate PR, as the playbook says for shared code.

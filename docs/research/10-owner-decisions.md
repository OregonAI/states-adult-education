# Owner decisions before requirements (2026-12-13)

The owner accepted the recommendation on each of the nine decisions in `00-summary.md`, and the pilot list.

1. **Shared code:** copy corpus 1's readers for the pilot; ticket the move into corpus-toolkit. No toolkit release is needed to start.
2. **Overlap:** hold Oregon's ORS/OAR again with `erf_id`, as corpus 1 does. Corpus 2 may hold a slice of a chapter corpus 1 holds whole; record it in the boundary register.
3. **Plan unit:** one document per Title II plan item, forms merged, matching corpus 1's plan blocks. The III.b.5.B funding items are included.
4. **Types:** declare `title_ii_plan`. Grant competitions (NOFO/RFA) are held, as their own type.
5. **Scope edges:** high school equivalency and adult diplomas are in. GED Option for 16-17 year olds is in only where the adult education agency runs it. Corrections statutes are in only where they name adult education. The NCRC is out.
6. **Sub-statutory test:** in: manuals, assessment policies, data manuals, standards handbooks. Out: calendars and provider lists. IET toolkits only where the state requires their use.
7. **Access:** corpus 1's access rule carries over unchanged. A state's repost of a federal NRS file may be held only when labelled as a repost with the state's URL, never as the federal original.
8. **Boundary register:** the seven rows proposed in `08` are approved for OregonAI/.github#11, open to revision when the pilot finds a problem.
9. **Questions as tests:** `05` stays a scoping aid. No test set is built from it.

**Pilot:** Oregon, Washington, Massachusetts, Indiana. Known risk: Indiana's administrative code is a script-only page, so its rules may be stubs.

Caveat recorded at the time: the recommendations for 3, 5 and 6 were made from the summary; the requirements must check them against notes 03, 04, 07 and 08 and flag any conflict instead of silently following either.

Unchanged rules: no repo, scaffold or fetch until the owner approves the seed list. Next: requirements, then spec, then build plan, each approved by the owner.

## Rulings of 2026-12-14 (after the requirements were written)

These settle conflicts the requirements raised (`../requirements.md`, G1 to G13). Where one differs from a decision above, this entry governs.

- **G1, GED Option for 16-17 year olds:** the approved boundary row stands. High school equivalency rules for 16-17 year olds are in by subject, whichever agency issues them. This replaces the wording of decision 5 on this point.
- **G2, corrections:** the approved boundary row stands. Statutes on the education of adults in custody are in by subject. This replaces the wording of decision 5 on this point.
- **G7, first fetch:** approved: the federal plan portal's home page and the plan page of each of the four pilot states, through the fetcher, read only to list plan items for the seed lists. No plan text is ingested before a seed list is approved.
- **G10, robots.txt:** same as corpus 1. Robots.txt is set aside for this pilot; the fetcher's identity and rate limit apply; refusals and content signals are honoured.
- **G11, shared code:** readers are copied unchanged with their tests. The framework files around them (seed-list check, gate script, ingest flow) are copied and adapted to this domain, each change listed. The toolkit move stays ticketed.
- **G9, Massachusetts:** hold the newest plan the portal shows for each state, and record the plan cycle on each document. Re-fetch when a modification appears.
- **PR size (all state corpora):** a PR may hold several states, one commit per state plus a final regenerate commit, capped at five states.
- **Approval (all state corpora):** the owner's merge is the approval. An agent may fetch what its proposed seed list names, through the fetcher; the merge approves the list and the documents together.
- **Done-check (all state corpora):** adopted. A state is done when the gate passes, each document kind is held or has a stated reason, every stub names what would lift it, the closing note lists the stubs, and the owner closes the ticket.

Still open for the spec to propose and the owner to rule: G3, G4, G5, G6, G8, G12, G13 and open questions 2, 3 and 5 to 9.

## Approval of 2026-12-14 (later the same day)

The owner approved `../requirements.md` and `../spec.md`, and accepted every proposal in the spec's Open table as written (G3, G4, G5, G6, G8, G12, G13; questions 2, 3, 5 to 9; the User-Agent, `ingest_common`, plan ids, manual editions and hosting rows). The owner also approved: committing the scaffold, research, requirements and spec as the first commit; creating the repository on GitHub as a private repository; CC0-1.0 for content and MIT for tooling, as corpus 1; toolkit v1.41.0 and corpus 1's embeddings model and revision as the pins; and a ticket for WIOA Title II and 34 CFR part 463 in federal-reference. The build starts with the spec's build order step 1 (the scaffold PR, no documents).

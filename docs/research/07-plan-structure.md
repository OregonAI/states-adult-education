# 07 — Plan structure: the Title II part of a WIOA state plan, and how to cut it

Researched 2026-12-13 for corpus 2 (OregonAI/.github#6). Corpus 1's note 07 did the same for Perkins plans; this note
follows its method and reuses its portal findings (its §6.3).

## How to read this

- **F**: fetched and read in this pass, 2026-12-13.
- **S**: seen only in a snippet or secondary summary.
- **UNVERIFIED**: not confirmed.

Method: Oregon's 2026 plan page (node 585371) and its 14 Title II nodes were fetched with `curl` (honest User-Agent,
2 s apart) and parsed into title, federal prompt (`div.plan-description`) and state answer (`div.plan-answer__value`)
(F). The 57 representative nodes of 06 confirmed the same section exists in every jurisdiction's newest plan (F).
The federal information collection (the ICR, an OMB-approved form) was not opened: the plan page prints no OMB
number (F, searched the page text), and `www.dol.gov` was not retried. The ICR control number is UNVERIFIED.

## Bottom line

1. **There is no separate Title II plan.** Sec. 224 (29 U.S.C. 3304) requires a unified or combined WIOA plan (F).
   The Title II part is one block of that plan: "Program-specific Requirements for Adult Education and Family
   Literacy Act Programs", inside "VI. Program-Specific Requirements for Core Programs" (F).
2. **The block has six narrative items (a-f, with e split into e.1 and e.2) and five form-like parts** (certifications,
   assurances, authorizing representative, GEPA 427, performance indicators) (F). 34 CFR 463.115 names the
   statutory sources: WIOA secs. 102(b)(2)(C) and 102(b)(2)(D)(ii) (F).
3. **Two Title II items sit outside the block,** in the common operational elements: III.b.5.B.i (methods and
   factors to distribute Title II funds) and III.b.5.B.ii (direct and equitable access) (F). A cut that takes only
   the AEFLA block misses the funding answer.
4. **Every item is its own portal node, with prompt and answer apart.** The cut is the source's own, as corpus 1
   found for Perkins (F). Prompts carry statutory citations, for example "(WIOA section 102(b)(2)(D)(ii)(I))" for
   item a; use those as the stable key, as corpus 1 did (its note 07 §1.3).
5. **States answer by cross-reference.** Oregon's "Compliance can be found on ..." node points back to III.b.5.B.i
   and item b (F). A one-node-one-document cut keeps such pointers as they are.
6. **Recommended unit: one document per Title II node** (about 14 per state, many short), or one per group (§4).
   Owner decision.

## 1. Where Title II sits in a plan

The plan's top-level parts, as printed on Oregon's 2026 page (F): I. WIOA State Plan Type and Executive Summary;
II. Strategic Elements; III. Operational Planning Elements; IV. Coordination with State Plan (programs); VI.
Program-Specific Requirements for Core Programs; VII. Program-Specific Requirements for Combined State Plan Partner
Programs; then performance indicators by program. Part V (common assurances) was not separately identified in the
extract (UNVERIFIED).

Core-program blocks in VI (F): Title I-B (adult, dislocated worker, youth); Wagner-Peyser; **AEFLA**; Vocational
Rehabilitation (Combined or General); Vocational Rehabilitation (Blind).

Oregon's 2026 plan is Combined, and its partner list names SNAP E&T, Trade Adjustment Assistance, the Senior Community
Service Employment program and the Community Services Block Grant (F). Perkins is not in the list, which fits
corpus 1 holding Oregon's Perkins plan from ODE's own file.

## 2. The Title II items

Item labels and prompts as printed in Oregon's 2026 plan (F). Prompts are shortened with "…".

| Item | Node (OR 2026) | Prompt (as printed) | Statute cited in the prompt or block |
|---|---|---|---|
| III.b.5.B.i | 600191 | "Describe the methods and factors the eligible agency will use to distribute title II funds." | WIOA 102(b)(2)(C)(iv) per 34 CFR 463.115(b) |
| III.b.5.B.ii | 600476 | "Describe how the eligible agency will ensure direct and equitable access to all eligible providers …" | "[(WIOA Title II Section 231(c)(1)-(2)]" |
| a. Aligning of Content Standards | 614726 | "Describe how the eligible agency has aligned its content standards for adult education with State-adopted challenging academic content standards …" | 102(b)(2)(D)(ii)(I) |
| b. Local Activities | 615011 | Adult education and literacy activities (sec. 203 list), IET, and the "Special Rule" on under-16s | Sec. 203, 231 |
| c. Corrections Education and other Education of Institutionalized Individuals | 615296 | "Describe how the eligible agency will, using the considerations specified in section 231(e) … fund eligible providers to establish or operate … correctional educational programs identified in section 225 …" | 102(b)(2)(D)(ii)(II)(bb) |
| d. Integrated English Literacy and Civics Education Program | 615581 | "… fund eligible providers to establish or operate Integrated English Literacy and Civics Education (IELCE) programs under section 243 …"; "in combination with integrated education and training activities found in 34 CFR section 463.36" | 102(b)(2)(D)(ii)(II)(cc) |
| e.1 State Leadership, required | 615866 | "Describe how the State will use the funds to carry out the required State Leadership activities under section 223 of WIOA" | Sec. 223 |
| e.2 State Leadership, permissible | 616151 | "… permissible State Leadership Activities under section 223 of WIOA, if applicable" | Sec. 223 |
| f. Assessing Quality | 616436 | "Describe how the eligible agency will assess the quality of providers …" | 102(b)(2)(D)(ii)(V) |
| Certifications | 616721 | "States must provide written and signed certifications that:" (a Yes/No table, e.g. "The plan is submitted by the State agency that is eligible to submit the plan") | — |
| Assurances | 617006 | "The State Plan must include assurances that:" (table; item 1 cites sec. 241(a) supplement-not-supplant) | Sec. 241 |
| Authorizing or Certifying Representative | 617291 | Lobbying certification text; the state enters its organisation and a representative | 31 U.S.C. 1352 (in the text) |
| GEPA 427 assurance | 617576 | "I assure that the proposed project complies with the requirements in section 427 of the General Education Provisions Act" | GEPA 427 |
| Compliance pointer | 617861 | "Compliance can be found on the following page(s) of the application:" | — |
| Performance indicators | 618146 | Expected and negotiated levels for PY 2026 and PY 2027 on the primary indicators | Sec. 116 |

Other places Title II is named in the plan (F, Oregon page): the State Board coordination item ("how the State
Board, in fulfilling Local Board functions, will coordinate title I activities with those activities under title
II", node 612161). These are shared items, not Title II sections, and belong to no state corpus (§4).

Sizes (Oregon 2026 answers): item b about 3,000 words; III.b.5.B.i about 970; d about 640; f about 470; e.1 about
450; the rest under 250 each (F, word counts of extracted text). The whole Title II part is roughly 7,000 words.

## 3. Cycles and versions

- **Cycle.** Four-year plans (PYs 2024-2027) with a required modification after two years (PYs 2026-2027 (Mod)),
  under 34 CFR 463.135(b)(1) and 463.145(a)(1) (F). 39 jurisdictions have a 2026 Mod in the portal map; 18 show
  only the 2024 plan (06, F).
- **Restatement.** Each cycle is its own node tree. Each node links "View corresponding narrative from PYs
  2024-2027" (F, Oregon item a), as corpus 1 found for Perkins blocks.
- **Edition rule.** Corpus 1's rule fits unchanged: the edition in force replaces the last under stable document
  ids; git history is the record; superseded cycles are not ingested (corpus 1 spec, Perkins plans 3).
- **Stale text inside a current plan.** Oregon's 2026 item b still says HECC "will continue to award WIOA Title II
  funds" under the 2022 competition and refers to "Oregon's Unified State Plan" although the 2026 plan is Combined
  (F). The corpus should mirror this as published and not correct it.
- **Downloads.** 2024 plans have DOCX downloads; 2026 Mods have none (06). Use the HTML nodes, as corpus 1 does.

## 4. Cutting a plan

| Option | For | Against |
|---|---|---|
| A. One document per Title II node (about 14 per state) | The source's own cut; each item addressable by statutory citation; tags meaningful (c → `corrections`, d → `english-language`) | Many tiny documents (GEPA 427 about 35 words; the compliance pointer about 25) |
| B. Group nodes: (1) III.b.5.B.i+ii funding; (2) items a-b; (3) c; (4) d; (5) e.1+e.2; (6) f; (7) certifications, assurances, representative, GEPA as one "forms" document; (8) performance indicators | Fewer, more useful documents; still cut only at node boundaries | Grouping is editorial; must be the same for every state |
| C. One document per state's Title II part | Simplest | About 7,000 words per document; tags filter nothing (corpus 1's objection to its option A) |

**Recommendation: A for narrative items, with the form-like nodes merged into one document (B's group 7).** This keeps
the source's cut where it carries meaning and avoids near-empty documents. Use corpus 1's portal reader approach:
take the answer element, leave out the federal prompt, treat "Narrative not saved yet." as empty (corpus 1 note 07
§6.3, its `src/dol_portal.py`).

Do not mirror the representative node's personal details as a matter of course: the corpus needs the agency, not
the person. (Corpus-wide, OregonAI treats names in mirrored records as public record; this is a scoping
suggestion, not a masking rule. Owner decision.)

## 5. Questions for the owner

1. Unit: A (per node, forms merged), B (groups) or C (whole part)?
2. Take III.b.5.B.i and .ii (common elements) into corpus 2? Recommended: yes; they are Title II-only answers.
3. Hold the performance indicator table as a document, or as fields?
4. Shared plan sections (strategy, State Board, one-stop) that name Title II: out of every state corpus (they are
   WIOA Title I and shared workforce content)?

## Sources

All 2026-12-13.

- Oregon 2026 plan page: https://wioaplans.dol.gov/node/585371 (F)
- Title II nodes: https://wioaplans.dol.gov/node/600191, /600476, /614726, /615011, /615296, /615581, /615866, /616151,
  /616436, /616721, /617006, /617291, /617576, /617861, /618146 (F)
- 29 U.S.C. 3304 and 34 CFR 463.115, 463.135, 463.145: as in 03 (F)
- Corpus 1 note 07, spec and `src/dol_portal.py`: https://github.com/OregonAI/states-career-technical-education (read 2026-12-13)

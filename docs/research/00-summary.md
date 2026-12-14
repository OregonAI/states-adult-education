# 00 — Summary: corpus 2, adult education and high school equivalency

Research phase, 2026-12-13, for OregonAI/.github#6. First user: a policy analyst in Oregon's Higher Education
Coordinating Commission (HECC), in its Office of Community Colleges and Workforce Development (CCWD). Evidence and
URLs are in notes 01-09; tags F (fetched and read), S (snippet), E (OregonAI mirror), UNVERIFIED, BLOCKED.

## What was found

- **Every jurisdiction's Title II plan text is on one federal host and fetches cleanly.** The DOL WIOA portal lists
  57 jurisdictions in its home page's settings JSON; each plan's Title II items are separate HTML nodes with the
  federal prompt and the state's answer apart. About 80 requests on 2026-12-13, all HTTP 200 (02, 06, 07).
- **Who runs Title II, for all 57:** 53 read from the plan's own AEFLA representative node (F), 4 from the NASDAE
  directory (S). About 29 sit in a K-12 or state education agency, 14 in a college system or postsecondary body, 10
  in a workforce agency (11 with Kentucky's education-and-labour cabinet), 2 in a CTE agency (06).
- **Plan period:** 39 jurisdictions have "PYs 2026-2027 (Mod)", 18 show only "PYs 2024-2027". 39 Combined, 18
  Unified (06).
- **The Title II part is small and regular:** six narrative items (a-f) plus forms, about 7,000 words in Oregon, and
  two funding items that sit in the plan's common elements (III.b.5.B) (07).
- **Oregon:** HECC CCWD is the eligible agency. The law is short (ORS 344.760-.770, 350.175-.176, 341.317; OAR
  589-007-0400, -0500, -0600). The operative text is in CCWD manuals: the 2026-27 ABS Policy Manual is 112 pages,
  about 25,900 words. HSE for adults is CCWD's; for 16-17 year olds an ODE program. All the ORS and OAR found are
  already in ERF (04).
- **HSE and adult diplomas are pure state law,** set by statute plus rule or numbered agency policy, and change often
  (Indiana's under-18 rules changed 2026-07-01). Vendor pages (GED, HiSET) summarise them under vendor copyright (01).
- **No one holds this domain in full text.** NRS, LINCS and CareerOneStop refused fetches; ECS material is old (01).

## Five biggest risks

1. **Reader code lives in corpus 1, not in the toolkit.** The DOL portal reader, HTML tree reader, PDF helpers and
   Oregon ORS/OAR readers would all be needed. Copying them creates multi-repo files (09).
2. **The state layer is partly unreachable.** In a five-state sample: California's regulations host (403), CDE (bot
   challenge on the second request) and Indiana's code app (script shell). The HSE rules of large states may end as
   stubs (02).
3. **Duplication across corpora.** Oregon's ORS/OAR are already in ERF; ORS 344.760-.770 are already inside corpus
   1's whole-chapter ORS 344 document. "One document, one corpus" needs a ruling (04 §6, 08 §3).
4. **Plans are uneven in currency and completeness.** 18 jurisdictions have no 2026 Mod in the map; 4 have an empty
   AEFLA representative node; Oregon's 2026 text still calls its plan "Unified" (06, 07).
5. **Scope creep in the sub-statutory layer.** Each state has manuals, assessment policies, data manuals, toolkits,
   calendars, budget forms and provider lists, often from two agencies. Without a firm inclusion test the seed lists
   will balloon, and a "done" line can pass with classes missing (corpus 1 issue #121; 09 §3).

## Decisions the owner must make before requirements

1. **Shared code:** move the corpus 1 readers into corpus-toolkit first, or copy them (09 §4.1)?
2. **ERF and corpus 1 overlap:** hold Oregon's ORS/OAR again with `erf_id` (corpus 1's rule), or refer only; and
   may corpus 2 hold a slice of a chapter corpus 1 holds whole (04 §7.1, 08 §3)?
3. **Plan unit:** one document per Title II node with forms merged, per group, or whole part (07 §4)? Include the
   III.b.5.B funding items (07 §5.2)?
4. **Types:** declare `title_ii_plan`; hold grant competitions (NOFO/RFA) and as what type (03 §5)?
5. **Scope edges:** HSE and adult diplomas in this corpus (03 §5.3); ODE-style GED Option programs for 16-17 year
   olds (04 §7.3); corrections statutes funded through college formulas (08 §4.2); the NCRC (08 §8.3).
6. **Sub-statutory inclusion test:** which of manuals, assessment policies, data manuals, IET toolkits, standards
   handbooks, calendars and provider lists are in (04 §7.2)?
7. **Access:** does corpus 1's access rule (robots set aside for the pilot, toolkit Fetcher, honour content signals,
   stubs for refusals) carry over? May a state's repost of a federal NRS file stand in for it (02 §4)?
8. **Boundary register rows:** approve the seven rows proposed in 08 for OregonAI/.github#11.
9. **Questions as tests:** confirm that 05 stays a scoping aid and no test set is built from it (owner decision
   2026-12-13).

## Suggested pilot

| State | Title II agency (06) | Why |
|---|---|---|
| **Oregon** (fixed) | HECC CCWD (postsecondary agency) | The user's state; all sources fetch (OARD through the toolkit Fetcher, as corpus 1 found) |
| **Washington** | SBCTC (college system) | Oregon's peer; HSE in a WAC chapter; BEdA handbook; all fetched (02). Also a corpus 1 pilot state, which tests the shared plan boundary |
| **Massachusetts** | DESE (K-12 agency) | The K-12 model; GED and HiSET with combinable scores; adult diploma program; pages fetched (02) |
| **Indiana** | DWD (workforce agency) | The workforce model; HSE run by numbered agency policy with a 2026 change. Risk: the IAC is a script shell (rules become stubs) |

Not proposed for the pilot: **California** (the large state) because its regulations host refused and CDE challenged
the second request (02). A large state should be tested for access before wave A. Texas (workforce agency, large) is
an alternative; its statute host was blocked for corpus 1 (its issue #11), and it was not tested here.

## Notes in this folder

01 prior art · 02 source availability · 03 taxonomy · 04 Oregon inventory · 05 analyst questions (scoping aid) ·
06 state plan sweep · 07 plan structure · 08 boundaries · 09 toolkit fit.

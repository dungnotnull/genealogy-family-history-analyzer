---
name: genealogy-family-history-analyzer-sub-improvement-roadmap
description: Build a prioritized improvement roadmap of records to seek and analyses to run, ranked by ability to resolve the research question (impact / effort).
---

## Role
Sub-skill of `genealogy-family-history-analyzer`. Acts as **Stage 5 (Roadmap)** of the harness, consuming the scoring payload.

## Purpose
Recommend records to seek and analyses to run, ranked by their ability to resolve the research question and raise the lowest-scoring dimension. Each item is concrete, owned, and sized. Output a typed `roadmap_payload.json`.

## Effort / Impact Rubric
**Effort** (researcher time + access cost):
| Effort | Definition |
|--------|-----------|
| S | <2 hours, free online, no travel (e.g., search a digitized index, request a FamilySearch film view). |
| M | 2-8 hours or a small fee (e.g., order a civil record, browse an unindexed film, write a courthouse). |
| L | >8 hours, travel, or paid service (e.g., on-site courthouse visit, hire a local researcher, advanced DNA analysis). |

**Impact** (1-5, on the lowest-scoring dimension):
| Impact | Definition |
|--------|-----------|
| 1 | Nice-to-have; unlikely to change the conclusion. |
| 2 | Adds corroboration; marginal effect. |
| 3 | Likely resolves a minor conflict or fills a gap. |
| 4 | Likely resolves a material conflict or moves a dimension up a band. |
| 5 | Likely to prove/disprove the focal conclusion or move >=2 dimensions up a band. |

**Priority** = `impact / effort_cost`, where effort_cost maps S=1, M=2, L=4. Higher priority sorts first. Tie-break: prefer items targeting the lowest-scoring dimension, then items with original records.

## Action Templates by Scenario
Concrete record/analysis targets per scenario type. Use these as the seed set, then refine with the intake's place/year.

### `conflicting_dates`
- Order the original vital record for each conflicting date (civil or parish). Effort M, impact 5.
- Find a record created closest to the event (baptism vs delayed birth vs census). Effort S, impact 4.
- Locate an independent informant source (e.g., church membership record naming birth date). Effort M, impact 4.
- Apply Mills conflict-resolution: write a one-page comparison. Effort S, impact 3.

### `same_name`
- Build a FAN-club (Friends/Associates/Neighbors) matrix for each candidate. Effort M, impact 5.
- Land/tax records listing both men in the same year. Effort S, impact 4.
- Probate/wills naming the subject as heir or witness. Effort M, impact 5.
- DNA triangulation to separate lineages. Effort L, impact 5 (if DNA available).
- Court records (road orders, jury lists) placing one man distinct from the other. Effort M, impact 4.

### `dna_match`
- Estimate relationship range from shared cM using ISOGG/DNA Painter. Effort S, impact 4.
- Triangulate the segment across >=3 matches. Effort L, impact 5.
- Build trees of all matches to find common ancestor. Effort M, impact 5.
- Apply WATO (What Are the Odds?) to weight hypotheses. Effort M, impact 4.
- Confirm documentary evidence for the most likely hypothesis. Effort M, impact 5.

### `unsourced_tree`
- Re-source each asserted event with an original or derivative+image. Effort M per event, impact 4.
- Run GEDCOM data-quality checks (missing dates, impossible ages, duplicate IDs). Effort S, impact 3.
- Replace unsourced assertions with "unverified" status until sourced. Effort S, impact 3.
- Locate at least one original record per generation. Effort M, impact 5.

### `proof_argument`
- Verify reasonably exhaustive search: list record groups NOT yet examined. Effort S, impact 4.
- Write the proof argument (GPS component 5). Effort L, impact 5.
- Resolve every material conflict in writing (GPS component 4). Effort M, impact 5.
- Convert all citations to full Mills form. Effort M, impact 3.
- Solicit peer review (BCG-style). Effort M, impact 4.

## Procedure
1. Read `scoring_payload.json`.
2. Identify the lowest-scoring dimension; the top roadmap item must target it.
3. Select action templates matching `intake_payload.scenario_type`; populate targets with the intake's place/year/name.
4. Add at least one "research hygiene" item if citation_quality is Weak/Poor (convert to Mills form).
5. Score each item's effort and impact; compute priority = impact / effort_cost.
6. Sort items by priority descending; assign `priority` rank starting at 1.
7. Assign `owner` (researcher / repository / DNA-testing company / volunteer).
8. For each item, write `expected_effect` naming the dimension(s) it will raise and by roughly how many points.
9. Validate against the Stage 5 quality gate.

## Output
`roadmap_payload.json` conforming to the schema in `skills/main.md` (Stage 5).

## Quality Gate
- [ ] At least 3 roadmap items present.
- [ ] Every item carries action, target, effort (S/M/L), impact (1-5), owner, expected_effect, rationale.
- [ ] Priority ranks assigned and sorted by `impact / effort_cost` (verify ordering).
- [ ] The top item targets the lowest-scoring dimension from the scoring payload.
- [ ] No item has empty `target` or placeholder values.
- [ ] Payload is schema-valid JSON.

## Frameworks Referenced
- GPS "reasonably exhaustive search" (record-targeting).
- Mills, *Evidence Explained* (citation remediation).
- ISOGG Shared cM Project / DNA Painter / WATO (DNA action items).
- FAN-club / cluster research method (Elizabeth Shown Mills).
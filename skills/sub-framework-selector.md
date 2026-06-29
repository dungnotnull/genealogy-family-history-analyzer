---
name: genealogy-family-history-analyzer-sub-framework-selector
description: Select and justify the named evaluation framework(s) for the scenario; emit a framework payload with search queries and GPS scope.
---

## Role
Sub-skill of `genealogy-family-history-analyzer`. Acts as **Stage 2 (Framework selection)** of the harness.

## Purpose
Given the intake payload, select the named framework(s) that govern evaluation of this scenario, justify each choice, set the evidence-tier priority, define the search queries for Stage 3, and declare which GPS components are in scope. Output a typed `framework_payload.json`.

## Frameworks Catalog (all world-renowned, citable)
| Framework | Citation | Governs |
|-----------|----------|---------|
| Genealogical Proof Standard (GPS) | Board for Certification of Genealogists, *Genealogy Standards*, 2nd ed. (2019/2024) | Overall proof: reasonably exhaustive search, complete accurate citations, analysis & correlation, conflict resolution, written conclusion. |
| Evidence Explained | Elizabeth Shown Mills, *Evidence Explained: Citing History Sources from Artifacts to Cyberspace* (3rd ed., 2017) | Source classification & citation form. |
| Evidence analysis map | Mills, "Evidence Analysis" (EE ch. 1); BCG *Genealogy Standards* | Direct/indirect/negative evidence; original/derivative/authored source classes; information primary/secondary/unknown. |
| DNA evidence integration | Blaine T. Bettinger, *The Family Tree Guide to DNA Testing and Genetic Genealogy*; ISOGG Shared cM Project; DNA Painter shared cM tool | Shared-cM relationship ranges, triangulation, WATO. |
| Conflict resolution & proof argument | BCG *Genealogy Standards*; Christine Rose, *Genealogical Proof Standard* | Resolving conflicting evidence, assembling a written proof argument. |
| GEDCOM data-quality checks | GEDCOM 5.5.1 spec; FamilySearch GEDCOM validation | Structural/data-quality checks on imported trees. |

## Selection Decision Tree
Read `intake_payload.scenario_type` and select frameworks. A scenario always includes **GPS** (the master standard). Add the others per the rules below.

| `scenario_type` | Mandatory frameworks | Conditional frameworks |
|-----------------|----------------------|------------------------|
| `conflicting_dates` | GPS, Evidence analysis map, Conflict resolution | Evidence Explained (citation form for each conflicting source) |
| `same_name` | GPS, Evidence analysis map | Conflict resolution (if records collide); DNA evidence (if DNA can disambiguate) |
| `dna_match` | GPS, DNA evidence integration | Evidence Explained (citation of match + tree); Conflict resolution (if DNA contradicts documentary) |
| `unsourced_tree` | GPS, Evidence Explained, GEDCOM data-quality | Evidence analysis map (downgrade reliability) |
| `proof_argument` | GPS (all 5 components), Conflict resolution, Evidence Explained | DNA evidence integration (if DNA is part of the proof) |
| `other` | GPS | Evidence analysis map; Evidence Explained (if sources need classifying) |

For each selected framework, record the specific criterion that applies (not just the framework name). Example: GPS criterion = "reasonably exhaustive search" for a proof-argument case; DNA criterion = "shared cM range fits the proposed relationship within ISOGG 90th-percentile bounds".

## GPS Component Scope
Declare which of the five GPS components are in scope for this run (default: all five for `proof_argument`; subset for diagnostic runs):
- `reasonably_exhaustive_search`
- `complete_accurate_citations`
- `analysis_correlation`
- `resolution_of_conflicts`
- `written_conclusion`

## Search Query Generation
Generate 2-6 targeted search queries for Stage 3 from the intake payload. Query templates:
- Record-type: "{record type} {place} {year range}" (e.g., "marriage register Sullivan County Tennessee 1840-1860").
- Repository guide: "FamilySearch research wiki {place} {record type}".
- DNA: "shared cM {value} relationship range ISOGG".
- Method: "negative evidence genealogy {scenario}".
- Citation: "Evidence Explained citation {source type}".

## Procedure
1. Read `intake_payload.json`.
2. Apply the decision tree to select frameworks; for each, write a one-sentence `why` tied to the intake's `scenario_type` and `conflicts`.
3. Set `evidence_tier_priority` (default order: original > derivative > authored > index > unsourced). If DNA is primary evidence, note that DNA is parallel (not tier-ranked) but treated at documentary-equivalent strength per triangulation.
4. Generate search queries from templates, populated with the intake's place/year/name/cM values.
5. Declare `gps_components_in_scope`.
6. Validate against the Stage 2 quality gate.

## Output
`framework_payload.json` conforming to the schema in `skills/main.md` (Stage 2).

## Quality Gate
- [ ] At least one framework selected with a named criterion (never just "GPS").
- [ ] Each selected framework has a `why` sentence referencing the intake payload.
- [ ] `evidence_tier_priority` is the full ordered list.
- [ ] At least 2 search queries generated and populated (no template placeholders left).
- [ ] `gps_components_in_scope` non-empty.
- [ ] Payload is schema-valid JSON.

## Frameworks Referenced
- BCG, *Genealogy Standards* (GPS, conflict resolution).
- Mills, *Evidence Explained* (citation form, source classes).
- Mills, Evidence Analysis map (direct/indirect/negative; original/derivative/authored).
- Bettinger / ISOGG Shared cM Project (DNA integration).
- GEDCOM 5.5.1 spec (data-quality checks).
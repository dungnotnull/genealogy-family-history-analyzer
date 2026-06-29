---
name: genealogy-family-history-analyzer-sub-profile-intake
description: Capture research question, known ancestors, sources held, and DNA data availability; validate and emit a schema-valid intake payload.
---

## Role
Sub-skill of `genealogy-family-history-analyzer`. Acts as **Stage 1 (Intake)** of the harness.

## Purpose
Capture the research question, subject identity, known ancestors, sources already held, DNA data, and known conflicts. Validate completeness and emit a typed payload for the framework-selector stage.

## Required Inputs
The intake must collect the following. For any missing required field, ask the user a targeted question and do not proceed until it is answered or explicitly marked unknown.

| Field | Required | Notes |
|-------|----------|-------|
| `research_question` | yes | The specific conclusion being tested (e.g., "Who are the parents of X?"). |
| `subject_identity.name` | yes | Full name of the focal subject. |
| `subject_identity.birth` | no | Date/place if known; null if unknown. |
| `subject_identity.death` | no | Date/place if known; null if unknown. |
| `subject_identity.disambiguators` | yes (>=1) | At least one identifier that distinguishes the subject from same-name individuals (occupation, residence, spouse, middle name, birthplace, FAN club member). Required to prevent same-name errors. |
| `known_ancestors` | no | List of known/presumed ancestors with relation and dates. |
| `sources_held` | yes (>=1) | At least one source already examined; each typed by evidence tier. |
| `dna_data.available` | yes | Boolean; if true, capture matches with shared cM. |
| `dna_data.matches` | conditional | Required if `dna_data.available` is true; each match needs `shared_cm`. |
| `conflicts` | no | Free-text list of known contradictions between sources. |
| `scenario_type` | yes | One of: `conflicting_dates`, `same_name`, `dna_match`, `unsourced_tree`, `proof_argument`, `other`. |
| `assumptions` | no | Assumptions the researcher is willing to state. |
| `confidence` | yes | Researcher's self-reported confidence: `low`, `medium`, `high`. |

## Procedure
1. Parse the user request and any supplied artifacts (GEDCOM excerpts, citations, match lists).
2. Map supplied data onto the schema. For each missing **required** field, emit a targeted question. Example targeted questions:
   - Missing disambiguator: "What single fact (occupation, residence, spouse, middle name, or birthplace) best distinguishes this [name] from others of the same name in this place and time?"
   - Missing source tier: "Is your cited [source] an original record, a derivative (transcript/index), an authored narrative, or an unsourced online tree?"
   - DNA match without cM: "What is the shared cM value for the match to [match_name]?"
3. Classify `scenario_type` from the research question using these rules:
   - Two+ records disagree on a date/place/fact -> `conflicting_dates`.
   - Two+ same-name individuals in the same place/time -> `same_name`.
   - Shared cM match is the primary evidence -> `dna_match`.
   - Subject is an imported online tree with no citations -> `unsourced_tree`.
   - User seeks to prove a lineage line end-to-end -> `proof_argument`.
   - Otherwise -> `other`.
4. Type each `sources_held` entry by evidence tier using Mills (Evidence Explained) classes:
   - `original`: created at or near the event by someone with firsthand knowledge (e.g., vital record, parish register, census schedule).
   - `derivative`: derived from an original (e.g., transcript, index, database, abstract).
   - `authored`: authored narrative/compiled work (e.g., family history book, county history).
   - `index`: searchable index with no image (e.g., a database pointer).
   - `unsourced`: online tree or user-submitted data with no citation.
5. Record all assumptions and the researcher's confidence.
6. Validate the payload against the schema (Stage 1 quality gate). If invalid, re-collect the failing field.

## Output
`intake_payload.json` conforming to the schema defined in `skills/main.md` (Stage 1).

## Quality Gate
- [ ] All required fields present (or explicitly marked unknown with a stated assumption).
- [ ] At least one disambiguator recorded (same-name protection).
- [ ] At least one source recorded with a correct evidence-tier classification.
- [ ] `scenario_type` set to one of the enumerated values.
- [ ] If DNA data is available, at least one match carries a numeric `shared_cm`.
- [ ] Assumptions and confidence recorded.
- [ ] Payload is schema-valid JSON.

## Frameworks Referenced
- Evidence Explained (Elizabeth Shown Mills) -- source classification (original/derivative/authored/index/unsourced).
- Genealogical Proof Standard (BCG) -- "reasonably exhaustive search" begins from a complete inventory of sources already held.
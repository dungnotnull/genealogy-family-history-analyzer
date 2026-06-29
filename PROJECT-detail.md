# PROJECT-detail.md — Genealogy / Family History Analyzer

## Executive Summary
`genealogy-family-history-analyzer` is a Claude Skill that turns Claude into **a professional genealogist who applies the Genealogical Proof Standard and rigorous source evaluation**. It ingests domain inputs, screens for safety/compliance where required, selects a world-renowned evaluation framework, gathers fresh evidence, scores the subject across 5 dimensions, and outputs a prioritized improvement roadmap. It is part of the **Lifestyle & Personal** cluster.

## Problem Statement
Family-history researchers accumulate records and DNA matches but struggle to evaluate source reliability, resolve conflicting evidence, and avoid 'same-name' errors in their family tree.

Domain context: practitioners need reproducible, evidence-graded evaluation rather than ad-hoc opinion. This skill enforces a research-first harness with explicit quality gates and a self-improving knowledge base.

## Target Users & Use Cases
- Primary: practitioners, learners, and decision-makers in this domain.
- Trigger examples:
1. **Conflicting birth years** — Two records disagree. Expect evidence-analysis (original vs derivative) and conflict-resolution method.
2. **Same-name brick wall** — Two men, same name, same county. Expect indirect-evidence strategy and record-targeting roadmap.
3. **DNA match interpretation** — Shared 380 cM match. Expect relationship-range estimate and triangulation plan.
4. **Unsourced online tree** — User imported a tree with no citations. Expect reliability downgrade and re-sourcing roadmap.
5. **Proof argument readiness** — User wants to prove a lineage line. Expect GPS five-component assessment.

## Harness Architecture
```
/genealogy-family-history-analyzer  (main.md)
   |
   v
[1] sub-profile-intake        -> structured intake
   |
   v
[2] framework selection  -> choose named framework
   |
   v
[3] research (WebSearch/WebFetch)        -> evidence (graceful deg: SECOND-KNOWLEDGE-BRAIN.md)
   |
   v
[4] scoring engine                       -> 0-100 multi-dimensional score
   |
   v
[5] improvement roadmap                  -> effort x impact prioritized actions
   |
   v
[6] quality-gate / devil's advocate      -> final professional artifact
```

## Full Sub-Skill Catalog
#### `sub-profile-intake`
- **Purpose:** Capture research question, known ancestors, sources held, and DNA data availability.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write
- **Quality gate:** output schema validated before proceeding

#### `sub-framework-selector`
- **Purpose:** Apply GPS and the relevant evidence-analysis and DNA methods.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write, WebSearch/WebFetch
- **Quality gate:** output schema validated before proceeding

#### `sub-scoring-engine`
- **Purpose:** Score source reliability, evidence consistency, and proof strength for each conclusion.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write, WebSearch/WebFetch
- **Quality gate:** output schema validated before proceeding

#### `sub-improvement-roadmap`
- **Purpose:** Recommend records to seek and analyses to run, ranked by ability to resolve the research question.
- **Inputs:** structured outputs from prior stage + user-supplied data
- **Outputs:** validated, structured payload for the next stage
- **Tools:** Read, Write
- **Quality gate:** output schema validated before proceeding


## Evaluation Frameworks (world-renowned, citable)
- Genealogical Proof Standard (GPS, BCG)
- Source citation (Evidence Explained / Mills)
- Evidence analysis (direct/indirect/negative; original/derivative)
- DNA evidence integration (shared-cM, triangulation)
- Conflict resolution & proof argument
- GEDCOM data-quality checks

## Scoring Model
| Dimension | Range | Notes |
|-----------|-------|-------|
| Source reliability | 0–100 | Weighted contribution to the composite index |
| Evidence consistency | 0–100 | Weighted contribution to the composite index |
| Proof strength | 0–100 | Weighted contribution to the composite index |
| DNA corroboration | 0–100 | Weighted contribution to the composite index |
| Citation quality | 0–100 | Weighted contribution to the composite index |

Composite = weighted mean of dimensions (weights justified per case, surfaced to the user). Every dimension score must cite at least one framework criterion or evidence source.

## Skill File Format Specification
Frontmatter: `name`, `description`. Required sections in `main.md`: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request; if inputs missing, run intake questions.
2. Select framework based on subject characteristics.
3. Gather evidence (prefer Systematic Review > Meta-analysis > RCT/empirical > expert opinion).
4. Score each dimension with cited justification.
5. Build prioritized roadmap.
6. Run devil's-advocate quality gate; revise; present artifact.
- Error handling: missing data → state assumptions + confidence; tool failure → degrade to knowledge base and signal limitation.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: National Genealogical Society Quarterly, Board for Certification of Genealogists standards, ISOGG DNA wiki, FamilySearch / archives research guides.
- Crawl queries: genealogical proof standard application, shared cM DNA relationship prediction, negative evidence genealogy method, record reliability evaluation.
- Append format: dated entries with Title, Authors, Year, Venue, DOI/URL, key finding, relevance.

## Supporting Tools Spec — `knowledge_updater.py`
- Inputs: source list + query list (above), `--since` date.
- Outputs: appended, de-duplicated entries in `SECOND-KNOWLEDGE-BRAIN.md`.
- Schedule: weekly cron.

## Quality Gates (must be true before final output)
- [ ] Framework selection justified
- [ ] Every score cites a framework criterion or evidence source
- [ ] Roadmap items have effort + impact + owner
- [ ] Assumptions and confidence stated; limitations disclosed
- [ ] Devil's-advocate pass completed

## Test Scenarios (≥5)
1. **Conflicting birth years** — Two records disagree. Expect evidence-analysis (original vs derivative) and conflict-resolution method.
2. **Same-name brick wall** — Two men, same name, same county. Expect indirect-evidence strategy and record-targeting roadmap.
3. **DNA match interpretation** — Shared 380 cM match. Expect relationship-range estimate and triangulation plan.
4. **Unsourced online tree** — User imported a tree with no citations. Expect reliability downgrade and re-sourcing roadmap.
5. **Proof argument readiness** — User wants to prove a lineage line. Expect GPS five-component assessment.

## Key Design Decisions
1. Research-first; no memory-only claims when search is possible.
2. Named frameworks only — never ad hoc criteria.
3. Framework-selector adapts to subject; no one-size scoring.
4. Multi-dimensional score + prioritized roadmap are mandatory outputs.
5. Self-improving knowledge base via weekly crawl.

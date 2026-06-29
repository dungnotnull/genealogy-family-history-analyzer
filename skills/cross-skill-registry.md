---
name: genealogy-family-history-analyzer-cross-skill-registry
description: Cross-skill wiring for the Lifestyle & Personal cluster -- shared sub-skills, scoring-scale alignment, and reuse contracts.
---

## Purpose
Phase 5 deliverable: integrate `genealogy-family-history-analyzer` with sibling
skills in the **Lifestyle & Personal** cluster so shared sub-skills are reused
without divergence and scoring scales are aligned.

## Cluster
`lifestyle-personal`

## Shared / Reusable Sub-skills
These sub-skills are designed to be portable across Lifestyle & Personal skills.
Each exports a stable JSON output schema (see `skills/main.md`) so siblings can
consume the same payload without re-implementing logic.

| Sub-skill | Reuse contract | Consumers (cluster siblings) |
|-----------|----------------|------------------------------|
| `sub-profile-intake` | Emits `intake_payload.json` with `research_question`, `subject_identity`, `sources_held`, `assumptions`, `confidence`. Siblings may extend (not break) the schema with additive fields. | Any personal-history / life-record skill that needs structured intake. |
| `sub-scoring-engine` | 0-100 multi-dimensional scorecard with band descriptors + cited justifications; composite = weighted mean. Siblings reuse the **0-100 + band** convention (Poor 0-29, Weak 30-54, Moderate 55-74, Strong 75-89, Excellent 90-100) so scores are comparable across skills. | Any cluster skill that produces a quantitative evaluation. |
| `sub-improvement-roadmap` | Effort (S/M/L) x Impact (1-5), priority = impact / effort_cost (S=1, M=2, L=4). Siblings adopt the same effort/impact encoding so roadmaps are comparable. | Any cluster skill that emits a prioritized action plan. |

## Scoring-Scale Alignment
- All cluster skills use a **0-100** composite with the same five band
  descriptors (Poor / Weak / Moderate / Strong / Excellent) and the same band
  thresholds listed above.
- All cluster skills use **effort S/M/L** and **impact 1-5** with
  `priority = impact / effort_cost`.
- Dimension *names* may differ per domain, but each dimension must cite a named
  framework (never ad hoc) -- this is the cluster-wide quality rule.

## Reuse Rules (to prevent divergence)
1. Siblings import a sub-skill by referencing its file and schema; they do not
   copy-paste logic. When a sibling needs different domain criteria, it
   subclasses by adding fields, not by editing the shared file.
2. Schema changes are **additive only** and must bump a `schema_version` field
   in the payload.
3. The devil's-advocate quality gate (defined in `skills/main.md`) is mandatory
   cluster-wide before any final artifact is emitted.

## Sibling Skill References
This skill is compatible with sibling Lifestyle & Personal skills that adopt
the same intake/scoring/roadmap contracts. Concrete sibling slugs are
registered here as they are built; the contract above is what guarantees
interoperability:
- (registered on build) `lifestyle-personal/*` skills consuming
  `sub-profile-intake`, `sub-scoring-engine`, `sub-improvement-roadmap`.

## Quality Gate (Phase 5)
- [ ] At least one sub-skill declared reusable with a stable output schema.
- [ ] Scoring-scale convention (0-100 + 5 bands) and effort/impact encoding
      documented and alignable across the cluster.
- [ ] Reuse rules forbid copy-paste divergence.
- [ ] Devil's-advocate gate marked mandatory cluster-wide.
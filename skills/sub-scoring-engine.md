---
name: genealogy-family-history-analyzer-sub-scoring-engine
description: Score the subject 0-100 across five dimensions using a transparent rubric; compute a weighted composite; cite a framework criterion for every score.
---

## Role
Sub-skill of `genealogy-family-history-analyzer`. Acts as **Stage 4 (Scoring)** of the harness, consuming the evidence payload and the framework payload.

## Purpose
Produce a multi-dimensional 0-100 scorecard across **Source reliability, Evidence consistency, Proof strength, DNA corroboration, Citation quality**, each with a cited justification, then compute a weighted composite. Output a typed `scoring_payload.json`.

## Scoring Dimensions and Rubrics
Each dimension is scored 0-100 using the band descriptors below. A score must fall inside the band whose descriptor matches the evidence; the scorer states the descriptor that applies and cites the framework criterion or source that anchors it.

### 1. Source reliability (weight 0.25 default)
Governs: how trustworthy the underlying sources are (Mills evidence-analysis source class + information quality).
| Band | Score range | Descriptor |
|------|------------|------------|
| Excellent | 90-100 | Multiple independent original records created at/near the event by firsthand informants; no single-source dependency. |
| Strong | 75-89 | At least one original record plus corroboration from independent derivatives/authored works. |
| Moderate | 55-74 | Mix of original and derivative; some reliance on authored narratives or indexes with images. |
| Weak | 30-54 | Mostly derivative/indexed or authored sources; no original record examined. |
| Poor | 0-29 | Only unsourced online trees or user-submitted data; no original or derivative with image. |
Anchor: Mills evidence-analysis map (original vs derivative vs authored vs index vs unsourced); BCG *Genealogy Standards*, Standard 13 (source citation) and Standard 24 (evidence citation).

### 2. Evidence consistency (weight 0.25 default)
Governs: agreement among independent sources on the focal conclusion.
| Band | Score range | Descriptor |
|------|------------|------------|
| Excellent | 90-100 | All independent sources agree; no unresolved conflicts. |
| Strong | 75-89 | Minor non-material discrepancies (e.g., age off by a year) with a documented explanation. |
| Moderate | 55-74 | One material conflict resolved with a written rationale; residual minor conflicts noted. |
| Weak | 30-54 | One or more material conflicts unresolved or resolved by assertion, not analysis. |
| Poor | 0-29 | Direct contradiction on the focal fact with no resolution attempted. |
Anchor: GPS "resolution of conflicts"; Rose, *Genealogical Proof Standard* (conflict resolution).

### 3. Proof strength (weight 0.25 default)
Governs: whether the assembled evidence meets a proof standard for the conclusion (direct/indirect/negative; sufficiency).
| Band | Score range | Descriptor |
|------|------------|------------|
| Excellent | 90-100 | Direct evidence from a reliable original source meets GPS; written proof argument present. |
| Strong | 75-89 | Direct or strong indirect evidence; reasonably exhaustive search documented; analysis written. |
| Moderate | 55-74 | Indirect evidence assembled into a coherent argument; search not yet exhaustive. |
| Weak | 30-54 | Negative evidence or inference only; search gaps remain; argument not written. |
| Poor | 0-29 | Insufficient evidence to support the conclusion; conclusion is a guess. |
Anchor: GPS five components; Mills direct/indirect/negative evidence definitions.

### 4. DNA corroboration (weight 0.15 default; 0 if no DNA)
Governs: whether DNA evidence corroborates the documentary conclusion.
| Band | Score range | Descriptor |
|------|------------|------------|
| Excellent | 90-100 | Shared cM falls within ISOGG 90th-percentile range for the proposed relationship; triangulated across >=3 matches on the relevant segment. |
| Strong | 75-89 | Shared cM within plausible range; >=2 matches consistent; triangulation partial. |
| Moderate | 55-74 | Shared cM consistent but multiple relationships plausible; no triangulation. |
| Weak | 30-54 | DNA present but contradicts or only weakly supports the documentary conclusion. |
| N/A | 0 | No DNA data available (state explicitly; do not penalize composite unfairly -- see weighting). |
Anchor: ISOGG Shared cM Project; Bettinger, *Family Tree Guide to DNA Testing*; DNA Painter shared cM tool.

### 5. Citation quality (weight 0.10 default)
Governs: completeness and correctness of source citations (Mills Evidence Explained form).
| Band | Score range | Descriptor |
|------|------------|------------|
| Excellent | 90-100 | Every source cited in full Mills form (source, author, repository, entry, access date/URL). |
| Strong | 75-89 | All sources cited; minor form deviations (missing access date or repository). |
| Moderate | 55-74 | Most sources cited; some incomplete (e.g., index without source-of-the-source). |
| Weak | 30-54 | Citations present but vague (e.g., "FamilySearch" with no record/title). |
| Poor | 0-29 | No citations or unsourced assertions. |
Anchor: Mills, *Evidence Exploded* (full citation form); BCG Standard 13.

## Composite Computation
```
composite = sum(dimension_score_i * weight_i)
```
Default weights: source_reliability 0.25, evidence_consistency 0.25, proof_strength 0.25, dna_corroboration 0.15, citation_quality 0.10 (sum = 1.0).

**DNA absent handling:** When `dna_data.available` is false, redistribute the DNA weight across the other four dimensions proportionally (do not let absence silently zero the composite). The redistributed weights must be stated in the payload's `weights` field. Example with no DNA: source_reliability ~0.294, evidence_consistency ~0.294, proof_strength ~0.294, citation_quality ~0.118.

Weights may be adjusted per case (e.g., raise DNA weight for a `dna_match` scenario) but any deviation from defaults must be justified in the final report and the chosen weights recorded in the payload.

## Procedure
1. Read `evidence_payload.json` and `framework_payload.json`.
2. For each of the five dimensions, select the matching band descriptor from the evidence, assign a numeric score within the band, write a one- or two-sentence justification, and record citation indices pointing into the evidence payload.
3. Determine weights (default, or case-adjusted with justification). If DNA is absent, redistribute.
4. Compute `composite` = weighted mean, rounded to integer.
5. Set `confidence` from the evidence payload's degradation flag and the weakest dimension's band (Weak/Poor -> low; Moderate -> medium; Strong/Excellent -> high).
6. Validate against the Stage 4 quality gate.

## Output
`scoring_payload.json` conforming to the schema in `skills/main.md` (Stage 4).

## Quality Gate
- [ ] All five dimensions scored (DNA may be 0 with explicit "N/A" band when no DNA data).
- [ ] Every dimension score carries a justification AND at least one citation index.
- [ ] Band descriptor recorded per dimension and matches the numeric score's range.
- [ ] Weights recorded and sum to 1.0; deviations from default justified.
- [ ] DNA-absent redistribution applied and stated when applicable.
- [ ] `composite` equals the weighted mean (verify arithmetic).
- [ ] `confidence` set and consistent with the weakest band.
- [ ] Payload is schema-valid JSON.

## Frameworks Referenced
- BCG, *Genealogy Standards* (Standards 13, 24; GPS components).
- Mills, *Evidence Explained* and Evidence Analysis map.
- ISOGG Shared cM Project; Bettinger, *Family Tree Guide to DNA Testing*; DNA Painter.
- Rose, *Genealogical Proof Standard* (conflict resolution).
# CLAUDE.md -- Genealogy / Family History Analyzer (idea 121)

## Skill Identity
- **Name / slug:** `genealogy-family-history-analyzer`
- **Tagline:** Genealogy / Family History Analyzer
- **Source idea:** #121 (`ideas.md`)
- **Cluster:** Lifestyle & Personal (`lifestyle-personal`)
- **Current phase:** Complete (Phases 0-5 done; production-grade, opensource-ready)

## Problem This Skill Solves
Family-history researchers accumulate records and DNA matches but struggle to
evaluate source reliability, resolve conflicting evidence, and avoid "same-name"
errors in their family tree.

This skill becomes **a professional genealogist who applies the Genealogical
Proof Standard and rigorous source evaluation**. It is research-first, grounds
every score in named world-renowned frameworks, challenges its own assumptions
before concluding, and produces a professional artifact: a multi-dimensional
score plus a prioritized improvement roadmap.

## Harness Flow Summary
1. **Intake** -> `sub-profile-intake` gathers structured inputs (schema-validated).
2. **Gate / framework** -> `sub-framework-selector` selects and justifies the
   evaluation framework(s) via a decision tree.
3. **Research** -> WebSearch/WebFetch enriches evidence from authoritative
   sources (graceful degradation to `SECOND-KNOWLEDGE-BRAIN.md` if unavailable).
4. **Scoring** -> `sub-scoring-engine` produces a 0-100 multi-dimensional
   scorecard (5 dimensions, band descriptors, weighted composite).
5. **Roadmap** -> `sub-improvement-roadmap` prioritized plan (effort x impact).
6. **Quality gate** -> devil's-advocate review before final output.

No hard safety/compliance gate; standard quality gates apply.

## Sub-skills
- `skills/sub-profile-intake.md` -- Capture research question, known ancestors,
  sources held, DNA data availability; validate required fields.
- `skills/sub-framework-selector.md` -- Apply GPS and the relevant
  evidence-analysis and DNA methods via a scenario decision tree.
- `skills/sub-scoring-engine.md` -- Score source reliability, evidence
  consistency, proof strength, DNA corroboration, citation quality (rubric +
  bands + weighted composite).
- `skills/sub-improvement-roadmap.md` -- Recommend records to seek and analyses
  to run, ranked by impact / effort.
- `skills/cross-skill-registry.md` -- Cross-skill wiring for the
  Lifestyle & Personal cluster (shared sub-skills + scoring-scale alignment).

## Tools Required
- `WebSearch`, `WebFetch` -- live evidence gathering.
- `Read`, `Write` -- artifact production.
- `Bash`/`python` -- run `tools/knowledge_updater.py`.

## Knowledge Sources (crawl targets)
- FamilySearch Research Wiki (MediaWiki API)
- ISOGG DNA wiki (MediaWiki API)
- Board for Certification of Genealogists (sitemap)
- National Genealogical Society (sitemap)

## Supporting Tools
- `tools/knowledge_updater.py` -- stdlib pipeline (MediaWiki APIs + sitemap
  crawls + dedup + scoring) that grows `SECOND-KNOWLEDGE-BRAIN.md`. Optional
  crawl4ai enrichment. Weekly cron recommended.

## Testing
- `tests/test_skill_structure.py` -- structural validation of skill files,
  frontmatter, required sections, schemas, seeded brain (offline).
- `tests/test_knowledge_updater.py` -- offline unit tests for the crawler
  (scoring, hashing, dedup, append, filtering).
- `tests/test-scenarios.md` -- 12 end-to-end + gate regression scenarios with
  expected behavior and pass criteria.

Run: `python tests/test_skill_structure.py && python tests/test_knowledge_updater.py`
(or `python -m pytest tests/ -q` if pytest is installed).

## Development Status (all phases complete)
- [x] Phase 0 -- Research & Skill Architecture
- [x] Phase 1 -- Core Sub-Skills
- [x] Phase 2 -- Main Harness + Quality Gates
- [x] Phase 3 -- SECOND-KNOWLEDGE-BRAIN pipeline (production-ready; first live
      crawl deferred to production run to conserve resources)
- [x] Phase 4 -- Testing & Validation (12 scenarios + automated tests, all green)
- [x] Phase 5 -- Integration & Cross-Skill Wiring

## Related Root Docs
- `PROJECT-detail.md` -- full technical spec.
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` -- phase roadmap.
- `SECOND-KNOWLEDGE-BRAIN.md` -- living knowledge base (seeded with 11
  authoritative references).
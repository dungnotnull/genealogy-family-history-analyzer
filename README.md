# Genealogy / Family History Analyzer

> A Claude Skill that turns Claude into a professional genealogist who applies the
> **Genealogical Proof Standard (GPS)** and rigorous source evaluation. It scores
> a research question or lineage conclusion across five evidence dimensions,
> resolves conflicts, and outputs a prioritized improvement roadmap.

[![Phase](https://img.shields.io/badge/phases-0--5%20done-success)]()
[![Tests](https://img.shields.io/badge/tests-20%20offline-green)]()
[![Python](https://img.shields.io/badge/python-3.8%2B-blue)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

---

## Table of Contents
1. [What it does](#what-it-does)
2. [Why it exists](#why-it-exists)
3. [How it works (harness flow)](#how-it-works-harness-flow)
4. [Scoring model](#scoring-model)
5. [Frameworks used](#frameworks-used)
6. [Project structure](#project-structure)
7. [Quick start](#quick-start)
8. [Knowledge base updater](#knowledge-base-updater)
9. [Testing](#testing)
10. [Example scenarios](#example-scenarios)
11. [Output format](#output-format)
12. [Quality gates](#quality-gates)
13. [Cross-skill integration](#cross-skill-integration)
14. [Configuration](#configuration)
15. [Roadmap and status](#roadmap-and-status)
16. [Contributing](#contributing)
17. [License](#license)

---

## What it does

Give it a family-history research question (e.g. "Who are the parents of John
Smith, blacksmith of Sullivan County, TN, circa 1820?") plus whatever records and
DNA matches you already have, and it returns a professional, evidence-graded
report:

- A **multi-dimensional 0-100 scorecard** across Source reliability, Evidence
  consistency, Proof strength, DNA corroboration, and Citation quality.
- A **weighted composite score** with the weights justified for your case.
- A **prioritized improvement roadmap** of records to seek and analyses to run,
  ranked by impact divided by effort.
- A **devil's-advocate review** where the skill attacks its own conclusions
  before presenting them.
- A **full source list** with access dates.

Every judgment is grounded in a named, citable framework. No invented facts, no
ad-hoc criteria.

## Why it exists

Family-history researchers accumulate records and DNA matches but struggle to:

- Evaluate **source reliability** (is this an original record, a derivative, an
  authored narrative, or an unsourced online tree?).
- **Resolve conflicting evidence** (two records disagree on a birth year).
- Avoid **"same-name" errors** (two men, same name, same county).
- Integrate **DNA evidence** correctly (what does a 380 cM match actually imply?).
- Know when a conclusion meets a real **proof standard** versus being a guess.

This skill enforces a research-first, reproducible, evidence-graded process
instead of opinion.

## How it works (harness flow)

A six-stage pipeline. Each stage emits a strictly-typed JSON payload that the
next stage consumes; a stage cannot run until the previous stage's payload
passes its quality gate.

```
[1] sub-profile-intake        -> intake_payload.json
[2] sub-framework-selector    -> framework_payload.json
[3] evidence gathering        -> evidence_payload.json
        (WebSearch / WebFetch; fallback: SECOND-KNOWLEDGE-BRAIN.md)
[4] sub-scoring-engine        -> scoring_payload.json
[5] sub-improvement-roadmap   -> roadmap_payload.json
[6] quality-gate / devil's advocate -> final Markdown report
```

1. **Intake** collects the research question, subject identity with at least one
   disambiguator (same-name protection), sources held (typed by evidence tier),
   DNA data, conflicts, and confidence.
2. **Framework selection** chooses the named framework(s) that fit the scenario
   type and justifies each choice.
3. **Evidence gathering** searches authoritative sources, preferring the highest
   evidence tier. If web tools are unavailable it degrades to the knowledge base
   and says so.
4. **Scoring** scores the five dimensions, each with a cited justification and
   band descriptor, then computes the weighted composite.
5. **Roadmap** builds a prioritized action list; the top item always targets the
   lowest-scoring dimension.
6. **Quality gate** runs a devil's-advocate pass before emitting the artifact.

## Scoring model

| Dimension | Default weight | Governs |
|-----------|----------------|---------|
| Source reliability | 0.25 | Trustworthiness of underlying sources (Mills source class + information quality). |
| Evidence consistency | 0.25 | Agreement among independent sources on the focal conclusion. |
| Proof strength | 0.25 | Whether assembled evidence meets a proof standard (direct/indirect/negative; sufficiency). |
| DNA corroboration | 0.15 | Whether DNA corroborates the documentary conclusion (shared-cM, triangulation). |
| Citation quality | 0.10 | Completeness and correctness of citations (Mills Evidence Explained form). |

Composite = weighted mean of the five dimensions. Weights are surfaced to the
user and justified per case. When DNA is unavailable, the DNA weight is
redistributed across the other four (not zeroed) and disclosed.

Each dimension uses the same five bands so scores are comparable:

| Band | Score range |
|------|-------------|
| Excellent | 90-100 |
| Strong | 75-89 |
| Moderate | 55-74 |
| Weak | 30-54 |
| Poor | 0-29 |

## Frameworks used

All world-renowned and citable:

- **Genealogical Proof Standard (GPS)** - Board for Certification of Genealogists,
  *Genealogy Standards*.
- **Evidence Explained** - Elizabeth Shown Mills, source classification and
  citation form.
- **Evidence analysis map** - Mills: direct / indirect / negative evidence;
  original / derivative / authored sources; primary / secondary / unknown
  information.
- **DNA evidence integration** - ISOGG Shared cM Project, DNA Painter, WATO
  (What Are the Odds?), Blaine T. Bettinger.
- **Conflict resolution and proof argument** - BCG; Christine Rose.
- **GEDCOM data-quality checks** - GEDCOM 5.5.1 spec.

## Project structure

```
genealogy-family-history-analyzer/
+- CLAUDE.md                          # skill identity and dev status
+- PROJECT-detail.md                  # full technical spec
+- PROJECT-DEVELOPMENT-PHASE-TRACKING.md
+- README.md                          # this file
+- SECOND-KNOWLEDGE-BRAIN.md          # living knowledge base (seeded)
+- skills/
|   +- main.md                        # harness, schemas, quality gates
|   +- sub-profile-intake.md          # Stage 1: intake + validation
|   +- sub-framework-selector.md      # Stage 2: framework decision tree
|   +- sub-scoring-engine.md          # Stage 4: 5-dimension rubric
|   +- sub-improvement-roadmap.md     # Stage 5: prioritized roadmap
|   +- cross-skill-registry.md        # Phase 5: cluster wiring
+- tools/
|   +- knowledge_updater.py           # stdlib knowledge-base crawler
+- tests/
    +- test-scenarios.md              # 12 end-to-end + gate scenarios
    +- test_skill_structure.py        # structural validation (offline)
    +- test_knowledge_updater.py      # crawler unit tests (offline)
```

## Quick start

This is a Claude Skill: the `.md` files under `skills/` are the skill program.
Point your Claude Skill loader at the repository (or copy `skills/` into your
skills directory) and invoke it with a research question.

Minimal invocation example (in a Claude session with the skill loaded):

> Who are the parents of John Smith, a blacksmith of Sullivan County, Tennessee,
> born around 1820? I have the 1850 census (age 35), a family Bible (says 1818),
> and a 1942 delayed birth record (says 1819). No DNA.

The skill will run intake, select frameworks, gather evidence, score, build a
roadmap, run the devil's-advocate gate, and return the full report.

If essentials are missing, it asks targeted questions before proceeding (it never
guesses identity).

## Knowledge base updater

`tools/knowledge_updater.py` grows `SECOND-KNOWLEDGE-BRAIN.md` from authoritative
sources. It is **stdlib-only** (no required dependencies) and idempotent.

Sources:
- FamilySearch Research Wiki (MediaWiki API)
- ISOGG DNA wiki (MediaWiki API)
- Board for Certification of Genealogists (sitemap)
- National Genealogical Society (sitemap)

Run it:

```
python tools/knowledge_updater.py
python tools/knowledge_updater.py --dry-run
python tools/knowledge_updater.py --since 2026-01-01
python tools/knowledge_updater.py --limit 30 --sources familysearch,isogg
python tools/knowledge_updater.py --no-enrich --verbose
```

Options:
- `--dry-run` - print candidate entries as JSON; do not write.
- `--since YYYY-MM-DD` - keep only entries dated on/after this date.
- `--limit N` - max entries per sitemap source (default 20).
- `--sources a,b,c` - comma list of source keys
  (familysearch, isogg, bcg, ngs).
- `--enrich` / `--no-enrich` - fetch page text to fill abstracts (default on).
- `--brain PATH` - target knowledge-base file.
- `--verbose` - debug logging.

De-duplication uses a SHA-256 hash of the URL plus a normalized-title hash,
stored as HTML comment markers, so re-running never produces duplicate rows.
`crawl4ai` is optional and used only for JS-rendered pages when installed.

Schedule a weekly cron for automatic knowledge refresh.

## Testing

Offline tests, no network or model required:

```
python tests/test_skill_structure.py
python tests/test_knowledge_updater.py
```

Or, if pytest is installed:

```
python -m pytest tests/ -q
```

Current results: 11 structural tests + 9 crawler unit tests = 20 passing.

## Example scenarios

The skill is validated against 12 scenarios (see `tests/test-scenarios.md`):

1. Conflicting birth years (original vs derivative, conflict resolution).
2. Same-name brick wall (indirect evidence, FAN club, DNA disambiguation).
3. DNA match interpretation (380 cM, relationship range, triangulation).
4. Unsourced online tree (reliability downgrade, GEDCOM defects, re-sourcing).
5. Proof argument readiness (all five GPS components assessed).
6. Negative evidence case.
7. DNA vs documentary conflict (WATO, targeted follow-up).
8. Migration / record-gap case.
9. Indirect-evidence parentage.
10. Citation remediation (convert to Mills form).
11. Gate regression: missing required intake fields (must block).
12. Gate regression: tool degradation (must fall back to knowledge base).

## Output format

The final artifact is a Markdown report with these sections, in order:

1. Summary (subject, research question, composite score, top 3 findings).
2. Framework Applied (named frameworks + one-sentence justification each).
3. Scorecard (Dimension, Score, Band, Justification, Citation).
4. Detailed Analysis (per-dimension narrative).
5. Improvement Roadmap (Action, Target, Effort, Impact, Priority, Owner,
   Expected Effect, Rationale).
6. Devil's-Advocate Review (counterarguments and how each was resolved).
7. Assumptions, Confidence and Limitations.
8. Sources (every citation, numbered, with access date).

## Quality gates

Before any final output, all of these must be true:

- Framework selection justified to the user (criterion named, not just the
  framework name).
- Every dimension score has a cited justification.
- Composite is the weighted mean using stated, justified weights.
- Roadmap items each carry effort + impact + owner + rationale and are sorted by
  priority; the top item targets the lowest-scoring dimension.
- Assumptions, confidence, and limitations stated.
- Devil's-advocate pass completed and documented.
- No fabricated citations; every URL/DOI recorded with access date.

## Cross-skill integration

This skill belongs to the **Lifestyle & Personal** cluster. Shared sub-skills
(`sub-profile-intake`, `sub-scoring-engine`, `sub-improvement-roadmap`) export
stable JSON schemas so sibling skills can reuse them without copy-paste
divergence. Cluster-wide conventions: 0-100 composite with the five bands above,
effort S/M/L, impact 1-5, priority = impact / effort_cost. See
`skills/cross-skill-registry.md`.

## Configuration

- Scoring weights: defaults in `skills/sub-scoring-engine.md`; adjustable per
  case with justification recorded in the payload.
- Crawler sources and queries: `SOURCES` and `DOMAIN_KEYWORDS` in
  `tools/knowledge_updater.py`.
- Knowledge base path: `SECOND-KNOWLEDGE-BRAIN.md` at repo root (override with
  `--brain`).

## Roadmap and status

All development phases are complete:

- Phase 0 - Research and Skill Architecture: DONE
- Phase 1 - Core Sub-skills: DONE
- Phase 2 - Main Harness + Quality Gates: DONE
- Phase 3 - SECOND-KNOWLEDGE-BRAIN pipeline: DONE
- Phase 4 - Testing and Validation: DONE
- Phase 5 - Integration and Cross-skill Wiring: DONE

Production-grade and opensource-ready. Live network crawl, WebSearch/WebFetch
evidence runs, and any model pull/train are deferred to the production run to
conserve resources; the code paths are complete and validated offline.

## Contributing

Contributions are welcome. Please:

1. Keep skill `.md` schemas additive-only (bump a `schema_version` field when
   changing them).
2. Keep every score tied to a named framework - never ad-hoc criteria.
3. Add or update a scenario in `tests/test-scenarios.md` for any behavior change.
4. Ensure `python tests/test_skill_structure.py` and
   `python tests/test_knowledge_updater.py` pass before submitting.
5. Do not introduce hard runtime dependencies in `tools/knowledge_updater.py`
   (keep crawl4ai optional).

## License

Released under the MIT License. See the repository for license terms. The
underlying genealogical frameworks and cited sources remain the property of
their respective authors and publishers; this project cites them for evaluation
purposes.
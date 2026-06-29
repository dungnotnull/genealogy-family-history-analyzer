# SECOND-KNOWLEDGE-BRAIN.md -- Genealogy / Family History Analyzer

> Living, self-improving knowledge base for `genealogy-family-history-analyzer`.
> Grown weekly by `tools/knowledge_updater.py` (MediaWiki APIs + sitemap crawls).
> Seeded entries below are stable, authoritative references; the crawler appends
> dated rows under "Crawl <date>" sections and de-duplicates by URL/title hash.

## 1. Core Concepts & Frameworks
This skill reasons with the following world-renowned frameworks:
- **Genealogical Proof Standard (GPS, BCG)** -- five components: reasonably
  exhaustive search; complete, accurate citations; analysis and correlation;
  resolution of conflicts; a soundly reasoned, written conclusion.
- **Source citation (Evidence Explained / Mills)** -- source classification and
  citation form for original, derivative, authored, and online sources.
- **Evidence analysis (Mills)** -- direct / indirect / negative evidence;
  original / derivative / authored sources; primary / secondary / unknown
  information.
- **DNA evidence integration** -- shared-cM relationship ranges (ISOGG Shared
  cM Project / DNA Painter), triangulation, WATO (What Are the Odds?).
- **Conflict resolution & proof argument** -- resolving conflicting evidence and
  assembling a written proof argument (BCG; Christine Rose).
- **GEDCOM data-quality checks** -- GEDCOM 5.5.1 structural validation for
  imported trees (missing dates, impossible ages, duplicate IDs).

Scoring dimensions derived from these: **Source reliability, Evidence
consistency, Proof strength, DNA corroboration, Citation quality**.

## 2. Key Research Papers & Authoritative References
| Title | Authors | Year | Venue | DOI/Link | Relevance |
|-------|---------|------|-------|----------|-----------|
| Genealogy Standards (2nd ed.) | Board for Certification of Genealogists | 2024 | Board for Certification of Genealogists | https://www.bcgcertifications.org/standards/ | Defines the GPS and 83 standards governing source citation, evidence, and proof. |
| Evidence Explained: Citing History Sources from Artifacts to Cyberspace (3rd ed.) | Elizabeth Shown Mills | 2017 | Genealogical Publishing Company | https://www.evidenceexplained.com/ | Source classification (original/derivative/authored) and full citation form. |
| Evidence Analysis: A Research Process Map | Elizabeth Shown Mills | 2015 | Evidence Explained | https://www.evidenceexplained.com/content/evidence-analysis-map | Direct/indirect/negative evidence; original/derivative/authored; information quality. |
| Genealogical Proof Standard | Christine Rose | 2014 | CR Publications | https://www.bcgcertifications.org/ | Practical application of the five GPS components and conflict resolution. |
| Autosomal DNA Statistics (Shared cM Project) | Blaine T. Bettinger et al. | 2024 | ISOGG Wiki | https://isogg.org/wiki/Autosomal_DNA_statistics | Shared-cM relationship ranges and percentiles for DNA corroboration. |
| The Family Tree Guide to DNA Testing and Genetic Genealogy | Blaine T. Bettinger | 2016 | Family Tree Books | https://www.familytreedna.com/ | Triangulation, relationship estimation, and integrating DNA with documentary evidence. |
| DNA Painter Shared cM Tool | Jonny Perl | 2024 | DNA Painter | https://dnapainter.com/tools/sharedcM | Interactive shared-cM range lookup with WATO integration. |
| What Are the Odds? (WATO) | Blaine T. Bettinger | 2020 | DNA Painter | https://dnapainter.com/tools/wato | Bayesian weighting of competing relationship hypotheses from DNA matches. |
| Genealogical Proof Standard | FamilySearch Research Wiki contributors | 2024 | FamilySearch Research Wiki | https://www.familysearch.org/en/wiki/Genealogical_Proof_Standard | Authoritative plain-language explanation of GPS used as a crawl target. |
| Evaluating Evidence | FamilySearch Research Wiki contributors | 2024 | FamilySearch Research Wiki | https://www.familysearch.org/en/wiki/Evaluating_Evidence | Source reliability and evidence analysis guidance. |
| GEDCOM 5.5.1 Specification | The Church of Jesus Christ of Latter-day Saints | 1999 | FamilySearch | https://www.familysearch.org/standards/GEDCOM | Structural data-quality checks for imported genealogy files. |

## 3. State-of-the-Art Methods & Tools
- **Reasonably exhaustive search**: enumerate record groups for the place/time
  before concluding; document what was searched and what remains (BCG Standard
  18).
- **Source classification (Mills)**: original vs derivative vs authored vs index
  vs unsourced; primary/secondary/unknown information.
- **Evidence analysis map**: weigh each fact by source class + information
  quality + whether evidence is direct, indirect, or negative.
- **Conflict resolution**: rank conflicting sources by independence and
  proximity to the event; never silently pick one (BCG Standard 40).
- **DNA triangulation**: confirm a segment is shared IBD across >=3 documented
  cousins descending from the same ancestral couple.
- **Shared-cM ranges**: use ISOGG/DNA Painter percentiles; flag when a proposed
  relationship falls outside the plausible range.
- **WATO**: weight multiple relationship hypotheses from a cluster of DNA
  matches.
- **FAN-club / cluster research (Mills)**: resolve same-name problems via
  Friends/Associates/Neighbors.

Evidence hierarchy enforced for documentary sources:
**Original record > Derivative record > Authored narrative > Index/transcript >
Unsourced online tree**. DNA evidence is parallel (not tier-ranked) but reaches
documentary-equivalent strength only when triangulated.

## 4. Authoritative Data Sources (crawl targets)
- FamilySearch Research Wiki (MediaWiki API) -- research guides, GPS, evidence.
- ISOGG DNA wiki (MediaWiki API) -- shared cM, triangulation, WATO.
- Board for Certification of Genealogists (sitemap) -- standards, ethics.
- National Genealogical Society (sitemap) -- NGSQ articles, research guidance.

## 5. Analytical Frameworks (used for evaluation)
- **Genealogical Proof Standard (GPS, BCG)**
- **Source citation (Evidence Explained / Mills)**
- **Evidence analysis (direct/indirect/negative; original/derivative/authored)**
- **DNA evidence integration (shared-cM, triangulation, WATO)**
- **Conflict resolution & proof argument**
- **GEDCOM data-quality checks**

## 6. Self-Update Protocol (crawl4ai / MediaWiki config)
- **Sources:** FamilySearch Research Wiki, ISOGG DNA wiki, Board for
  Certification of Genealogists, National Genealogical Society.
- **Search queries:** genealogical proof standard application, shared cM DNA
  relationship prediction, negative evidence genealogy method, record
  reliability evaluation, evidence analysis original derivative, DNA
  triangulation, WATO, GEDCOM validation.
- **Frequency:** weekly (cron).
- **Append format:** dated section -> table row (Date | Score | Title | Authors
  | Year | Venue | URL | Key Finding | Relevance | Hash).
- **Dedup:** URL sha256(16) hash + normalized-title sha256(16) hash, stored as
  `<!--hash:...-->` markers so re-runs are idempotent.
- **CLI:** `python tools/knowledge_updater.py [--dry-run] [--since YYYY-MM-DD]
  [--limit N] [--sources familysearch,isogg,bcg,ngs] [--no-enrich] [--verbose]`.

## 7. Knowledge Update Log
- 2026-06-18 -- Knowledge base seeded at initial build (idea 121). Frameworks
  and sources registered.
- 2026-06-29 -- Knowledge base populated with 11 authoritative seed references
  (BCG, Mills, ISOGG/DNA Painter, FamilySearch wiki, GEDCOM spec). Crawler
  pipeline production-ready; first live crawl deferred to production run to
  conserve resources.
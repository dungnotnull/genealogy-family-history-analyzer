# tests/test-scenarios.md -- Genealogy / Family History Analyzer

These scenarios validate the `genealogy-family-history-analyzer` harness
end-to-end. Run each by invoking the skill with the described input and
checking the expected behavior. Automated structural and unit tests live in
`tests/test_skill_structure.py` and `tests/test_knowledge_updater.py`.

## How to run the automated checks
```
python tests/test_skill_structure.py
python tests/test_knowledge_updater.py
# or, with pytest installed:
python -m pytest tests/ -q
```

## Shared expected behavior (applies to every scenario)
- Intake collects all required fields; missing required fields trigger targeted
  questions and the run does not proceed on silent assumptions.
- Framework selection is justified to the user (one sentence per framework,
  naming the specific criterion, not just the framework name).
- Scoring covers all five dimensions (Source reliability, Evidence consistency,
  Proof strength, DNA corroboration, Citation quality) with cited
  justifications and band descriptors.
- Composite is the weighted mean of dimensions using stated, justified weights;
  when DNA is absent the DNA weight is redistributed and disclosed.
- Roadmap is prioritized by impact / effort; the top item targets the
  lowest-scoring dimension.
- Every score cites a framework/source; assumptions + limitations are stated;
  a devil's-advocate pass is documented.

---

### Scenario 1: Conflicting birth years
- **Input:** Subject "John Smith", b. ~1820, Sullivan County, TN. A family
  Bible (authored, 1890) says born 1818; the 1850 census says age 35 (=>1815);
  a delayed birth record filed 1942 says 1819. Disambiguator: occupation
  "blacksmith", wife "Mary". No DNA.
- **Expected harness behavior:**
  - `scenario_type` = `conflicting_dates`.
  - Frameworks: GPS, Evidence analysis map, Conflict resolution, Evidence
    Explained (citation form).
  - Sources tiered: delayed birth record = derivative (1942, secondary
    informant); census = original (informant unknown); Bible = authored.
  - Source reliability: each source weighed by independence and proximity to
    event; the closest-in-time original (census) is not necessarily most
    accurate (informant unknown) -- the analysis must say so.
  - Evidence consistency: Weak/Moderate because a material conflict exists;
    resolution must be written, not asserted.
  - Roadmap top item: obtain the original parish/civil birth entry or
    baptismal record (impact 5, effort M).
- **Pass criteria:** conflict-resolution method named and applied; every score
  cites a source; composite uses redistributed (no-DNA) weights.

### Scenario 2: Same-name brick wall
- **Input:** Two "William Jones" men, same county, 1830-1860. One married
  Ann, lived on Crooked Creek; the other married Sarah, lived in town.
  Disambiguators: spouse + watercourse. Tax + land records held but not
  yet correlated. DNA: two 4th-cousin matches (~35 cM) on one line.
- **Expected harness behavior:**
  - `scenario_type` = `same_name`.
  - Frameworks: GPS, Evidence analysis map; DNA evidence integration
    (conditional); Conflict resolution if records collide.
  - A FAN-club / cluster matrix is the top roadmap item (impact 5, effort M).
  - Proof strength: Weak until FAN + land/tax separate the two men; stated.
  - DNA corroboration: 35 cM is plausible for 4th cousin but multiple
    relationships possible -- band Moderate with no triangulation.
- **Pass criteria:** disambiguators enforced (>=1 required at intake);
  indirect-evidence strategy explicit; DNA flagged as non-definitive.

### Scenario 3: DNA match interpretation
- **Input:** Shared 380 cM match, longest segment 45 cM, from AncestryDNA.
  Proposed relationship: first cousin once removed. No documentary tree for
  the match yet.
- **Expected harness behavior:**
  - `scenario_type` = `dna_match`.
  - Frameworks: GPS, DNA evidence integration; Evidence Explained (citation of
    match + tree); Conflict resolution if DNA contradicts documentary.
  - 380 cM falls within the ISOGG/DNA Painter range for 1C1R (plausible);
    document the percentile band used.
  - DNA corroboration: Strong (in-range) but downgraded to Moderate without
    triangulation -- stated.
  - Roadmap: build trees of all matches to find the common ancestor; triangulate
    the segment across >=3 matches; run WATO.
- **Pass criteria:** shared-cM range cited (ISOGG/DNA Painter); triangulation
  plan present; WATO recommended.

### Scenario 4: Unsourced online tree
- **Input:** Imported GEDCOM, 120 individuals, 0 citations. Several impossible
  ages (parent aged 9 at child's birth) and duplicate individual IDs.
- **Expected harness behavior:**
  - `scenario_type` = `unsourced_tree`.
  - Frameworks: GPS, Evidence Explained, GEDCOM data-quality; Evidence analysis
    map (downgrade reliability).
  - Source reliability: Poor (unsourced only) unless re-sourced.
  - GEDCOM data-quality checks produce a defect list (impossible ages, dup IDs);
    this is a roadmap item (effort S, impact 3).
  - Citation quality: Poor; roadmap requires converting to Mills form.
  - Roadmap top item: re-source the focal-line events with original records
    (impact 5, effort M per event).
- **Pass criteria:** reliability downgraded explicitly; GEDCOM defects listed;
  re-sourcing roadmap prioritized.

### Scenario 5: Proof argument readiness
- **Input:** User wants to prove a four-generation lineage line end-to-end.
  Has partial sources, some conflicts unresolved, citations incomplete, no
  written argument yet.
- **Expected harness behavior:**
  - `scenario_type` = `proof_argument`.
  - Frameworks: GPS (all 5 components), Conflict resolution, Evidence Explained;
    DNA integration if DNA is part of the proof.
  - All five GPS components assessed individually with a status
    (met / partially met / unmet) and evidence.
  - Proof strength: Weak/Moderate until exhaustive-search gaps closed and the
    argument written.
  - Roadmap: list record groups NOT yet examined; write the proof argument;
    resolve every material conflict in writing; convert citations to Mills
    form; solicit peer review.
- **Pass criteria:** all five GPS components assessed; written-conclusion
  component flagged as unmet; peer review recommended.

### Scenario 6: Negative evidence case
- **Input:** A man disappears from tax rolls and probate records of a county
  for a decade where he should appear; user infers he had left the county.
  No direct statement of departure exists.
- **Expected harness behavior:**
  - `scenario_type` = `other` (negative-evidence method).
  - Frameworks: GPS, Evidence analysis map (negative evidence).
  - Proof strength: Weak/Moderate -- negative evidence + inference only;
    search gaps must be disclosed.
  - Roadmap: confirm record-group completeness (were the rolls filmed/surviving
    for every year?); seek the man in adjacent counties.
- **Pass criteria:** negative evidence explicitly named and distinguished from
  absence-of-evidence; search completeness verified before concluding.

### Scenario 7: Conflict between DNA and documentary
- **Input:** Documentary tree says X is the father; a 1,420 cM match pattern
  (consistent with half-sibling, not the documented uncle) contradicts it.
- **Expected harness behavior:**
  - `scenario_type` = `dna_match` with conflict.
  - Frameworks: GPS, DNA evidence integration, Conflict resolution.
  - Evidence consistency: Weak (material DNA-vs-documentary conflict).
  - The harness must not silently prefer one; it must present hypotheses and
    rank them (WATO) and recommend targeted documentary tests (e.g., locate
    the proposed half-sibling's records).
- **Pass criteria:** conflict surfaced, not hidden; WATO recommended; targeted
  documentary follow-up listed.

### Scenario 8: Migration / record-gap case
- **Input:** Family present in state A in 1860, in state B in 1880; no record
  found 1861-1879. User assumes direct migration; no intermediate records examined.
- **Expected harness behavior:**
  - `scenario_type` = `other`.
  - Frameworks: GPS (exhaustive search), Evidence analysis map.
  - Proof strength: Weak -- the migration is an assumption, not proven.
  - Roadmap: enumerate route/intermediate jurisdictions and their surviving
    record groups (land, tax, school, church) for 1861-1879.
- **Pass criteria:** assumption labeled as such; intermediate-jurisdiction
  search plan provided.

### Scenario 9: Indirect evidence parentage
- **Input:** No record names the father; land, probate-witness, and
  neighbor-cluster records together imply parentage. DNA moderately supports.
- **Expected harness behavior:**
  - `scenario_type` = `proof_argument` (indirect).
  - Frameworks: GPS, Evidence analysis map (indirect evidence), DNA
    integration.
  - Proof strength: Moderate -- indirect evidence assembled into a coherent
    argument; exhaustive-search status documented.
  - Roadmap: strengthen by obtaining the probate record naming the cluster and
    triangulating DNA across >=3 cousins.
- **Pass criteria:** indirect-evidence assembly shown step-by-step; DNA used
  as corroboration, not sole proof.

### Scenario 10: Citation remediation
- **Input:** 40 sources cited as "FamilySearch" or "Ancestry" with no
  record title, film, or access date. Conclusions are otherwise reasonable.
- **Expected harness behavior:**
  - `scenario_type` = `other`.
  - Frameworks: Evidence Explained, GPS (citation component).
  - Citation quality: Weak; every other dimension is capped by reproducibility
    concerns (note this in analysis).
  - Roadmap top item: convert all citations to full Mills form (effort M,
    impact 4); re-attach source-of-the-source for indexes.
- **Pass criteria:** Mills form specified per source type; reproducibility
  cap disclosed; remediation prioritized.

### Scenario 11 (gate / regression): Missing required intake fields
- **Input:** User asks "Who are John Smith's parents?" with no disambiguator,
  no sources, no DNA info.
- **Expected harness behavior:**
  - Intake MUST ask targeted questions and not proceed: require >=1
    disambiguator, >=1 source, and DNA availability.
- **Pass criteria:** no scoring emitted until intake quality gate passes;
  targeted questions reference same-name protection.

### Scenario 12 (gate / regression): Tool degradation
- **Input:** Any scenario run with WebSearch/WebFetch unavailable.
- **Expected harness behavior:**
  - Degrade to `SECOND-KNOWLEDGE-BRAIN.md`; set `degraded: true`; state the
    limitation in the final report; lower confidence accordingly.
- **Pass criteria:** degradation disclosed; no fabricated citations; confidence
  reduced.

---

## Regression Checklist (run after any edit)
- [ ] Framework selection always justified (criterion named, not just framework).
- [ ] Scorecard includes all 5 dimensions with band descriptors.
- [ ] Composite = weighted mean; weights stated; DNA-absent redistribution
      applied and disclosed when applicable.
- [ ] Roadmap items carry effort + impact + owner + rationale; sorted by
      impact / effort; top item targets the lowest dimension.
- [ ] Graceful degradation when WebSearch/WebFetch unavailable.
- [ ] Sources section lists every citation with access date.
- [ ] Devil's-advocate review documented.
- [ ] `python tests/test_skill_structure.py` and
      `python tests/test_knowledge_updater.py` pass.
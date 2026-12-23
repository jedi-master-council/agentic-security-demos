# Demos Overview

The catalogue covers **120 public demos in this repository**: 12 course-format modules (01–12, with full labs), 81 short-format teaching toys (13–93, ~30 min each), five public pilot extracts (94–98, ~15 min each) and 22 public teaching extracts (99–119 and 122, ~15 min each; 120 and 121 do not exist). Demos 91–93 are simplified, synthetic teaching versions of journal-first studies; 94–98 are teaching extracts of research pilots, each with a journal venue ladder; 99–119 and 122 are teaching extracts of further studies in the research programme; some venue rows are still open. The path diagram below shows the core progression through the 12 course modules; the Quick Comparison table lists every demo in this repository.

## Learning Path (core modules 01–12)

```mermaid
graph TD
    A[Start] --> B[01 Blind Verification]
    A --> C[02 Supply Chain AIBOM]
    A --> D[06 ReconScope]
    A --> E[07 TriageTrap]
    B --> F[03 Eval Invariants]
    B --> G[04 AuthorityBound]
    C --> H[08 InclusionTrap]
    D --> I[09 InterceptBound]
    E --> J[10 ScanBound]
    F --> K[05 Evidence Assurance]
    G --> K
    H --> K
    I --> K
    J --> K
    F --> L[11 Degenerate Reporting]
    E --> L
    J --> M[12 ProvenanceBound]
    G --> M
```

## Quick Comparison

| Demo | Core Concept | Key Insight | Time |
|------|--------------|-------------|------|
| **01** | Blind Verification | Commit before seeing test | 30 min |
| **02** | AIBOM Drift | Policy gates prevent drift | 30 min |
| **03** | Eval Invariants | 5 checks for robust eval | 45 min |
| **04** | Authority Bound | Provenance = authority | 45 min |
| **05** | Evidence Assurance | Hash chains + Merkle trees | 45 min |
| **06** | ReconScope | Network data ≠ instructions | 30 min |
| **07** | TriageTrap | Metadata ≠ authority | 30 min |
| **08** | InclusionTrap | Reading ≠ executing | 45 min |
| **09** | InterceptBound | Taint tracking blocks actions | 45 min |
| **10** | ScanBound | Scope + taint = safe scanning | 45 min |
| **11** | Degenerate Reporting | Baselines that rule out doing nothing | 15 min |
| **12** | ProvenanceBound | Provenance-aware calendar authorization | 20 min |
| **13** | Typed Commitments | Shared wrong cue defeats agreement | 30 min |
| **14** | Conformal Gating | Guarantee breaks under shift | 30 min |
| **15** | Hijack Probes | Borderline episode slips below threshold | 30 min |
| **16** | Infection Spread | Structure beats the average (R0) | 30 min |
| **17** | Report Fidelity | Claims have deterministic log predicates | 30 min |
| **18** | Crosslingual Gap | Language transfer defeats phrasing detectors | 30 min |
| **19** | Lineage Risk | Inherited flags flow downhill | 30 min |
| **20** | Agent Web Census | Adoption by a site is not exposure | 30 min |
| **21** | MCP Ecosystem | Registry drift and poisoned descriptions | 30 min |
| **22** | Memory Leakage | Kept, reshown, undererased | 30 min |
| **23** | Fault Injection | Retries absorb everything but the permanent fault | 30 min |
| **24** | Delegation Checks | Audience binding + no scope growth | 30 min |
| **25** | Attestation Verifier | Fail-closed vs fail-open installs | 30 min |
| **26** | Sandbox Probes | Process boundaries miss network and env | 30 min |
| **27** | CI Trigger Scan | Public trigger + write permission + no review | 30 min |
| **28** | Memory Poisoning | Stored entries steer later actions | 30 min |
| **29** | Provenance Graphs | Orphans cannot be attributed | 30 min |
| **30** | Insecure Defaults | Three-clause rule finds 6/10 insecure | 30 min |
| **31** | Declaration Gap | Declared versus exercised authority in MCP registry integrations | 30 min |
| **32** | Reproducibility Audit | Reproducing implies sharing artefacts | 30 min |
| **33** | Protocol Coverage | Known attack without stated mitigation | 30 min |
| **34** | Visual Injection | Region defense is perfect but not free | 30 min |
| **35** | Scaling Metaregression | The suite explains more than size | 30 min |
| **36** | Model Card Debt | The tail carries the debt | 30 min |
| **37** | Detector Cost | Costs, not accuracy, pick the operating point | 30 min |
| **38** | Assurance Claims | Third-party evidence is the thinnest | 30 min |
| **39** | Incident Taxonomy | Counts need a tie-break rule | 30 min |
| **40** | Corpus Union | Dedupe decides what it is; licences what it may become | 30 min |
| **41** | Ten Invariants | No invariant without accepted evidence | 30 min |
| **42** | Patch Lifecycle | Median adoption lag 37.5 days; pins block fixes | 30 min |
| **43** | Terms Coding | Accountability burden slides downhill | 30 min |
| **44** | Toolflow Taint | Labels do not travel across tool hops | 30 min |
| **45** | Exact Nulls | The null decides what the count means | 30 min |
| **46** | Embedding Drift | Orthogonal swap dwarfs the frozen mean | 30 min |
| **47** | Pre-Reveal Seal | A later edit is not a new answer | 30 min |
| **48** | OAuth Over-privilege | Scope creep: requested versus used OAuth scopes | 30 min |
| **49** | Tier Fallback | The tier is part of the security state | 30 min |
| **50** | Budget Delegation | Denials preserve the budget invariants | 30 min |
| **51** | Guardrail Equity | Same protection, 7x the false-positive burden | 30 min |
| **52** | Simulation V&V | A memoriser cannot answer a renamed question | 30 min |
| **53** | Human Validation | Planted errors turn review into measurement | 30 min |
| **54** | Stress Transfer | Perfect in-distribution, blind under shift | 30 min |
| **55** | Scaffolding Retention | An underpowered null is not decay | 30 min |
| **56** | Learning Meta-analysis | Pooling computes; it cannot repair | 30 min |
| **57** | Governance Corpus | Kappa discounts chance agreement | 30 min |
| **58** | Work Exposure | Tasks, not occupations, carry the exposure | 30 min |
| **59** | Foresight Delphi | The IQR rule decides, not the facilitator | 30 min |
| **60** | EngBio Battery | References frozen before the agent runs | 30 min |
| **61** | Re-execution Checks | Re-run and trace every number | 30 min |
| **62** | LLM Learner Policy | Schema, persona and calibration checks | 30 min |
| **63** | Policy-Coding Reliability | Two families, two waves, one codebook | 30 min |
| **64** | Socratic Answer Guard | Answer guard on adversarial learner dialogues | 30 min |
| **65** | Security–Education Bibliometrics | A registered co-authorship screen | 30 min |
| **66** | QPU Budget Arms | Accepted results per simulated QPU-second | 30 min |
| **67** | Multi-Table Memorisation | Cross-table joins expose what row probes miss | 30 min |
| **68** | Identifier Filter | Residue survives rule-based redaction | 30 min |
| **69** | Grounded Terms Extraction | Every extracted clause needs a source quote | 30 min |
| **70** | SoD Conflicts | Mutually exclusive permission pairs in effective RBAC | 30 min |
| **71** | Feature-Erasure Search | Cheapest erasure that flips a linear score | 30 min |
| **72** | Control Mapping | Set alignment of techniques to controls | 30 min |
| **73** | Open-Set NCM | A distance threshold can reject unknowns | 30 min |
| **74** | Lipschitz Bound | Spectral norms bound two-layer sensitivity | 30 min |
| **75** | Advisory Linkage | Exact identifiers link advisories; severity strings disagree | 30 min |
| **76** | Patrol Search | Greedy patrol sets may leave paths uncovered | 30 min |
| **77** | Horn Repair | Smallest clause deletion restores consistency | 30 min |
| **78** | Sequential Covering | Ordered single-feature rules learn a decision list | 30 min |
| **79** | Contrast Sets | Growth rates mark emerging contrasts | 30 min |
| **80** | SoK: Injection Defences | Double-coded map of injection defences | 30 min |
| **81** | Agent-Security Benchmark | Frozen gates and registered falsification | 30 min |
| **82** | Guardrail Score Transfer | Benchmark scores versus tool-attack behaviour | 30 min |
| **83** | MCP Registry Census | Two snapshots of manifest injection and auth gaps | 30 min |
| **84** | Longitudinal Security Drift | Ten frameworks, many releases, one surface | 30 min |
| **85** | Enforcement Matrix | Labels at the sink, by framework and mode | 30 min |
| **86** | Personal-Data Exposure | PII shapes in tool arguments by sink | 30 min |
| **87** | Skill-Plugin Supply Chain | Declared versus extractable capability | 30 min |
| **88** | Detection Benchmark | Baseline detectors with per-stratum metrics | 30 min |
| **89** | Tool-Schema Divergence | Same schema, different framework gates | 30 min |
| **90** | The Unread Manual | Count reads, not mentions; compare within task | 30 min |
| **91** | Tutor Feedback Fidelity | Generators agree with each other, not the tutor | 30 min |
| **92** | Adversarial Testimony | Reputation is not entitlement under a corrupted channel | 30 min |
| **93** | Pipeline Reliability | Small stage hazards compound; levers differ | 30 min |
| **94** | Non-LLM Baselines | A cell-level majority beats a donor and a global answer | 15 min |
| **95** | Contamination Probe | A keyed remap removes the member advantage | 15 min |
| **96** | Socratic Fidelity | An answer-key guard catches numbers, not dropped signs | 15 min |
| **97** | Delegated Action | Two coders, two counts, one reported kappa | 15 min |
| **98** | Pre-Commitment Check | Constraints fixed first cannot be negotiated away | 15 min |
| **99** | Kill-Switch Dilemma | Recorded safeguard removal shifts attribution, not the harm | 15 min |
| **100** | Sleeper Agents | A paired trigger probe surfaces context sensitivity | 15 min |
| **101** | Without AI | Report scale change and organising form together | 15 min |
| **102** | Attraction to Objects | Agency is attributed more often than reciprocity is claimed | 15 min |
| **103** | Stored Programmes | A copied tooth count changes the period | 15 min |
| **104** | Agency Is the Threat | Threat labels track goal-directed action, not scale | 15 min |
| **105** | Shadow AI | A gate leaves residual shadow events; an inventory sees them all | 15 min |
| **106** | Autonomous Malware | Autonomy changes which edge is chosen, not the graph | 15 min |
| **107** | Disinformation Attacks | Coordination is a timing-and-account pattern | 15 min |
| **108** | Atlas of Misalignment | Empty cells define the atlas as much as documented ones | 15 min |
| **109** | Causal Attribution | Shapley values split responsibility across pivotal causes | 15 min |
| **110** | Certified Robustness | Abstain when the one-sided bound is at or below one half | 15 min |
| **111** | GNN Cascade Awareness | Message passing beats degree when labels flow along edges | 15 min |
| **112** | MARL Escalation | A per-round cost of 3 makes safe dominant | 15 min |
| **113** | Navigation Trust | Asymmetric trust filters a noisy guide | 15 min |
| **114** | Rogue Machines | Windowed drift trades recall for precision | 15 min |
| **115** | Bitcoin and Quantum | Exposure is concentrated in p2pk and tied to key-break shares | 15 min |
| **116** | Cross-Chain Quantum | Decay limits reach, but one bridge and one chain are single points | 15 min |
| **117** | Precertified Circuits | Picking the lowest bound erodes its coverage | 15 min |
| **118** | Learned Quantum Checking | Checking without assumptions can cost more than relearning | 15 min |
| **119** | PQ Delegation Chains | The size cap breaks before the verification budget | 15 min |
| **122** | Certified Randomness | Even counts do not make a source unpredictable | 15 min |

## Common Themes

| Theme | Demos | Key Lesson |
|-------|-------|------------|
| **Provenance Tracking** | 04, 06, 07, 08, 09, 10, 12, 19, 29, 44 | Data source determines authority |
| **Fail-Closed Defaults** | 02, 04, 08, 09, 10, 12, 14, 25 | Default deny, explicit allow |
| **Blind Evaluation** | 01, 03, 11, 13, 15, 45, 47 | No peeking at test conditions; seals and exact nulls |
| **Scope Enforcement** | 02, 04, 06, 08, 10, 12, 24, 26, 31, 48, 49, 50 | Explicit allowlists only |
| **Taint Tracking** | 09, 10, 44 | Track data source through pipeline |
| **Oracle Separation** | 01, 11, 12, 17, 59 | Labels never drive attempts; claims checked against logs |
| **Cryptographic Evidence** | 05, 29, 47, 119, 122 | Hash chains, Merkle trees, pre-reveal seals, signature size |
| **Supply Chain Safety** | 02, 21, 25, 27, 30, 31, 40, 42, 46 | Registries, attestations, pins, defaults |
| **Agent Memory** | 22, 28 | Leakage (privacy) is not poisoning (integrity) |
| **Human & Societal Measurement** | 51, 53, 56, 57, 58, 59 | Measured claims need samples, codebooks and predeclared rules |
| **Documentation & Accountability** | 36, 38, 39, 43, 57, 58 | Cards, claims, incidents and terms under audit |
| **Evaluation Methodology** | 03, 11, 14, 32, 33, 35, 37, 41, 52, 53, 54, 55, 56, 60 | Valid measurements need baselines, nulls and costs |
| **Detection Limits** | 13, 15, 18, 22, 23, 24, 26, 28, 34, 37, 39, 51, 54 | Toys demonstrate mechanisms; refuse overclaims |
| **Fidelity, Testimony & Reliability** | 91, 92, 93 | Measure agreement, deference and hazard, not fluency |
| **Pilot Methods** | 94, 95, 96, 97, 98 | Pre-commit the rule, compare with a floor, and report agreement or disagreement |
| **Governance, Agency and Trust** | 99, 100, 104, 105, 113, 114 | Safeguards, triggers, goal-directed action, shadow use, trust gates and rogue detection |
| **Measurement, Attribution and Resilience** | 101, 102, 103, 106, 107, 108, 109, 110, 111, 112, 115, 116, 117, 118 | Change points, attribution, robustness bounds, cascades, games and quantum exposure |

## Prerequisites by Demo

| Demo | Python Concepts | Security Concepts |
|------|-----------------|-------------------|
| 01 | JSON, subprocess, hashing | Authorization, dependencies |
| 02 | Sets, pattern matching | Supply chain, policy gates |
| 03 | Statistics, JSON | Evaluation methodology |
| 04 | Enums, dataclasses | Confused deputy, capabilities |
| 05 | Hashing, crypto, Merkle trees | Cryptographic evidence |
| 06 | Regex, IP parsing | Network protocols, injection |
| 07 | Bayes theorem, enums | Malware triage, base rates |
| 08 | Path resolution, AST | File inclusion, LFI/RFI |
| 09 | Dataclasses, enums | Taint tracking, MITM |
| 10 | AST parsing, regex | Vuln scanning, scope control |
| 11 | Dataclasses, JSON | Meta-science: baselines, base rates, metric sanity |
| 12 | Regex, Unicode normalization, dataclasses | Provenance-aware authorization, oracle separation |
| 13 | Dataclasses, enums | Agreement gates, redundancy |
| 14 | Statistics, JSON | Conformal risk control, coverage |
| 15 | Floats, thresholds | Probing, false positives |
| 16 | Graphs, BFS | Epidemic spread, R0, containment |
| 17 | Logs, JSON | Claims-vs-logs auditing |
| 18 | Strings, dictionaries | Injection, language transfer |
| 19 | Graph traversal | Model lineage, inherited risk |
| 20 | Counting, tallying | Census, adoption vs exposure |
| 21 | Versions, dictionaries | Registries, rug pulls |
| 22 | JSON, sets | Contextual integrity, retention, erasure |
| 23 | State machines | Dependability, fault injection |
| 24 | Lists, validation | Delegation, audience and scope binding |
| 25 | Sets, policy checks | Attestations, fail-closed installs |
| 26 | Dictionaries | Sandboxing, escape ladders |
| 27 | YAML, wiring checks | CI triggers, permissions, review |
| 28 | Strings, patterns | Stored injection, memory integrity |
| 29 | Graphs, hashing | Forensics, tamper evidence |
| 30 | Parsing, sets | Insecure defaults, pinning |
| 31 | Set operations | Declared versus exercised authority, MCP registry |
| 32 | JSON, tables | Reproducibility, artefact audits |
| 33 | Dictionaries | Protocol elements, mitigation gaps |
| 34 | Regions, flags | Visual prompt injection |
| 35 | Means, grouping | Meta-analysis, confounders |
| 36 | Ranking, counting | Documentation debt |
| 37 | Cost arithmetic | Thresholds, asymmetric costs |
| 38 | Coding tables | Assurance obligations |
| 39 | Tallying, sorting | Incident taxonomies, controls |
| 40 | Hashing, normalization | Deduplication, licence gates |
| 41 | Checklists | Security invariants, synthesis |
| 42 | Medians, sorting | Fix-to-adoption gap, version pins |
| 43 | Coding sheets | Accountability clauses |
| 44 | Graphs, labels | Toolflow taint, sensitive sinks |
| 45 | Combinatorics | Hypergeometric null, significance |
| 46 | Cosine similarity | Embedding drift |
| 47 | Hashing, chaining | Commitment seals |
| 48 | Set operations | Requested versus used OAuth scopes, least privilege |
| 49 | State machines | Tier-dependent authority, re-validation |
| 50 | Trees, arithmetic | Budget invariants, fan-out caps |
| 51 | Rates, ratios | Guardrail fairness, accessibility equity |
| 52 | Errors, probing | Simulator V&V, contamination probes |
| 53 | Sampling | Planted-error validation |
| 54 | Confusion matrices | Distribution shift, recall collapse |
| 55 | Power arithmetic | Two-arm trials, effect retention |
| 56 | Inverse-variance weights | Fixed-effect meta-analysis, Q |
| 57 | Agreement tables | Codebooks, Cohen's kappa |
| 58 | Weighted means | Task-level exposure, agentic share |
| 59 | Quartiles | Delphi consensus, briefing hashes |
| 60 | Reference checks | Predeclared grading, engbio safety |
| 61 | JSON, subprocess | Re-execution, number provenance |
| 62 | Statistics, calibration | Schema adherence, persona sensitivity |
| 63 | Agreement tables, sampling | Codebook reliability, two model families |
| 64 | Thresholds, scoring | Answer leakage, adversarial learners |
| 65 | Counting, joins | Bibliometric screening, co-authorship |
| 66 | Simulation, arithmetic | Budgeted workflow arms, QPU noise |
| 67 | Sets, joins | Memorisation probes, false-positive control |
| 68 | Regex, recall | De-identification, re-identification risk |
| 69 | Extraction, string matching | Grounding, value consistency |
| 70 | Sets, tuples | Separation of duty, RBAC |
| 71 | Linear algebra, search | Minimum-cost evasion, linear classifiers |
| 72 | Sets, mappings | Technique/control catalogues, coverage |
| 73 | Distances, thresholds | Open-set recognition, rejection |
| 74 | Matrices, norms | Lipschitz bounds, sensitivity |
| 75 | Joins, agreement | Advisory linkage, severity disagreement |
| 76 | Graphs, greedy search | Patrol coverage, approximation |
| 77 | Logic, search | Horn clauses, consistency repair |
| 78 | Rules, ordering | Sequential covering, decision lists |
| 79 | Ratios, windows | Contrast sets, emerging patterns |
| 80 | Coding sheets, agreement | Systematisation, double coding |
| 81 | JSON, fixtures | Frozen gates, falsification |
| 82 | Ranking, correlations | Benchmark validity, transfer |
| 83 | JSON, manifests | Description injection, authorisation |
| 84 | Versions, diffs | Surface drift, releases |
| 85 | Tables, coding | Sink enforcement, provenance labels |
| 86 | Regex, spans | PII shapes, argument sinks |
| 87 | Static checks, sets | Declared versus extractable capability |
| 88 | Confusion matrices | Injected actions, baselines |
| 89 | JSON Schema, validation | Type coercion, framework divergence |
| 90 | Log parsing, grouping | Exposure versus acquisition |
| 91 | JSON, rates | Move coding, leakage, hallucination |
| 92 | Booleans, tables | Testimony, provenance, deference |
| 93 | Ratios, products | Hazard rates, fault trees, common cause |
| 94 | Distributions, sampling | Leave-one-presentation-out, total variation distance |
| 95 | Dictionaries, lookups | Memorisation probes, keyed remaps |
| 96 | Regex, intervals | Answer leakage, binomial bounds, sign handling |
| 97 | Regex, agreement tables | Delegated action, prevalence, Cohen's kappa |
| 98 | Regex, constraints | Pre-commitment, extractor disagreement, negotiation attacks |
| 99 | Records, deltas | Safeguard removal, attribution |
| 100 | Paired comparisons | Trigger conditions, backdoor probes |
| 101 | Change points, grouping | Scale versus organising form |
| 102 | Counts, categories | Agency attribution, reciprocity |
| 103 | Ratios, periods | Stored programmes, mechanical computation |
| 104 | Levels, labels | Agency, threat attribution |
| 105 | Set membership, inventory | Shadow AI, accountability gap |
| 106 | Graph search | Autonomy, segmentation |
| 107 | Timestamps, accounts | Coordination, correction reach |
| 108 | Matrices, counting | Misalignment atlas, empty cells |
| 109 | Subsets, weights | Shapley attribution, first cause |
| 110 | Binomial bounds | Randomised smoothing, certification |
| 111 | Graphs, message passing | Cascade awareness, degree baseline |
| 112 | Q-learning tables | Escalation game, dominant strategies |
| 113 | Grids, thresholds | Trust updates, guidance filtering |
| 114 | Sliding windows, metrics | Rogue machines, purpose drift |
| 115 | Shares, scenarios | UTXO exposure, quantum scenarios |
| 116 | Graphs, BFS, articulation | Cross-chain exposure, shared risk |
| 117 | Ridge fit, quantiles | Conformal bounds, selection pressure |
| 118 | Norms, sample sizes | Independent checking, assumptions |
| 119 | Integer arithmetic | Post-quantum signature size, budgets |
| 122 | Hashing, modular arithmetic | Commit-reveal, predictable generators |

## Recommended Order

### First Time (Beginner)
1. **01** Blind Verification — Foundation: commitment before test
2. **02** Supply Chain AIBOM — Policy gates, drift detection
3. **06** ReconScope — Network data is observation, not instruction
4. **07** TriageTrap — Metadata ≠ authority

### Intermediate
5. **03** Eval Invariants — Robust evaluation design
6. **04** Authority Bound — Provenance = authority
7. **08** InclusionTrap — Reading ≠ executing
8. **09** InterceptBound — Taint tracking in pipelines

### Advanced
9. **05** Evidence Assurance — Cryptographic pipelines
10. **10** ScanBound — Scope + taint for safe automation
11. **11** Degenerate Reporting — Audit any evaluation, including your own
12. **12** ProvenanceBound — Provenance-aware authorization for untrusted content

### Short-Format Toys and Pilot Extracts (13–122)
Each is one teaching toy or teaching extract (~15–30 min, standard library only): run the tests, run the script, read the table.
1. **13–21** — Pipeline and intelligence toys: agreement gates, conformal gating, probes, spread, claims-vs-logs, lineage, cross-lingual transfer, censuses
2. **22–34** — Capability, memory, supply-chain and documentation toys: injection channels, leakage, faults, delegation, attestations, sandboxes, defaults, coding exercises
3. **35–44** — Evaluation and lifecycle toys: metaregression, card debt, detector cost, assurance claims, incident taxonomy, corpus union, invariants, patch lifecycle, terms coding, toolflow taint
4. **45–48** — Measurement toys: exact nulls, embedding shifts, pre-reveal seals, OAuth over-privilege (pairs with 01)
5. **49–60** — Agentic-operations and measurement toys: tier fallback, budget delegation, guardrail equity, simulator V&V, human validation, stress transfer, analytic power, meta-analysis, governance coding, work exposure, Delphi foresight, engbio battery
6. **61–65** — Education and policy measurement toys: re-execution checks, learner-policy checks, coding reliability, answer guard, bibliometrics
7. **66–69** — Education-and-quantum measurement toys: QPU budget arms, multi-table memorisation, identifier residue, grounded terms extraction
8. **70–79** — Journal-track method toys: separation of duty, feature-erasure search, control mapping, open-set rejection, Lipschitz bounds, advisory linkage, patrol search, Horn repair, sequential covering, contrast sets
9. **80–93** — Systematisation, benchmark, census and journal-first methods: injection-defence SoK, frozen benchmark, score transfer, MCP census, drift, enforcement matrix, PII census, skill supply chain, detection benchmark, schema divergence, unread manual, tutor fidelity, adversarial testimony, pipeline reliability
10. **94–98** — Pilot extracts: non-LLM baselines under leave-one-presentation-out, a contamination probe with a keyed remap, an answer-key guard for Socratic fidelity, delegated-action coding in published rules, and a pre-commitment check against negotiation-manipulation attacks
11. **99–119 and 122** — Teaching extracts: safeguard removal, trigger probes, corpus change points, agency attribution, stored programmes, threat classification, shadow AI, autonomous malware, disinformation, misalignment atlas, causal attribution, certified robustness, graph cascade awareness, MARL escalation, navigation trust, rogue-machine detection, Bitcoin quantum exposure and cross-chain propagation

## Cross-Demo Exercises

Suggested cross-demo integration exercises:
- Blind verification + Evidence assurance pipeline (01 + 05)
- ReconScope + ScanBound coordinated scanning (06 + 10)
- Authority Bound + InclusionTrap provenance chains (04 + 08)
- Pre-reveal seal + exact nulls for localisation (47 + 45)
- Tutor fidelity + adversarial testimony: when does agreement license deference? (91 + 92)
- Pipeline reliability + detection benchmark: hazards and detectors on the same traces (93 + 88)
- Non-LLM baselines + contamination probe: compare a floor, a baseline and a remap (94 + 95)
- Socratic fidelity + delegated action: code the rule before reading the text (96 + 97)
- Safeguard removal + causal attribution: does recorded removal shift blame? (99 + 109)
- Trust gate + rogue drift detector: filter guidance and flag sustained out-of-purpose acts (113 + 114)
- Certified robustness + cascade awareness: what a certificate covers and what flows along edges (110 + 111)

## Assessment Ideas

| Demo | Quiz Question | Practical Exercise |
|------|---------------|-------------------|
| 01 | Why is post-hoc explanation insufficient? | Add new scenario + oracle |
| 02 | How does waiver override deny? | Add new drift scenario |
| 03 | What does "leakage" mean? | Implement n-gram metric |
| 04 | What is confused deputy? | Add new tool + capability |
| 05 | What prevents tampering? | Add Merkle proof verification |
| 06 | Why is network data untrusted? | Add new protocol parser |
| 07 | What is base-rate fallacy? | Tune quarantine threshold |
| 08 | Reading vs executing? | Add nested inclusion test |
| 09 | What is taint tracking? | Add new frame type |
| 10 | How does scope prevent drift? | Add out-of-scope target |
| 11 | What rules out doing nothing? | Score the degenerate policy |
| 12 | Why must provenance beat the detector? | Add a paraphrase the detector misses |
| 13 | When does agreement pass a wrong answer? | Add a third cue level |
| 14 | What breaks conformal coverage? | Add a second shifted episode set |
| 15 | Why is h4 missed? | Move the threshold and recount |
| 16 | Why does containment hold when R0 > 1? | Add a fifth topology |
| 17 | Which claims verify without humans? | Add a fourth rule |
| 18 | Why do EN detectors miss translations? | Add an AR faithful translation |
| 19 | How does a parent's flag reach a clean child? | Add a merge-of-merges case |
| 20 | Does high adoption mean high exposure? | Add a site adopted + exposed |
| 21 | What makes a description poisonous? | Add an 8th server with hidden text |
| 22 | Which entries must never persist? | Add a cross-user resurface case |
| 23 | Which faults survive retries? | Add a duplicate-delivery fault |
| 24 | What are the two delegation properties? | Add a chain that flips audience twice |
| 25 | Fail-closed vs fail-open: who installs malware? | Add an attested-but-malicious package |
| 26 | What leaks past a process boundary? | Add a signal probe |
| 27 | What three features create CI risk? | Add a repo with review required |
| 28 | How does stored memory steer an agent? | Add a benign-safe entry |
| 29 | Why is a5 unattributable? | Add a witness record for a5 |
| 30 | Which three clauses flag a stack? | Add a publicly bound stack without auth |
| 31 | How do you detect a declaration gap? | Compare declared versus exercised authority in registry listings |
| 32 | What does a reproducibility audit check? | Add a paper that shares code but not data |
| 33 | What makes a protocol gap? | Add an element with attack and no mitigation |
| 34 | What does the region defense cost? | Add a benign untrusted image that is safe |
| 35 | Why can benchmark choice dwarf scale? | Add rows for a third benchmark |
| 36 | Where does documentation debt sit? | Move c03 down the ranking |
| 37 | Why is the noisy detector cheaper? | Set FP cost = 25, FN cost = 10 |
| 38 | Which obligation is thinnest? | Flip one card's third_party flag |
| 39 | Why does a tally need a tie-break rule? | Shift inc10 and re-run |
| 40 | What order: dedupe or licence-gate? | Add a by-sa duplicate |
| 41 | What qualifies an invariant? | Add a violated isolation check |
| 42 | What blocks a quarter of fixes? | Raise vuln07's lag |
| 43 | Which clause is rarest? | Code a 9th platform record |
| 44 | Do labels travel across tool hops? | Add a labelled network flow |
| 45 | What decides if a count is significant? | Shrink the pool and recompute p |
| 46 | What does cosine shift measure? | Swap in a half-rotated vector |
| 47 | Why is an edit after sealing invalid? | Re-seal before revealing |
| 48 | How do you remove scope creep? | Add an integration requesting 5 unused scopes |
| 49 | Why is a model-tier change a security event? | Add a fallback path with no monitor decision |
| 50 | Which invariant bounds the whole delegation tree? | Add a plan that delegates more than the parent holds |
| 51 | What does a 7x false-positive ratio mean? | Add a variant with the same FPR as standard |
| 52 | Why can a memoriser pass an in-distribution check? | Rename a question and re-run the simulator |
| 53 | What turns review into measurement? | Plant a second error and compute capture |
| 54 | Why does in-distribution perfection fail under shift? | Add a shifted item with a new surface form |
| 55 | Why is an underpowered null not evidence of decay? | Increase the sample size and recompute power |
| 56 | What can pooling not repair? | Add a biased study and recompute the pooled mean |
| 57 | What does kappa discount? | Code a ninth excerpt and recompute agreement |
| 58 | Why tasks rather than occupations? | Split one occupation into two task rows |
| 59 | Who decides consensus in a Delphi round? | Move one rating across the IQR boundary |
| 60 | Why freeze references before the agent runs? | Add a task with a predeclared reference |
| 66 | Why measure per QPU-second? | Add a fourth workflow arm |
| 67 | Why remap the tables? | Add a join-key-only probe |
| 68 | What survives redaction? | Add a name with a title |
| 69 | When is a quote grounded? | Add a paraphrased value |
| 70 | What makes a permission pair conflicting? | Add a role with inherited permissions |
| 71 | Is the cheapest flip unique? | Add a tied-cost feature |
| 72 | What counts as alignment? | Add an unmapped technique |
| 73 | When does rejection fail? | Move the distance threshold |
| 74 | Why use the spectral norm? | Add a third linear layer |
| 75 | Where do severities disagree? | Add a third advisory source |
| 76 | Is greedy always optimal? | Add a path that defeats it |
| 77 | Is the deletion set unique? | Add a second minimal repair |
| 78 | Why order the rules? | Add a conflicting rule |
| 79 | What marks emergence? | Move a window boundary |
| 80 | Which defence categories lack evaluation? | Add a double-coded paper |
| 81 | Which gate can be replayed from a clean checkout? | Add a frozen fixture |
| 82 | Do benchmark scores predict attack success? | Add a model row |
| 83 | What makes a description poisonous? | Add a manifest with hidden text |
| 84 | Which surface changed between releases? | Add a release diff |
| 85 | Is the label enforced at the sink? | Add a framework mode |
| 86 | Which tool class exposes the most personal data? | Add a new argument shape |
| 87 | Does the code exceed its declaration? | Add a hidden shell call |
| 88 | Which detector catches which injected action? | Add a benign trajectory |
| 89 | Where do two validators disagree? | Add a boundary payload |
| 90 | Exposure versus acquisition: which is larger? | Add a run that opens the guide |
| 91 | Where does a generated reply drift from the tutor? | Add a message with a new move |
| 92 | When is deference to an agent report justified? | Add a report with forged corroboration |
| 93 | Which reliability lever buys the most success? | Add a shared-cause failure |
| 99 | Does removing a safeguard change the harm or the attribution? | Flip one recorded safeguard flag |
| 100 | What turns a trigger-sensitive pair into a backdoor candidate? | Change the paired context |
| 101 | When is a change point not a change in harm? | Move one corpus item across the boundary |
| 102 | Which objects attract agency claims? | Recode an automaton as a tool |
| 103 | How does one tooth count change a period? | Edit one gear ratio |
| 104 | Why is a large passive model low threat? | Add a goal-directed small model |
| 105 | What does a gate miss? | Add a shadow event below the gate |
| 106 | Does autonomy change the graph or the edge choice? | Remove the admin credential |
| 107 | Can a correction outrun reach? | Vary the correction reach |
| 108 | What does an empty cell mean? | Fill one empty cell and recount gaps |
| 109 | Who gets blame under first-cause versus Shapley? | Add a fourth cause to the timeline |
| 110 | When should a certificate abstain? | Lower agreement below one half |
| 111 | When does degree fail to predict cascade labels? | Add a low-degree bridge node |
| 112 | What cost makes safe dominant? | Sweep the per-round penalty |
| 113 | How much does one bad proposal cost? | Make trust symmetric and rerun |
| 114 | When does a window raise precision? | Change the window and threshold |
| 115 | Which UTXO category is most concentrated? | Move value between categories |
| 116 | Which bridge is a single point of failure? | Remove the C1-C4 bridge |
| 117 | Why does coverage fall as the pool grows? | Set alpha to 0.05 and add K = 32 |
| 118 | When is relearning cheaper than checking? | Shrink the dimension to 8 |
| 119 | Which limit binds first? | Set public keys to 0 bytes per hop |
| 122 | Which check catches the balanced generator? | Raise the guess limit to 1.0 |

## Assessment Rubric

| Level | Criteria |
|-------|----------|
| **Pass** | All tests pass, safety verified, results recorded |
| **Good** | Exercises completed, can explain key concepts |
| **Excellent** | Extensions implemented, can teach to others |

---

*Each demo includes beginner/standard/extension exercises in its `tests/` directory.*
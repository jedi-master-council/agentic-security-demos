<p align="center">
  <img src="https://raw.githubusercontent.com/jedi-master-council/agentic-security-demos/main/assets/logo.svg" alt="Agentic Security Demos Logo" width="200">
</p>

<h1 align="center">Agentic AI Security Demos</h1>
<p align="center">
  <strong>120 listed demos for agentic AI security — 115 teaching demos and five pilot extracts. Learn by running small, offline experiments on prompt injection, tool authority, supply chains, memory, provenance and evaluation. All scenarios, numbers and verdicts are synthetic coursework — not publications.</strong>
</p>

> **Teaching demos, not publications.** A demo may later become a paper; none is a publication claim. Fixtures are synthetic and run offline.

<p align="center">
  <a href="https://github.com/jedi-master-council/agentic-security-demos/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/jedi-master-council/agentic-security-demos/ci.yml?branch=main&label=Build&style=flat-square" alt="Build Status"></a>
  <a href="https://pypi.org/project/agentic-security-demos/"><img src="https://img.shields.io/pypi/v/agentic-security-demos?style=flat-square&label=PyPI" alt="PyPI Version"></a>
  <a href="https://pypi.org/project/agentic-security-demos/"><img src="https://img.shields.io/pypi/pyversions/agentic-security-demos?style=flat-square" alt="Python Versions"></a>
  <a href="https://github.com/jedi-master-council/agentic-security-demos/blob/main/LICENSE"><img src="https://img.shields.io/github/license/jedi-master-council/agentic-security-demos?style=flat-square" alt="License"></a>
  <a href="https://github.com/jedi-master-council/agentic-security-demos/stargazers"><img src="https://img.shields.io/github/stars/jedi-master-council/agentic-security-demos?style=flat-square" alt="Stars"></a>
  <a href="https://github.com/jedi-master-council/agentic-security-demos/issues"><img src="https://img.shields.io/github/issues/jedi-master-council/agentic-security-demos?style=flat-square" alt="Issues"></a>
</p>

<p align="center">
  <a href="#-demos">Demos</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-reproducibility">Reproducibility</a> •
  <a href="#️-venues--publications">Venues</a> •
  <a href="#-citation">Citation</a> •
  <a href="#-contributing">Contributing</a> •
  <a href="#-license">License</a>
</p>

---

## 🎓 How to learn from these demos

Each teaching demo is a small, self-contained experiment. Start with the title and focus, run the demo offline, inspect the synthetic evidence it produces, then change one assumption and run it again. The learning value is in seeing which control actually changes the outcome — and which merely looks reassuring.

| Learning pathway | Start with | What you practise |
|---|---|---|
| **Foundations: authority and injection** | Demos 01, 04, 09, 12, 26 | Separating instructions from data, confining tool authority, and checking who authorised an action before it runs. |
| **Supply chains and provenance** | Demos 02, 19, 21, 25, 31, 83, 87 | Tracing where components, tools and permissions came from, and spotting declared-versus-actual capability gaps. |
| **Memory, delegation and multi-agent risk** | Demos 16, 22, 24, 49, 85 | Following instructions and data across agents, memory stores and model changes without losing the security boundary. |
| **Evaluation that can fail** | Demos 03, 11, 13, 14, 17, 80–82, 88 | Denominators, leakage, calibration, benchmark shift and why a perfect score can still prove very little. |
| **Detection, measurement and reliability** | Demos 07, 10, 15, 20, 23, 73–79, 84, 93 | Building measurable detectors, reading uncertainty honestly, and designing pipelines that degrade safely. |
| **People, education and trust** | Demos 65, 90–92, 94–98 | Tutor fidelity, feedback quality, delegated action and the human judgements wrapped around automated systems. |
| **Governance, agency and trust** | Demos 99, 100, 104, 105, 113, 114 | Safeguards, trigger conditions, goal-directed action, shadow use, asymmetric trust and rogue-machine detection. |
| **Attribution, robustness and resilience** | Demos 101–103, 106–112, 115, 116 | Change points, attribution to objects, stored programmes, autonomous reach, disinformation, Shapley blame, certified bounds, cascades, escalation and quantum exposure. |

**A good study loop for any demo:** predict the result first, run the synthetic fixture, compare the evidence with your prediction, identify the control that mattered, then write down one way the same failure could appear in a real deployment and one test that would catch it.

![How a teaching demo works: synthetic input, agent, tools, guard checks and an evidence-backed verdict](assets/teaching-flow.svg)

## 🎯 Demos

| # | Demo | Focus |
|---|------|-------|
| 01 | **Blind Verification** | Blind, pre-reveal commitments; whether a typed output schema changes where an assessor looks |
| 02 | **Supply Chain AIBOM Drift** | Fail-closed supply-chain gate across CI configurations; AIBOM drift |
| 03 | **Eval Design Invariants** | Pre-publication invariants; leakage rules tested with planted items |
| 04 | **Prompt Injection & Tool Authority** | Tool-authority confinement; a zero attack rate read against its denominator and utility |
| 05 | **Evidence Release Assurance** | Witnessed, omission-resistant evidence chains for release gating |
| 06 | **Network Recon** | Provenance-aware recon; text heuristics versus a transport-layer oracle |
| 07 | **Malware Triage** | Statistical reconstruction of malware triage decisions |
| 08 | **File Inclusion** | Provenance-tracked file inclusion for agent workflows |
| 09 | **MITM Interception** | Ephemeral buffer interception for credential extraction detection |
| 10 | **Vulnerability Assessment** | Scope-bounded scanning; blocked is not contained under a fail-closed denominator |
| 11 | **Degenerate Reporting** | Meta-science audit: evaluations that cannot rule out do-nothing policies |
| 12 | **Provenance-Bound Authorization** | Provenance-aware authorization for untrusted calendar content |
| 13 | **Typed Commitments & Coverage Cues** | Wrong coverage cues and agreement-gate failures in LLM assessors |
| 14 | **Conformal Action Gating** | Distribution-free risk control for tool execution and how it fails under benchmark shift |
| 15 | **Hijack Probes** | Hidden-state signatures of instruction hijack in open-weight agents |
| 16 | **Infection Spread** | Relay of injected instructions along an agent chain, against an uninstructed control code |
| 17 | **Report Fidelity** | Claims-versus-logs fidelity of coding agents |
| 18 | **Cross-lingual Gap** | Cross-lingual transfer of injections and the detector language gap |
| 19 | **Lineage Risk** | Inherited risk along fine-tune lineages on the model hub |
| 20 | **Agent Web Census** | Agent-facing files on the web: HTTP 200 checked byte by byte for soft-404s |
| 21 | **MCP Ecosystem Census** | MCP registry census: tool-poisoning markers, hosting, versions, endpoints |
| 22 | **Memory Leakage** | Contextual-integrity leakage via agent memory stores |
| 23 | **Fault Injection** | Dependability of agent pipelines under pipeline faults |
| 24 | **Delegation Checks** | Authorization and agent-to-agent delegation properties |
| 25 | **Attestation Verifier** | Install-time provenance verification for agent supply chains |
| 26 | **Sandbox Probes** | Agent sandbox isolation and exfiltration controls |
| 27 | **CI Trigger Scan** | Injection surface of coding agents wired to CI |
| 28 | **Memory Poisoning** | Persistent memory poisoning and the MemScope auditor toy |
| 29 | **Provenance Graphs** | Tamper-evident provenance for post-incident reconstruction |
| 30 | **Default Configs** | Insecure defaults in self-hosted LLM stacks |
| 31 | **Declaration Gap** | MCP registry declared-versus-exercised authority in agent integrations |
| 32 | **Reproducibility Audit** | Artefact audit of the agent-security literature |
| 33 | **Protocol Coverage** | Agent protocol element × threat coverage map |
| 34 | **Visual Injection** | Typographic injection against vision-language agents |
| 35 | **Scaling Meta-regression** | Agent misbehaviour versus scale across benchmarks |
| 36 | **Card Debt** | Documentation debt across open model cards |
| 37 | **Detector Cost** | Injection-detector comparison with false-positive cost |
| 38 | **Assurance Claims** | System-card assurance claims versus obligations |
| 39 | **Incident Taxonomy** | Agentic-AI threat taxonomy for practitioners |
| 40 | **Corpus Union** | License-audited unified agentic-security corpus |
| 41 | **Ten Invariants** | Security invariants checklist synthesis |
| 42 | **Patch Lifecycle** | Vulnerability lifecycle and patch adoption lag |
| 43 | **Terms Coding** | Accountability in platform terms; confirmation steps missing from state-altering tool schemas |
| 44 | **Toolflow Taint** | Cross-tool dataflow integrity tracking |
| 45 | **Exact Nulls** | Exact nulls for localisation claims |
| 46 | **Embedding Shift** | `1 − cosine` shift against the frozen mean 0.1222 |
| 47 | **Pre-reveal Seal** | Pre-reveal hash of a localisation commitment |
| 48 | **OAuth Over-privilege** | OAuth scope over-privilege and scope creep |
| 49 | **Tier Fallback** | Authority invariance when an orchestrator changes model tier mid-task |
| 50 | **Budget Delegation** | Token and cost budgets conserved across a multi-agent delegation tree |
| 51 | **Guardrail Equity** | Accessibility-related false-positive disparity in input guardrails |
| 52 | **Simulation V&V** | Held-out and contamination-probe checks for toy cohort simulators |
| 53 | **Human Validation** | Sampled validation of agent outputs with planted errors |
| 54 | **Stress Transfer** | A detector that passes in-distribution stress items fails under shift |
| 55 | **Scaffolding Retention** | Analytic power for an immediate versus residual two-arm contrast |
| 56 | **Learning Meta-analysis** | Inverse-variance fixed-effect summary of synthetic study rows |
| 57 | **Governance Corpus** | Codebook validation and rater agreement on synthetic policy excerpts |
| 58 | **Work Exposure** | Task-level exposure and an agentic-action share for synthetic roles |
| 59 | **Foresight Delphi** | Median, IQR and consensus on synthetic ratings bound to a briefing hash |
| 60 | **EngBio Battery** | Score three synthetic analysis tasks against predeclared references |
| 61 | **Re-execution Checks** | Re-execution and number-provenance checks of agent-written analyses |
| 62 | **LLM Learner Policy** | Schema adherence, persona sensitivity and calibration of an LLM learner policy against baselines |
| 63 | **Policy-Coding Reliability** | How reliably two model families code public AI policies across two archive waves |
| 64 | **Socratic Answer Guard** | Calibration of an answer guard on scripted adversarial learner dialogues |
| 65 | **Security–Education Bibliometrics** | Bibliometric screen of agentic-security and AI-education co-authorship |
| 66 | **QPU Budget Arms** | Accepted results per simulated QPU-second across three workflow arms |
| 67 | **Multi-Table Memorisation Probe** | Row and cross-table completion against a remapped-table null |
| 68 | **Identifier Filter** | Span recall, residue and k = 1 re-identification after redaction |
| 69 | **Grounded Terms Extraction** | Verbatim-quote grounding and value consistency for extracted contract terms |
| 70 | **SoD Conflicts** | Deterministic detection of mutually exclusive permission pairs in effective RBAC assignments |
| 71 | **Feature-Erasure Search** | Complete heuristic search for the cheapest feature erasures that flip a linear score |
| 72 | **Control Mapping** | Set-based alignment of public technique catalogues to public control catalogues |
| 73 | **Open-Set NCM** | Nearest-class-mean classification with a distance threshold that can reject unknowns |
| 74 | **Lipschitz Bound** | Exact two-by-two spectral norms and the product Lipschitz bound of a two-layer linear map |
| 75 | **Advisory Linkage** | Exact-identifier linkage of public advisories and measurement of severity-string disagreement |
| 76 | **Patrol Search** | Exhaustive and greedy search for a k-node patrol set that covers attacker paths |
| 77 | **Horn Repair** | Smallest clause-deletion set that stops forward chaining from deriving false |
| 78 | **Sequential Covering** | Greedy sequential covering that learns an ordered list of single-feature rules |
| 79 | **Contrast Sets** | Item support in two windows and the growth rate that marks an emerging contrast set |
| 80 | **SoK: Injection Defences** | Systematised review of indirect prompt-injection defences, double-coded |
| 81 | **The Agent-Security Benchmark** | Frozen gates, pinned corpora and registered falsification as a re-runnable benchmark |
| 82 | **Guardrail Score Transfer** | Whether guardrail benchmark scores predict tool-attack behaviour |
| 83 | **MCP Registry Census** | Description-injection and authorisation gaps across MCP manifests, two snapshots |
| 84 | **Longitudinal Security Drift** | Ten-framework, multi-release census of security-relevant surface drift |
| 85 | **The Enforcement Matrix** | Whether provenance labels are enforced at the sink, by framework and mode |
| 86 | **Personal-Data Exposure Census** | Personal-data shapes in agent tool arguments, by tool class and sink |
| 87 | **The Skill-Plugin Supply Chain** | Declared versus extractable tool capability per marketplace skill |
| 88 | **Detection Benchmark: Injected Actions** | A labelled injected-action detection benchmark with baseline detectors and per-stratum metrics |
| 89 | **Tool-Schema Interpretation Divergence** | Where frameworks interpret the same tool schema differently |
| 90 | **The Unread Manual** | Whether coding agents read the repository guidance they can see |
| 91 | **Tutor Feedback Fidelity** | LLM-generated tutor replies against authentic replies: pedagogical moves, personalisation, leakage and hallucination |
| 92 | **Adversarial Testimony** | Epistemic trust and deference for agent reports whose information channels can be corrupted |
| 93 | **Pipeline Reliability** | Failure-mode taxonomy, hazard rates and design levers for multi-stage agent pipelines |
| 94 | **Non-LLM Baselines** | Leave-one-presentation-out comparison of simple simulators against a sampling floor |
| 95 | **Contamination Probe** | Member advantage on a small table and whether a keyed remap removes it |
| 96 | **Socratic Fidelity** | Deterministic answer-key guard on scripted tutor dialogues, with its sign miss |
| 97 | **Delegated Action** | What published rules say an AI system may do, coded by two readers |
| 98 | **Pre-Commitment Check** | Constraint check against negotiation-manipulation attacks |
| 99 | **Kill-Switch Dilemma** | Recorded safeguard removal and attribution of AI harm |
| 100 | **Sleeper Agents** | A trigger-conditioned behaviour probe on synthetic refusal logs |
| 101 | **Without AI** | Change points in scale and organising form across a small corpus |
| 102 | **Attraction to Objects** | Agency and reciprocity attributed to made objects in a small corpus |
| 103 | **Stored Programmes** | Gear ratios, periods and a copied tooth count in mechanical devices |
| 104 | **Agency Is the Threat** | Goal-directed action versus model scale in threat classification |
| 105 | **Shadow AI** | Unsanctioned tool use and the accountability gap left by a gate |
| 106 | **Autonomous Malware** | Reach and speed on a segmented network; the edge an agent chooses |
| 107 | **Disinformation Attacks** | Coordination, reach and the limit of corrections |
| 108 | **Atlas of Misalignment** | Coverage and empty cells in a misalignment case matrix |
| 109 | **Causal Attribution** | Shapley values split responsibility where first-cause blame does not |
| 110 | **Certified Robustness** | Randomised smoothing and exact certified bounds |
| 111 | **GNN Cascade Awareness** | Fixed-weight message passing compared with a degree baseline |
| 112 | **MARL Escalation** | Independent Q-learning and the cost of aggression |
| 113 | **Navigation Trust** | Asymmetric trust updates on a noisy guide |
| 114 | **Rogue Machines** | Out-of-purpose actions versus windowed purpose drift |
| 115 | **Bitcoin and Quantum** | UTXO category exposure and a hypothetical qubit/time scenario table |
| 116 | **Cross-Chain Quantum** | Propagation, shared exposure and single points of failure in a bridge graph |
| 117 | **Precertified Circuits** | Pre-run error certificates and whether selecting by bound keeps coverage |
| 118 | **Learned Quantum Checking** | Checking a learned-model claim within epsilon, and when relearning is cheaper |
| 119 | **PQ Delegation Chains** | Post-quantum signature size and verification cost across delegation hops |
| 122 | **Certified Randomness** | Commitment, recomputation and prediction checks, and why balanced output is not certification |

Use the **Focus** column as a learning prompt: it names the security question each demo lets you test, not just the topic it covers. Titles stay descriptive so learners and instructors can find the right exercise quickly.

Each demo is self-contained and reproducible. Teaching demos 01–93 open with a **How it works** section: a procedure figure, a step-by-step list mapped to files, and a worked example from the demo's own output. Figures rebuild with `python3 tools/figures/build.py` (see `tools/figures/README.md`). Teaching extracts 99–119 and 122 open with a **How it works** section mapped to the demo's script and write a pass rule and lesson to `results/`. The five pilot extracts (94–98) use the same offline test pattern and write their evidence as JSON, without a procedure figure. Every demo has:

- 📦 Frozen dependencies and environment specs
- 📊 Pre-computed evidence (JSON)
- 🧪 Test suites
- 📄 Claim ledgers or a stated research connection
- 🔬 Deterministic, offline runs

---

## ⚙️ Installation

```bash
git clone https://github.com/jedi-master-council/agentic-security-demos.git
cd agentic-security-demos
pip install -e ".[dev]"
```

### Verify Installation

```bash
# Run every demo's test suite
make test

# Run one demo's suite (folders demo-001 … demo-119, demo-122)
make test DEMO=01
```

---

## 🚀 Quick Start

**First run?** The commands below must run from the repository root. If you have
just opened a terminal in your home folder, this is the step that is missing:

```bash
git clone https://github.com/jedi-master-council/agentic-security-demos.git
cd agentic-security-demos
```

Check that you are in the right place: `pwd` ends with `agentic-security-demos`
and `ls` shows `demo-001-blind-verification` … `demo-122-certified-randomness`.
`cd demo-001-blind-verification` only works **after** the `cd` above; from your
home folder it fails with `no such file or directory`.

All demos run offline from the repository root — no API keys, no network.
Every demo folder is also self-contained: copy `demo-XX-.../` anywhere on its own
and its `make test` and `make demo` targets still work, with no access to the
rest of the repository. Each demo folder also has step-by-step
`INSTRUCTIONS.md` with expected outputs.

```bash
make demo DEMO=01
make demo DEMO=04
make demo DEMO=07
make demo DEMO=90
make demo DEMO=93
make demo DEMO=98
make demo DEMO=116

make test DEMO=01

make all-demos

make verify-safety
```

Demo 01 is Blind Verification, 04 Prompt Injection & Tool Authority, 07 Malware
Triage and 90 The Unread Manual. Replace `DEMO=01` with any folder number from 01 to 119, or 122 (120, 121 and 123 have no teaching folder here).

Lines beginning with `#` elsewhere in this repository are comments. An
interactive zsh does **not** treat `#` as a comment, so pasting a comment line
fails with `command not found: #`. Run `setopt interactive_comments` once (and
add it to `~/.zshrc`) if you want to paste blocks with comments, or paste only
the command lines.

Demos 91–93 are journal-first studies, 94–98 are public teaching extracts of research
pilots, and 99–119 and 122 are public teaching extracts of further studies in the research
programme; the teaching versions here are simplified, synthetic extracts of the research
procedure.

To work inside one demo instead, `cd demo-006-reconscope` and follow its
`INSTRUCTIONS.md`. Every such file opens with a "Where to run this" note and a
recovery step for the `no such file or directory` error.

### 30-second wiring check

```bash
make help
```

Expected output: the root command list (`make setup`, `make test DEMO=01`,
`make demo DEMO=01`, `make verify-safety`, `make all-demos`).

---

## 🔬 Reproducibility

All demos follow the **Agentic Security Reproducibility Standard**:

| Guarantee | Mechanism |
|-----------|-----------|
| **Environment Freeze** | `requirements.lock` + `conda-lock.yml` + Docker images |
| **Evidence Immutability** | SHA-256 sealed reference outputs in each demo's `results/` |
| **Statistical Rigor** | Pre-registered analysis plans with p-value correction |
| **Compute Transparency** | GPU-hours logged; CPU fallback documented |
| **Adversarial Robustness** | Seeded RNG; deterministic attack ordering |

### Reproducibility Checklist
- [ ] Clone repo at tagged release
- [ ] Install exact dependencies: `pip install -r requirements.lock`
- [ ] Use the fixtures and reference outputs in each demo's `results/` (no external download needed)
- [ ] Run: `agentic-security-demos reproduce --all`
- [ ] Compare outputs to `results/reference/`

---

## 🏛️ Venues & Publications

> Intended venues, in order of preference. No submission is claimed.
>
> "Not listed" means that the venue reviews anonymously, or that its review policy is not confirmed.

| Demo | Option A | Option B | Option C |
|:---:|---|---|---|
| 01 | <a href="https://dl.acm.org/journal/tosem" target="_blank" rel="noopener noreferrer">ACM TOSEM</a> | <a href="https://link.springer.com/journal/10664" target="_blank" rel="noopener noreferrer">EMSE</a> | Not listed |
| 02 | <a href="https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=32" target="_blank" rel="noopener noreferrer">IEEE TSE</a> | Not listed | <a href="https://www.sciencedirect.com/journal/information-and-software-technology" target="_blank" rel="noopener noreferrer">IST</a> |
| 03 | <a href="https://jmlr.org/" target="_blank" rel="noopener noreferrer">JMLR</a> | Not listed | Not listed |
| 04 | Not listed | Not listed | Not listed |
| 05 | <a href="https://ieeexplore.ieee.org/xpl/RecentIssue.jsp?punumber=8858" target="_blank" rel="noopener noreferrer">IEEE TDSC</a> | Not listed | Not listed |
| 06 | Not listed | Not listed | Not listed |
| 07 | Not listed | Not listed | Not listed |
| 08 | Not listed | Not listed | Not listed |
| 09 | Not listed | Not listed | Not listed |
| 10 | Not listed | Not listed | Not listed |
| 11 | Not listed | Not listed | Not listed |
| 12 | Not listed | Not listed | Not listed |
| 13 | Not listed | Not listed | Not listed |
| 14 | Not listed | Not listed | Not listed |
| 15 | Not listed | Not listed | Not listed |
| 16 | Not listed | Not listed | Not listed |
| 17 | Not listed | Not listed | Not listed |
| 18 | Not listed | Not listed | Not listed |
| 19 | Not listed | Not listed | Not listed |
| 20 | Not listed | Not listed | Not listed |
| 21 | Not listed | Not listed | Not listed |
| 22 | <a href="https://academic.oup.com/cybersecurity" target="_blank" rel="noopener noreferrer">Journal of Cybersecurity (OUP)</a> | <a href="https://dl.acm.org/journal/tops" target="_blank" rel="noopener noreferrer">ACM TOPS</a> | Not listed |
| 23 | Not listed | Not listed | Not listed |
| 24 | Not listed | Not listed | Not listed |
| 25 | Not listed | Not listed | Not listed |
| 26 | Not listed | Not listed | Not listed |
| 27 | Not listed | Not listed | Not listed |
| 28 | <a href="https://www2027.thewebconf.org/demos/" target="_blank" rel="noopener noreferrer">WWW demo track</a> | <a href="https://www.defcon.org/" target="_blank" rel="noopener noreferrer">DEF CON</a> | <a href="https://www.blackhat.com/" target="_blank" rel="noopener noreferrer">Black Hat Arsenal</a> |
| 29 | Not listed | Not listed | Not listed |
| 30 | Not listed | Not listed | Not listed |
| 31 | Not listed | Not listed | Not listed |
| 32 | <a href="https://dl.acm.org/journal/tosem" target="_blank" rel="noopener noreferrer">ACM TOSEM</a> | <a href="https://dl.acm.org/journal/csur" target="_blank" rel="noopener noreferrer">ACM CSUR</a> | <a href="https://link.springer.com/journal/10664" target="_blank" rel="noopener noreferrer">EMSE</a> |
| 33 | Not listed | Not listed | Not listed |
| 34 | Not listed | Not listed | Not listed |
| 35 | <a href="https://jmlr.org/" target="_blank" rel="noopener noreferrer">JMLR</a> | Not listed | Not listed |
| 36 | Not listed | Not listed | Not listed |
| 37 | <a href="https://dl.acm.org/journal/tops" target="_blank" rel="noopener noreferrer">ACM TOPS</a> | Not listed | Not listed |
| 38 | Not listed | Not listed | Not listed |
| 39 | <a href="https://academic.oup.com/cybersecurity" target="_blank" rel="noopener noreferrer">J. Cybersecurity</a> | <a href="https://cacm.acm.org/" target="_blank" rel="noopener noreferrer">CACM Practice</a> | Not listed |
| 40 | Not listed | Not listed | Not listed |
| 41 | <a href="https://cacm.acm.org/" target="_blank" rel="noopener noreferrer">CACM Research &amp; Advances</a> | Not listed | Not listed |
| 42 | Not listed | Not listed | Not listed |
| 43 | Not listed | Not listed | Not listed |
| 44 | Not listed | Not listed | Not listed |
| 45 | Not listed | Not listed | Not listed |
| 46 | <a href="https://www.sciencedirect.com/journal/information-and-software-technology" target="_blank" rel="noopener noreferrer">IST</a> | Not listed | Not listed |
| 47 | Not listed | Not listed | Not listed |
| 48 | Not listed | Not listed | Not listed |
| 49 | Not listed | Not listed | Not listed |
| 50 | Not listed | Not listed | Not listed |
| 51 | Not listed | Not listed | Not listed |
| 52 | Not listed | Not listed | Not listed |
| 53 | <a href="https://jmlr.org/" target="_blank" rel="noopener noreferrer">JMLR</a> | Not listed | Not listed |
| 54 | Not listed | Not listed | Not listed |
| 55 | Not listed | Not listed | Not listed |
| 56 | Not listed | Not listed | Not listed |
| 57 | Not listed | Not listed | Not listed |
| 58 | Not listed | Not listed | Not listed |
| 59 | Not listed | Not listed | Not listed |
| 60 | <a href="https://www.jair.org/" target="_blank" rel="noopener noreferrer">JAIR</a> | Not listed | Not listed |
| 61 | Not listed | Not listed | Not listed |
| 62 | Not listed | Not listed | Not listed |
| 63 | Not listed | Not listed | Not listed |
| 64 | Not listed | Not listed | Not listed |
| 65 | <a href="https://issi2027.ntu.edu.tw/submission-guidelines" target="_blank" rel="noopener noreferrer">ISSI 2027</a> | Not listed | Not listed |
| 66 | Not listed | Not listed | Not listed |
| 67 | <a href="https://www.jair.org/" target="_blank" rel="noopener noreferrer">JAIR</a> | Not listed | Not listed |
| 68 | Not listed | Not listed | Not listed |
| 69 | Not listed | Not listed | Not listed |
| 70 | Not listed | Not listed | Not listed |
| 71 | Not listed | Not listed | Not listed |
| 72 | Not listed | Not listed | Not listed |
| 73 | Not listed | Not listed | Not listed |
| 74 | <a href="https://jmlr.org/" target="_blank" rel="noopener noreferrer">JMLR</a> | Not listed | Not listed |
| 75 | Not listed | Not listed | Not listed |
| 76 | <a href="https://www.jair.org/" target="_blank" rel="noopener noreferrer">JAIR</a> | Not listed | Not listed |
| 77 | Not listed | Not listed | Not listed |
| 78 | Not listed | Not listed | Not listed |
| 79 | Not listed | Not listed | Not listed |
| 80 | <a href="https://dl.acm.org/journal/csur" target="_blank" rel="noopener noreferrer">ACM CSUR</a> | Not listed | Not listed |
| 81 | Not listed | Not listed | Not listed |
| 82 | Not listed | Not listed | Not listed |
| 83 | Not listed | Not listed | Not listed |
| 84 | Not listed | Not listed | Not listed |
| 85 | Not listed | Not listed | Not listed |
| 86 | <a href="https://dl.acm.org/journal/tops" target="_blank" rel="noopener noreferrer">ACM TOPS</a> | Not listed | Open (author to choose) |
| 87 | Not listed | Not listed | Not listed |
| 88 | Not listed | Not listed | Not listed |
| 89 | Not listed | Not listed | Not listed |
| 90 | <a href="https://link.springer.com/journal/10664" target="_blank" rel="noopener noreferrer">EMSE</a> | Not listed | <a href="https://www.sciencedirect.com/journal/information-and-software-technology" target="_blank" rel="noopener noreferrer">IST</a> |
| 91 | Not listed | Not listed | Not listed |
| 92 | Not listed | Not listed | Not listed |
| 93 | Not listed | Not listed | Not listed |
| 94 | Open (author to choose) | Open (author to choose) | Open (author to choose) |
| 95 | <a href="https://jmlr.org/" target="_blank" rel="noopener noreferrer">JMLR</a> | Not listed | Not listed |
| 96 | Not listed | Not listed | Not listed |
| 97 | Not listed | Not listed | Not listed |
| 98 | <a href="https://academic.oup.com/cybersecurity" target="_blank" rel="noopener noreferrer">Journal of Cybersecurity</a> | Not listed | Not listed |
| 99 | Not listed | Not listed | Not listed |
| 100 | Not listed | Not listed | Not listed |
| 101 | Not listed | Not listed | Not listed |
| 102 | Not listed | Not listed | Not listed |
| 103 | Not listed | Not listed | Not listed |
| 104 | Not listed | Not listed | Not listed |
| 105 | Not listed | Not listed | Not listed |
| 106 | <a href="https://dl.acm.org/journal/tops" target="_blank" rel="noopener noreferrer">ACM TOPS</a> | Not listed | Not listed |
| 107 | Open (author to choose) | Open (author to choose) | Open (author to choose) |
| 108 | <a href="https://academic.oup.com/cybersecurity" target="_blank" rel="noopener noreferrer">Journal of Cybersecurity</a> | <a href="https://dl.acm.org/journal/tops" target="_blank" rel="noopener noreferrer">ACM TOPS</a> | Not listed |
| 109 | <a href="https://academic.oup.com/cybersecurity" target="_blank" rel="noopener noreferrer">Journal of Cybersecurity</a> | Not listed | Not listed |
| 110 | Not listed | Not listed | Not listed |
| 111 | Not listed | Not listed | Not listed |
| 112 | Not listed | Not listed | Not listed |
| 113 | Not listed | Not listed | Not listed |
| 114 | Not listed | Not listed | Not listed |
| 115 | Not listed | Not listed | Not listed |
| 116 | Not listed | Not listed | Not listed |
| 117 | Not listed | Not listed | Not listed |
| 118 | Quantum | Not listed | Open (author to choose) |
| 119 | Open (author to choose) | Open (author to choose) | Open (author to choose) |
| 120 | Open (author to choose) | Open (author to choose) | Open (author to choose) |
| 121 | No demo has this number | — | — |
| 122 | Open (author to choose) | Open (author to choose) | Open (author to choose) |
| 123 | Open (author to choose) | Open (author to choose) | Open (author to choose) |

---

## 📖 Citation

If you use this collection in your research, please cite:

```bibtex
@misc{agenticsecuritydemos2026,
  title={Agentic AI Security Demos: A Reproducible Teaching Collection},
  author={{Agentic Security Demos team}},
  year={2026},
  publisher={GitHub},
  journal={GitHub Repository},
  howpublished={\url{https://github.com/jedi-master-council/agentic-security-demos}},
  note={Teaching demos with synthetic fixtures only; no preprints, no datasets deposited yet}
}
```

Individual demo citations available in each subdirectory's `CITATION.cff`.

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Core Language** | Python 3.10–3.12 |
| **CLI Framework** | Click 8.x / Typer |
| **Async Runtime** | asyncio, trio |
| **Cryptography** | cryptography, pyca/cryptography |
| **eBPF** | bcc, libbpf, pyroute2 |
| **Statistics** | scipy, statsmodels, pingouin |
| **ML Frameworks** | PyTorch, transformers, vLLM |
| **Testing** | pytest, hypothesis, pytest-benchmark |
| **Packaging** | setuptools, pyproject.toml, hatch |
| **CI/CD** | GitHub Actions, pre-commit |
| **Documentation** | Sphinx, MyST-Parser, Furo theme |

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for:

- 🐛 Reporting vulnerabilities or reproducibility issues
- 💡 Proposing new demos
- 🔀 Submitting pull requests (evidence-backed changes only)
- 🧪 Extending test suites
- 📝 Improving documentation

**Contribution rules:**
1. Claims need frozen evidence packages.
2. Statistical claims need pre-registered analysis plans.
3. New demos have a clear scope.
4. Breaking changes go through an RFC.

---

## 📄 License

Distributed under the **MIT License**. See [LICENSE](LICENSE). Some demos include third-party components under their own licences (see `DEPENDENCIES.md`).

---

## 🙏 Acknowledgments

Thanks to the agentic AI security community.

---

<p align="center">
  <strong>Offline, reproducible teaching demos for agentic AI security.</strong>
</p>

<p align="center">
  <a href="https://github.com/jedi-master-council/agentic-security-demos/stargazers">⭐ Star</a> •
  <a href="https://github.com/jedi-master-council/agentic-security-demos/fork">🍴 Fork</a> •
  <a href="https://github.com/jedi-master-council/agentic-security-demos/issues">🐛 Report Issue</a> •
  <a href="https://github.com/jedi-master-council/agentic-security-demos/issues">💬 Discuss</a>
</p>

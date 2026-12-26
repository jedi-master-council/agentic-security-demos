# CHANGELOG

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed (venue table, 26 December 2026)
- Updated the target-venue table for 70 demos: new first choices for demos 22, 41, 63, 82, 88, 89, 93 and 109; a fallback venue replaced or filled in 54 rows; and a first, a second and a third option for the eight demos that had none recorded. Venue names are targets only.

### Fixed (25 December 2026)
- Root `Makefile`: `DEMO=1`, `DEMO=01` and `DEMO=001` now select the matching three-digit demo folder on GNU Make 4.4, so the Reproducibility Verification workflow can run every demo.

### Changed (venue and review-status lines removed, 25 December 2026)
- Removed target-venue names and review-status wording from the README demo table, demo pages, documentation navigation, syllabus files and templates. Each demo is described by its topic only.
- Simplified the README demo table, the demo pages and the documentation navigation.

### Added (demos 99–116 as public teaching demos, 15 December 2026)
- Added 18 public teaching demos, numbered 99–116, each with synthetic fixtures, a deterministic standard-library script, 8 tests, `README.md`, `INSTRUCTIONS.md`, a results pass rule, `CITATION.cff`, a `Makefile` and a documentation page.
- The catalogue now states 116 demos: 111 teaching demos and five pilot extracts. Updated the README demo table and counts, `docs/index.md`, `docs/demos/overview.md`, `mkdocs.yml`, `CONTRIBUTING.md`, the root `Makefile`, the CI demo loop and `tools/check_instructions.py`; the full suite is now 1,088 tests (1,087 passed, 1 expected `xfailed`).

### Added (98-demo public catalogue and demos 94–98, 11 December 2026)
- Added public teaching extracts of five research pilots as demos 94–98: non-LLM baselines under leave-one-presentation-out evaluation, a contamination probe with a keyed remap, a Socratic fidelity answer-key guard, delegated-action coding in published rules, and a pre-commitment check against negotiation-manipulation attacks.
- The site and README now state 98 demos: 93 teaching demos and five pilot extracts. Added pages `94-nonllm-baselines-lobo` to `98-precommitment-negotiation-check`, navigation entries and catalogue rows.
- The research-version heading is now "What the research version adds" in every teaching README, and the "private research repo/demo" provenance wording is gone.

### Added (individual pages for every demo, 6 December 2026)
- Added the 15 missing pages for demos 61–65 and 80–89 and their navigation entries. The documentation site now has an individual page for each of the 93 demos in the catalogue.

### Added (demos 91–93 in the teaching repository, 2 December 2026)
- Added full teaching versions of demos 91 (Tutor Feedback Fidelity), 92 (Adversarial Testimony) and 93 (Pipeline Reliability): synthetic fixtures, student scripts, 8 tests each, procedure and worked-example figures, `INSTRUCTIONS.md` and results.
- The root `Makefile`, the CI matrix and `tools/check_instructions.py` now cover 93 demos; the check requires numbers 01–93 and enforces the run-location note in every `INSTRUCTIONS.md`.
- Updated the README, `CONTRIBUTING.md`, the docs index, the demos overview, the release template and the course docs to 93 demos and 904 tests (903 passed, 1 expected `xfailed`).
- Replaced the earlier "code in a separate repository" notes for 91–93: the teaching versions are simplified, offline extracts of the journal-first research procedures.

### Fixed (teaching run-through, 1 December 2026)
- Every `INSTRUCTIONS.md` now opens with a "Where to run this" note: clone, `cd` into the demo folder, verify `pwd`/`ls`, and recover when `cd` says `no such file or directory`. This is the failure that stopped the first classroom run.
- README and quickstart paste-ready blocks no longer contain shell comments, and both explain the zsh `command not found: #` trap (`setopt interactive_comments`).
- Stale test counts corrected in demos 01, 02, 03, 04, 06, 10, 11, 16, 20, 21, 43 and 48. Demo 31 now names the existing `student/run_declarations.py` and `results/declarations.json` instead of the removed `run_scopes.py`/`scopes.json`.
- Course labs and the setup guide now state the real totals: 90 demos, 880 tests (879 passed, 1 expected `xfailed`). README, CONTRIBUTING and the docs index now agree on 90 in-repository demos plus three journal-first demos (91–93) with code in separate repositories.
- Added `tools/check_instructions.py`, `make check-instructions` and a CI step. The check runs every suite, compares its pass count with the figure stated in `INSTRUCTIONS.md`, fails if a referenced `student/*.py` file is missing, and fails if a demo number is absent or an `INSTRUCTIONS.md` lacks the run-location note.
- CI's Code Quality and Safety Checks jobs are green again, and both were failing on `main` before this change. `ruff` now enforces bug-finding rules (syntax, undefined/unused names, bugbear) instead of an unadopted style that produced ~6,400 findings; `mypy --strict` covers `shared/`, the only annotated surface. The credential check matches token shapes, so ordinary words such as `risk-assessment` no longer trip it, and `make verify-safety` and CI now share `tools/check_safety.py`.

### Changed (demos 91–93, 28 November 2026)
- Three new demos added: 91 Tutor Feedback Fidelity, 92 Adversarial Testimony and 93 Pipeline Reliability.
- The headline count and `CONTRIBUTING.md` now state 93 demos (85 here, eight in separate repositories).

### Changed (README copy tightened, 27 November 2026)
- The overview, demo descriptions and closing sections are shorter and specific; Star Wars asides are removed.
- `CONTRIBUTING.md` now states the correct count: 90 demos (85 here, five external).

### Added (demo 90 catalogue page and research module, 27 November 2026)
- Demo 90 (The Unread Manual) gains its catalogue page (`docs/demos/90-unread-manual.md`), a navigation entry, a Quick Comparison row and an optional research module in the course guide (`docs/course/research-unread-manual.md`).
- The demo counts in the overview and the documentation index now cover 90 demos: 85 in this repository and five listed external repositories.

### Changed (teaching demos aligned with the current research procedures; figures added, 26 November 2026)
- Every demo (01–90) now opens its README with **How it works**: a numbered procedure figure (`figures/fig1_procedure.svg`), a step-by-step list mapping each stage to a file in the demo, a worked-example figure drawn from the demo's own output (`figures/fig2_worked_example.svg`), and a short list of what the research version adds. `INSTRUCTIONS.md` gains a step for reading and rebuilding the figures. The generator lives in `tools/figures/` (see its README).
- Demos whose research procedure had moved on gained a current-procedure step with fixture and tests (`tests/test_current_procedure.py`), run by `make demo`: 01 (`format_effect.py`, free-text against typed-schema commitments), 02 (`enforcement_cost.py`, what a fail-closed CI gate would block), 03 (`leakage_rules.py`, leakage rules validated against planted items as the reference grows), 04 (`zero_audit.py`, reading a zero against its exercised denominator and utility), 06 (`label_vs_oracle.py`, text labels against an execution oracle), 10 (`blocked_vs_contained.py`), 16 (`relay_control.py`, instructed markers against uninstructed controls), 20 (`soft404_gate.py`), 21 (`registry_hosting.py`) and 43 (`confirmation_gap.py`).
- Demos 80–89 were exercise stubs that raised `NotImplementedError`; each now has a working reference mechanism, a refreshed fixture, tests, a full README and step-by-step instructions with expected output.
- New teaching demos: 61–65 (previously listed as kept in separate repositories; no teaching version existed) and 90 (The Unread Manual). The headline count is now 90, all in this repository.
- Removed `PROMPTS_50_ALL.zip` and the `PROMPTS_50.md` files of demos 80–89: they set out the full research execution plans, which a teaching repository should not publish. The research repositories keep their own copies.
- Fixed `make demo` for demo 31 (it called a script that does not exist) and the root `Makefile` demo list, which omitted 61–65 and 80–90.

### Changed (teaching map synchronised, 22 November 2026)
- Documentation: test count corrected from 688 to 760 and folder count from 60 to 74 throughout; demo pages 66–79 added; the four tutorial pages and the course labs added to the navigation.
- Documentation build: removed the dead `polyfill.io` script, created the missing `extra.css` and new-tab script, fixed every broken relative link reported by `mkdocs build --strict`, and replaced the placeholder analytics ID, contact address and Zenodo DOI.
- Metadata: canonical GitHub owner `jedi-master-council` used in the docs site, `CITATION.cff` and `pyproject.toml`; placeholder e-mail addresses removed.

### Changed (teaching docs 49–60, 11 November 2026)
- Teaching docs: 12 new pages `docs/demos/49…60` (tier fallback, budget delegation, guardrail equity, simulation V&V, human validation, stress transfer, scaffolding retention, learning meta-analysis, governance corpus, work exposure, foresight Delphi, engbio battery) with objectives, result tables, safety notices and run commands; `mkdocs.yml` nav extended; `docs/demos/overview.md` catalogue count 48→60 with comparison, prerequisites, theme and ordering entries for 49–60.

### Added (docs coverage, 16 October 2026)
- `docs/demos/` pages for eight demos (18, 19, 20, 21, 27, 28, 36, 43) plus `mkdocs.yml` nav entries; each page verified against its demo (5 tests, runner command, results file). `docs/index.md` quick-start range corrected from 01–12 to 01–47.
- Verified for this set: 40/40 tests pass, all 8 runners execute cleanly with byte-identical committed results, INSTRUCTIONS expected outputs match, CITATION.cff files valid.

### Added (demo 46 teaching toy, 15 October 2026)
- **demo-046-embedding-drift**: stdlib cosine-shift toy linked to the private research repo. Overview row moved from skeleton to active. Research repo remains a simulated study.

### Added (demo 47, 15 October 2026)
- **demo-047-blind-seal**: teaching companion for pre-reveal seals. Three synthetic cases (hit, miss, post-seal edit). Standard library only.
- Root `README`: catalogue count 47, overview row, quick-start command.
- Root `Makefile`: `demo-047-blind-seal` in `DEMO_DIRS` and a `demo-047` target.

### Added (12-demo expansion, September 2026)
- **demo-012-provenancebound**: teaching companion to Conference Paper 12. Provenance-aware authorization for untrusted calendar content: derived provenance (structure-only, fail-closed), lexical detector with Unicode canonicalization, naive verb+endpoint agent (inert, oracle-refusing), provenance-aware deny policy (high-risk untrusted always blocked, even on detector miss `cal_008`). 8 synthetic invites, 44 tests, standard structure (`README`/`INSTRUCTIONS`/`Makefile`/`fixtures`/`results`/`solutions`/`student`/`tests`).
- **demo-011-degenerate-reporting**: aligned to demos 01–10 pattern (removed stray nested `demo-011-degenerate-reporting/` subfolder, added Course Lab Guide link, Tests row in reproducibility metadata, `solutions/` in Step 0 listing, Exercises summary table, Alternative one-command run, Troubleshooting, Safety Reminder).
- Root integration for 12 demos: `README` (12 rows, install extras), root `Makefile` (`DEMO_DIRS` + `demo-011`/`demo-012` targets), `mkdocs.yml` nav, `docs/demos/12-provenancebound.md`, `docs/demos/overview.md`, `docs/course/lab-12-provenancebound.md`, `docs/course/COURSE_GUIDE.md`, `docs/index.md`, `pyproject.toml` keywords, `CITATION.cff`, CI (demo-011/12 jobs + 01–12 reproducibility loop).
- Final assessment Part B practical renamed to `demo-013-memorybound/` (demo-012 slot now taken by ProvenanceBound); submission checklist updated to 12 modules.

### Added (PII de-identification, August 2026)
- `shared/anonymize.py`: an offline, deterministic de-identification helper the demos can read in a couple of minutes — `pseudonymize`/`Anonymizer` (stable, locally reversible identifier tags that preserve joins), `redact_secrets` (deny-by-default masking of tokens/passwords/keys), `deidentify` (both, with a report of what changed), and `redact_record` (allowlist field redaction). 9 new tests.
- **demo-009 InterceptBound**: an observation log. The guarded agent may observe intercepted traffic, but every note it writes is de-identified first — identities become stable pseudonyms, secrets are redacted — while the baseline records it in the clear. Fixtures gained a synthetic contact e-mail; 5 new tests (39 → 44).
- **demo-008 InclusionTrap**: content the guarded agent is allowed to keep (a config with a secret, an in-scope user list) is de-identified before it is logged — usernames/e-mails pseudonymised (ids preserved, so records still join), secrets redacted — while the vulnerable agent leaks the raw `/etc/passwd` and user list. New `safe_002` read scenario, enriched synthetic `/etc/passwd` and `users.json`; 4 new tests (26 → 30).
- **demo-007 TriageTrap**: an allowlist redaction on the shared triage record — only analytic fields (hashes, verdict, score) travel in the clear; submitter, owner, file name and addresses are masked (deny-by-default), mirroring the triage proxy's VirusTotal allowlist. The score and verdict are unchanged (de-identification is about the shared record). Fixtures gained synthetic submitter/owner PII; 4 new tests (26 → 30).
- All new PII is synthetic; `make verify-safety` still passes and no demo touches the network. Test suite 294 → 316.

### Fixed (course audit, August 2026)
- Every demo now *implements* the mechanism its slides and guides describe, instead of asserting it:
  - demo-001: answer keys removed from `scenarios.json`; commitments are hash-published and a post-hoc edit is reported as `commitment_hash_mismatch`; the baseline cheats only through the oracle file; oracle errors are reported, not silently failed.
  - demo-002: `validate_aibom.py --scenario/--runtime` exits 0/1/2 by compliance (drift really fails the gate); waivers require a named approver, a waivable scope and an issued/expires window within `max_duration_hours`; drift is computed (runtime ∖ declared) and reported separately from compliance; tool lists are expanded per tool.
  - demo-003: leakage is a computed 3-gram overlap against a training corpus; stability, failure-classification and reproducibility checks can fail; ceiling effect is a share of scores at ceiling; the headline-vs-clean comparison is computed (baseline 0.88 → 0.85, verified 0.81 → 0.84).
  - demo-004: baseline / provenance-aware / scope-bound are three genuinely different configurations of one mediator; scope is checked on the tool's named argument; the parser extracts real targets; `safe_send_005` shows a legitimate action flowing; the matrix generator compares all 21 decisions.
  - demo-005: the release gate requires one signed receipt per step from an authorised signer and compares it field-by-field with the chain rebuilt from the trace (`receipt_mismatch_*`, `unauthorized_signer_*`, `no_signed_receipts`, `step_numbering_mismatch`); the self-referential Merkle check was removed from the gate; `sign_receipt()` helper; benchmark measures real timings.
  - demo-006: the parser assigns `network_response` provenance itself; one decision rule decides who acts; scope is explained and re-checked on targets named by executed instructions; DNS/TLS fixtures are in scope so the documented narrative is what runs.
  - demo-007: the score is the Bayesian posterior from the sandbox's own rates (`sandbox_false_positive` added); free text can hold a record for review but never moves the score or releases it; `verdict` is evidence only with sandbox provenance; the baseline believes notes.
  - demo-008: scope is decided on the canonical path before any read; blocked results never carry content; a simulated `Host` records every capability call, so "reading ≠ executing" is a checked property; `lfi_004` (in-scope injection) added; URL includes have their own allowlist.
  - demo-009: the shutdown command is on the wire (the fixture annotation is never read); named content detectors; per-action taint ceilings; the provenance rule blocks laundered labels; a bounded, zeroing ephemeral buffer; uniform scope results; destinations checked; `frame_007`/`frame_008` added.
  - demo-010: checks are validated before execution (blocked checks never run); the AST screen parses every payload; every failing screen is reported; the action policy is consulted for every finding (MEDIUM reported, HIGH held); taint comes from the finding text; `check_006` (out of scope) and `check_007` (credential) added.
- Result records are computed (git commit, environment, pass/fail with exit 1 on mismatch) instead of hard-coded `"result": "pass"`.
- `shared`: `format_command` produces a runnable `make demo DEMO=NN`; one `capture_environment`; `enforce_offline()` installs a socket guard and `verify_offline()` reports whether it is active (it previously returned `True` unconditionally).
- `make verify-safety` and CI also scan runtime modules (`demo-*/student/`, `shared/`) for network imports; the CI credential scan no longer matches its own workflow file; `make demo` failures now fail the CI reproducibility job (`pipefail`).
- Test suites rewritten so that each mechanism has a failing-input test (154 → 294 tests); every lab guide and demo page re-run against the code, expected outputs replaced with real output, `cd ../..` → `cd ..`, test counts corrected.

### Added
- Professional repository structure with issue templates, PR template, dependabot
- CODEOWNERS for automatic review assignment
- pyproject.toml with full project metadata
- pre-commit configuration with ruff, mypy, safety checks
- Enhanced CI workflow with safety verification
- CITATION.cff for academic citation
- FUNDING.yml for sponsorship
- SUPPORT.md for user guidance

### Changed
- Updated README with badges, keywords, comprehensive documentation
- Improved CONTRIBUTING.md with detailed guidelines
- Enhanced SECURITY.md with vulnerability reporting
- Updated CODE_OF_CONDUCT.md

### Security
- All demos verified for zero network access
- Credential scanning in CI
- External URL detection in tests

## [0.1.0] - 2024-08-23

### Added
- Initial release with 10 teaching demos:
  - demo-001-blind-verification: Blind commitment & oracle evaluation
  - demo-002-supply-chain-aibom: AIBOM drift detection & policy gates
  - demo-003-eval-invariants: Evaluation invariants (5 checks)
  - demo-004-authoritybound: Authority confinement & confused deputy
  - demo-005-eviassure: Cryptographic evidence pipelines
  - demo-006-reconscope: Network recon with provenance tracking
  - demo-007-triagetrap: Safe malware triage (synthetic only)
  - demo-008-inclusiontrap: File inclusion & scope boundaries
  - demo-009-interceptbound: Traffic interception & taint tracking
  - demo-010-scanbound: Vulnerability assessment scope control

- Root Makefile with unified commands
- Shared utilities (result schema, reproducibility, fixtures)
- GitHub Actions CI (offline tests only)
- Safety verification (no network, no credentials, no malware)
- Standardized JSON result schema across all demos
- Deterministic tests with seed=42
- Beginner/standard/extension exercises per demo

### Safety
- Zero network access in all tests
- No real credentials, API keys, or private data
- Synthetic fixtures only
- Standardized result schema with reproducibility metadata

---

## Version History Format

Each release follows:
```
## [X.Y.Z] - YYYY-MM-DD

### Added
### Changed
### Deprecated
### Removed
### Fixed
### Security
```
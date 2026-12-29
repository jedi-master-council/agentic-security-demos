# CHANGELOG

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed (portfolio sync, 27 December 2026)
- Re-checked all 122 demo repositories against GitHub and GitLab in a session opened on 27 December and completed on 29 December 2026 UTC after server interruptions. The final sequential fetch (17:01:26–17:07:04 UTC on 29 December) refreshed all 154 local git repositories with no failures; an earlier parallel fetch on 27 December had hit GitLab HTTP 429 rate limits on 27 repositories and was retried.
- Fast-forward pushes were made by `push-all.sh`: an early pass on 26 December at 23:08–23:11 UTC (00:08–00:11 CET on 27 December) sent one commit each to both hosts for demo-30 (`sp27/closeout-20261029`, `5056136..0a11f00`), demo-36 (`submit/www27-36-20261021`, `5c790ab..eeda1f2`) and demo-44 (`master`, `2eed125..8879fc3`). The final pass on 29 December at 17:08–17:12 UTC sent four commits to GitLab for demo-69 (`master`, `02d294f..02900ff`); GitHub was already level there. No force-push, history rewrite or branch deletion was used.
- At the final audit at 2026-12-29 17:12:39 UTC no demo repository was active within the previous 60 minutes, so no active demo was skipped in the final pass. Of 872 local-branch comparisons, 848 were level, 11 ahead, 1 behind, 0 diverged and 12 missing (local-only branches in demos 18, 19, 20, 21 and 37). Demo-58's `main` is 2 commits behind GitHub and 3 ahead of GitLab and was skipped for the author; five non-current local branches remain ahead on both hosts (demos 9, 12, 30, 43 and 48), which `push-all.sh` does not push because they are neither current nor the default branch. Demo 8 is now level on both hosts; its GitHub-only `drafts/arc-e1-2026-12-03` branch was left untouched.
- Both hosts carry different branch sets on seven demo repositories: GitHub-only `git-clone/*` branches on demos 42, 46, 47 and 56 plus demo 8's `drafts/arc-e1-2026-12-03`; GitLab-only branches on demos 1 and 60 (`paperloop/autofix` and related). All were left untouched. The snapshot at 17:12:39 UTC has 1,717 uncommitted entries across all 122 repositories (none clean), left untouched.
- Nested local repositories: `grant-proposals` remains diverged (1 ahead, 15 behind GitHub; no GitLab remote); `cv-builder` is 1 behind GitHub; `shared`, `paperloop-plugin` and `agentic-security-demos` were level. `oreilly-agentic-ai-bootcamp` is archived read-only on GitHub, level, and was skipped in the root push. The public catalogue still has 120 demo folders; only `CHANGELOG.md` changed in this sync.

### Changed (portfolio sync, 26 December 2026)
- Re-checked all 122 demo repositories against GitHub and GitLab; all 154 local git repositories fetched with no failures. Both hosts carry the same branch names for every demo repository except 12 GitHub-only `git-clone/*` branches, which were left untouched; demo 37's known stray `core.fsmonitor=false` branch remains on neither host.
- Fast-forward pushes sent two commits across two inactive demo repositories to both hosts: demo-1 (`main`, `88c4f3f..4f7554b`) and demo-2 (`main`, `04aca61..70cc252`). Demo-2 left the 60-minute window at 22:12 UTC and was pushed after re-check. No force-push, history rewrite or branch deletion was used.
- At the 22:12 UTC audit 98 demo repositories were level on both hosts and 24 were non-level: inactive demo-1 (pushed next) and 23 active repositories. At the 22:15 UTC snapshot 49 demo repositories were active within the previous 60 minutes and were skipped; 22 active repositories remained ahead on both hosts by 1–3 commits each. The snapshot has 1,545 uncommitted entries across all 122 repositories, left untouched; no repository was clean.
- During the sync, as active demos left the 60-minute window, later push passes fast-forwarded commits to both hosts for 16 more inactive repositories: demo-3 (`main`, 1), demo-5 (`main`, 2), demo-6 (`main`, 1), demo-7 (`main`, 2), demo-10 (`main`, 1), demo-12 (`paperloop/external-validity`, 2), demo-15 (`main`, 1), demo-17 (`main`, 1), demo-18 (`submit/www27-18-20261021`, 2), demo-19 (`submit/www27-19-20261021`, 2), demo-20 (`rebuttal/q7-grounded-arm-20261206`, 2), demo-21 (`submit/www27-21-20261021`, 2), demo-29 (`sp27/closeout-20261029`, 1), demo-35 (`main`, 3), demo-60 (`paperloop/autofix`, 1), demo-82 (`master`, 1). The sync total is 27 commits across 18 repositories.
- At the final audit at 22:40 UTC, 1,014 local-branch comparisons were 1,000 level, 11 ahead (five active repositories on both hosts plus demo 8 on GitLab), 1 diverged and 2 missing (demo 37's stray branch). Twenty-six demo repositories were active within the previous 60 minutes and skipped; five active repositories remained ahead on both hosts by 1 commit each (demos 14, 16, 30, 36 and 44). A thirteenth GitHub-only branch, `drafts/arc-e1-2026-12-03` on demo 8, and a divergence on demo-8's GitHub `main` (local `main` is one commit ahead and one behind) appeared mid-sync and were left untouched.
- The GitHub venue-table commits through `ea98f7e` (pull requests #29 and #30) were fast-forwarded into local `main` and pushed to GitLab along with this sync's changelog commit. The public catalogue still has 120 demo folders (115 teaching demos and five pilot extracts); no catalogue file changed in this sync apart from this changelog.

### Changed (venue table, 26 December 2026)
- Updated the target-venue table for 70 demos: new first choices for demos 22, 41, 63, 82, 88, 89, 93 and 109; a fallback venue replaced or filled in 54 rows; and a first, a second and a third option for the eight demos that had none recorded. Venue names are targets only.

### Changed (portfolio sync, 25 December 2026)
- Re-checked all 122 demo repositories against GitHub and GitLab. All 122 fetched cleanly and both hosts carry identical branch sets for every repository.
- Fast-forward pushes sent 15 commits across nine inactive demo repositories to both hosts: demos 23, 31, 42, 48, 55, 74, 86, 88 and 94. Demo-23 was pushed at 18:53 UTC after it left the 60-minute window. No force-push, history rewrite or branch deletion was used.
- At the 18:43 UTC snapshot 62 demo repositories were active within the previous 60 minutes and were skipped under the sync rule; seven of them remained ahead of both hosts at that snapshot, and eight active repositories were ahead by 18:55 UTC as concurrent sessions kept committing. The snapshot has 1,311 uncommitted entries across 118 repositories, left untouched; four repositories are clean. Demo 37's known stray `core.fsmonitor=false` branch remains on neither host.
- The public catalogue is unchanged at 120 demos (115 teaching demos and five pilot extracts) with 1,120 tests (1,119 passed, one expected failure).

### Fixed (25 December 2026)
- Root `Makefile`: `DEMO=1`, `DEMO=01` and `DEMO=001` now select the matching three-digit demo folder on GNU Make 4.4, so the Reproducibility Verification workflow can run every demo.

### Changed (venue and review-status lines removed, 25 December 2026)
- Removed target-venue names and review-status wording from the README demo table, demo pages, documentation navigation, syllabus files and templates. Each demo is described by its topic only; target venues and the internal venue map are kept out of the public repository.
- Simplified the README demo table, the demo pages and the documentation navigation.

### Added (demos 117–119 and 122 as public teaching demos, 23 December 2026)
- Added four public teaching extracts, numbered 117–119 and 122 (120 and 121 do not exist): precertified circuits, learned quantum checking, post-quantum delegation chains and certified randomness. Each follows the demo-116 pattern: synthetic fixture, standard-library deterministic offline script, `results/*.json` pass rule, tests, `README.md`, `INSTRUCTIONS.md`, `CITATION.cff`, `Makefile`, a page under `docs/demos/` and an `mkdocs.yml` entry.
- Correction to the 18–22 December entries below: those entries said demos 117–119 and 122 remained outside the public catalogue. That is superseded — the small public teaching extracts are now in the catalogue (120 listed demos: 115 teaching demos and five pilot extracts), while the private research folders where the actual work happens remain private and are not part of this repository. Nothing here is a publication claim.
- Root `Makefile`, the CI reproducibility loop and `tools/check_instructions.py` now cover the four new demos. The catalogue has 1,120 tests: 1,119 pass and one is an expected failure.

### Changed (three-digit folder names, 23 December 2026)
- Every demo folder now uses a three-digit number (`demo-001` … `demo-119`, `demo-122`), so listings sort in numerical order. `make demo DEMO=1`, `DEMO=01` and `DEMO=001` all still work. Page addresses under `docs/demos/` are unchanged.

### Changed (portfolio sync, 22 December 2026)
- Re-checked all 120 demo repositories against GitHub and GitLab. All 120 fetched cleanly and both hosts carry identical branch sets for every repository, including demos 117–119 and 122.
- 1,010 local-branch/remote comparisons: 1,008 level, with only demo 37's known stray `core.fsmonitor=false` branch absent from both hosts. No branch was ahead, behind or diverged, so no demo commits needed publishing.
- All 120 repositories were inactive at the snapshot, so none was skipped under the 60-minute rule. The snapshot at 20:04 UTC has 149 uncommitted entries across 57 of 120 folders, left untouched under the 11 December sync rule; 63 repositories are clean.
- The public catalogue is unchanged at 116 demos (111 teaching demos and five pilot extracts) with 1,088 tests; the private demos remain outside it.

### Changed (portfolio sync, 19 December 2026)
- Re-checked all 120 demo folders: 116 original repositories, the three new quantum/PQ demos 117–119 (now onboarded to both hosts), and new demo 122. Created three private GitLab projects for demos 117–119 and pushed their existing `master` branches; every demo now has both GitHub and GitLab remotes with identical branch sets.
- All 74 active repositories were skipped under the 60-minute rule. No local commits were ahead on any existing remote: 1,010 local-branch/remote comparisons, 1,008 level, with only demo 37's known stray `core.fsmonitor=false` branch absent from both hosts. No branch was ahead, behind or diverged.
- `push-all.sh` now covers all 120 demo repositories, including demos 117–119 and 122.
- The report-close snapshot at 19:49 UTC has 184 uncommitted entries across 56 of 120 folders, left untouched under the 11 December sync rule.
- The public catalogue is unchanged at 116 demos (111 teaching demos and five pilot extracts) with 1,088 tests; the new private demos remain outside it.

### Changed (portfolio sync, 18 December 2026)
- Re-checked all 116 demo repositories against GitHub and GitLab. Both hosts carry identical branch sets. No demo commits were published: all 73 active repositories were skipped under the 60-minute rule, and the 43 inactive repositories were already level on both hosts.
- Five local-branch/remote pairs remain non-level, all in active repositories: demo 6 `main` is 1 commit ahead on both hosts, demo 7 `main` is 3 ahead on both hosts, demo 92 `main` is 8 ahead on GitLab only, and demo 37's stray `core.fsmonitor=false` branch and demo 92's local `final-check` branch are on neither host.
- Three new local-only demo folders (117–119) have Git initialised but no commits or remotes and remain outside the public catalogue. The report-close snapshot has 351 uncommitted entries across 100 of the 119 folders, left untouched under the 11 December sync rule.
- The public catalogue is unchanged at 116 demos (111 teaching demos and five pilot extracts) with 1,088 tests.

### Changed (portfolio sync, 17 December 2026)
- Re-checked all 116 demo repositories against GitHub and GitLab. Both hosts carry identical branch sets. No demo commits were published because every repository was active within the previous 60 minutes: a portfolio-wide draft and simulated-review pass wrote into every demo from 08:43 UTC, with the latest edit at 09:11 UTC.
- Sixteen branches across sixteen repositories remain 94 commits ahead on both hosts; demo 61's `main` remains diverged (51 commits ahead, 36 behind) and demo 37's stray local branch was not pushed. Uncommitted working files were left untouched under the 11 December sync rule.
- The public catalogue is unchanged at 116 demos (111 teaching demos and five pilot extracts) with 1,088 tests.

### Changed (portfolio sync, 16 December 2026)
- Re-checked all 116 demo repositories against GitHub and GitLab. Forty-six local commits across 14 repositories were fast-forwarded to both hosts, and both hosts carry identical branch sets. No force-push or history rewrite was used.
- Ten demos were active within 60 minutes and were left untouched, together with 1,343 uncommitted working entries across 115 repositories. Demo 61's `main` remains diverged (51 commits ahead, 36 behind) and demo 37's stray local branch was not pushed.
- The public catalogue is unchanged at 116 demos (111 teaching demos and five pilot extracts) with 1,088 tests.

### Added (demos 99–116 as public teaching demos, 15 December 2026)
- Added 18 public teaching demos, numbered 99–116: kill-switch dilemma, sleeper agents, without-AI change points, attraction to objects, stored programmes in mechanical devices, agency as the threat, shadow AI, autonomous malware, disinformation attacks, misalignment atlas, causal attribution with Shapley values, certified robustness, GNN cascade awareness, MARL escalation, navigation trust, rogue machines, Bitcoin quantum exposure and cross-chain quantum propagation.
- Each demo has a synthetic fixture, a standard-library deterministic script, a `results/*.json` pass rule, 8 tests, `README.md`, `INSTRUCTIONS.md`, `CITATION.cff`, a `Makefile`, a demo page under `docs/demos/`, and a `mkdocs.yml` navigation entry. The catalogue is now 116 demos: 111 teaching demos and five pilot extracts.
- Updated the root `Makefile` with the new demo directories and per-demo targets through 116 (also restoring the missing demo-061 to demo-065 targets), the CI reproducibility loop, `tools/check_instructions.py` (requires numbers 01–116), the README demo table and counts, `docs/index.md`, `docs/demos/overview.md`, `docs/getting-started/`, the course setup counts, `CONTRIBUTING.md`, `RELEASE_TEMPLATE.md` and the changelog mirror. The full suite is now 1,088 tests (1,087 passed, 1 expected `xfailed`).

### Changed (portfolio sync, 12 December 2026)
- Re-fetched and checked all 98 demo repositories against GitHub and GitLab. Eighty fast-forward pushes across 40 repositories brought 830 local-branch/remote pairs level, and both hosts now carry identical branch sets. No force-push, history rewrite or branch deletion was used.
- Uncommitted working files in 74 repositories were left untouched under the 11 December sync rule. Demo 61's `main` remains diverged (38 commits ahead, 36 behind) and was skipped for author reconciliation; demo 37's stray `core.fsmonitor=false` branch was not pushed.
- The public catalogue remains 98 demos (93 teaching demos and five pilot extracts) with 944 tests.

### Added (98-demo public catalogue and demos 94–98, 11 December 2026)
- Added public teaching extracts of five research pilots as demos 94–98: non-LLM baselines under leave-one-presentation-out evaluation, a contamination probe with a keyed remap, a Socratic fidelity answer-key guard, delegated-action coding in published rules, and a pre-commitment check against negotiation-manipulation attacks. Each carries synthetic fixtures, a student script, 8 tests, `INSTRUCTIONS.md`, results and a documentation page.
- The catalogue now states 98 demos: 93 teaching demos and five pilot extracts. Updated the README demo table, `docs/index.md`, `docs/demos/overview.md`, `mkdocs.yml`, `CONTRIBUTING.md`, the root `Makefile`, the CI demo loop and `tools/check_instructions.py`; the full suite is now 944 tests (943 passed, 1 expected `xfailed`).
- Renamed the research-version heading in all 93 teaching READMEs and from `tools/figures/docs.py`; the section is now "What the research version adds". Removed the "private research repo/demo" provenance wording from demo READMEs and the README table.

### Changed (portfolio synchronisation, second pass, 11 December 2026)
- Demo 98 (`demo-98-precommit-check-negotiation-pilot`) was claimed for the COUNTERSIGN bid with a README and a grant link only; it is now a repository on GitHub and GitLab like every other demo. At that point it stayed outside this catalogue, which remained at 93 public teaching folders; the same-day entry above replaced that arrangement with public teaching extracts of demos 94–98.
- Committed and pushed the work that had appeared since the first pass: the uniqueness correction in demo 68, the vision-check log and Figure 1/Table 3 revisions in demo 79, and the root repository's grant-map and Z Code prompt-pack updates.
- Re-audited every local branch against both hosts (830 branch/remote comparisons, zero mismatches); no force-push and no history rewrite. The remaining uncommitted files are build by-products, LaTeX intermediates, ARC job logs and raw downloaded data.

### Changed (portfolio synchronisation audit, 11 December 2026)
- Audited all 97 local demo working copies against GitHub and GitLab. No repository was behind either host and no branch had diverged; every checked-out branch and every local branch now matches both remotes (830 branch/remote comparisons, zero mismatches, no force-push and no history rewrite).
- Committed and pushed work that was sitting uncommitted in 15 demos (12, 15, 16, 22, 40, 43, 47, 53, 62, 64, 67, 68, 69, 86, 89 and 96): submission packs, ARC fetch scripts, analysis outputs, generated macros and data manifests. Build by-products, caches, ARC job logs, LaTeX intermediates and raw downloaded data stay untracked locally.
- Pushed the root repository's 13-commit backlog to GitLab and added the 10–11 December notes and prompt packs, so the working copy, GitHub and GitLab agree.
- This teaching repository remains at 93 public demo folders with an internally consistent catalogue; demos 94 and 95 stay private research pilots.

### Changed (portfolio synchronisation audit, 9 December 2026)
- Audited all 95 demo repositories against GitHub and GitLab. No repository was behind either host; every checked-out branch and every default branch was level with or ahead of both remotes.
- Committed and pushed new exploratory Claude-judge and ARC work in nine repositories (demos 03, 23, 29, 37, 50, 51, 53, 60 and 71): hosted-judge wrappers, capped batch clients, deviation amendments, ARC job scripts and analysis summaries.
- A further 29 repositories carried unpushed commits from earlier work. In total 38 repositories were fast-forward pushed on their checked-out and default branches (76 pushes, GitHub and GitLab); no force-push and no history rewrite. Four repositories that received new commits during the audit (demos 14, 18, 50 and 73) were pushed again.
- This teaching repository remains at 93 public demo folders with an internally consistent catalogue; demos 94 and 95 stay private research pilots. No catalogue or demo-folder change was warranted.

### Fixed (cloud-sync conflict copies in git metadata, 8 December 2026)
- Quarantined 2,295 stray cloud-sync conflict copies (`name (1).ext`) that had accumulated inside `.git` directories and working trees since October, 592 of them inside git metadata. Invalid ref names such as `refs/heads/main (1)` were failing `git fetch` with "did not send all necessary objects"; all 95 demo repositories, this repository and the root repository now fetch cleanly from GitHub and GitLab. Nothing was deleted: every moved file is preserved under a dated quarantine, no conflict copy was tracked by any repository, and the 74 divergent copies inside the `_enhance` worktrees were left in place because they differ from their base files.

### Changed (late commits from the 8 December audit)
- Eleven repositories carried work committed after the first audit pass (demos 02, 04, 06, 07, 17, 21, 31, 35, 40, 63 and 90): submission packs, regenerated figures, the sealed R7 leg and its state rebuild, and the E3 multiverse analysis. Each work set was committed and fast-forward pushed to both hosts.
- Pushed 35 repositories' checked-out and default branches (70 pushes, GitHub and GitLab), including five GitLab branches that did not yet exist. Re-verified all 95 repositories: 362 branch/remote comparisons, zero mismatches, no force-push and no history rewrite.

### Changed (portfolio synchronisation audit, 8 December 2026)
- Audited the 95 numbered demo repositories against both hosts. Twenty-five repositories carried uncommitted work (analysis scripts, ARC kits, results, submission packs); each work set was committed and pushed to GitHub and GitLab. Every repository's checked-out branch and default branch now matches both remotes, with no force-push and no history rewrite.
- This teaching repository remains at 93 public demo folders; demos 94 and 95 stay private research pilots. The catalogue is unchanged.

### Fixed (standalone teaching folders, 7 December 2026)
- Demos 07, 08 and 09 now carry a vendored copy of the course-wide `shared/anonymize.py` helper, so each folder's `make test` and `make demo` run after the folder is copied out of the repository on its own. An isolation sweep of all 93 folders (copy one folder to an empty directory, run both targets) passes 93/93.
- The README now states that every demo folder is self-contained.

### Changed (demo count wording, 7 December 2026)
- The README, docs index, demos overview, GitHub description and GitLab description now state 93 public teaching demos drawn from a 95-demo research programme. Demos 94 and 95 are private research pilots and are not mirrored here.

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
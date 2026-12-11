# Demo 97: Delegated Action — What Published Rules Say an AI System May Do

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Separate what an AI system may do from what students or staff may use
- Code a sentence only when an AI subject, a permission modal and an action verb co-occur
- Report prevalence with a Wilson interval and two-coder agreement with Cohen's kappa
- See how one wording choice moves the count

## How it works

The fixture holds 20 synthetic governance excerpts, one per provider (`fixtures/excerpts.json`). A provider counts as positive when one sentence contains all three elements:

1. **AI subject** — `AI system`, `AI tool`, `AI agent`, `automated agent`, `AI assistant`, `assistant` or (coder 1 only) bare `system` (`student/rules.py`).
2. **Permission modal** — `may`, `can`, `shall` or (coder 1 only) `is permitted to` (`student/rules.py`).
3. **Action verb** — one of `act`, `decide`, `send`, `mark`, `enrol`, `admit` (`student/rules.py`).
4. **Two coders** — coder 2 drops bare `system` and `is permitted to`, so it is stricter (`student/rules.py`).
5. **Agreement** — observed agreement and Cohen's kappa, with prevalence and a 95% Wilson interval (`student/rules.py`).

Coder 1 finds 8 of 20 providers (0.400, interval 0.219 to 0.613). Coder 2 finds 6; the pair agrees on 18 of 20 and kappa is 0.783. The two disagreements are the bare-`system` sentence and the `is permitted to` sentence: both are real wording choices, not coding mistakes.

## Conceptual Explanation

A policy can regulate **use** (what students and staff may do with AI) without regulating **delegated action** (what the institution lets an AI system do on its behalf). The second is the object of interest here.

- **Subject** — "students may use AI" is not delegated action, even though an AI word appears.
- **Modal** — "the AI system is described" has no permission.
- **Action** — "the AI system may be inspected" is passive and grants nothing.
- **Agreement** — two coders who differ on two sentences still agree on 90% of the sample, but kappa corrects for chance and reports 0.783. Reporting both makes the disagreement visible.

The toy coders are deterministic, so the result is reproducible. In the full study two human readers code the excerpts, and the same agreement machinery is used before any prevalence is reported.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic excerpts (`fixtures/excerpts.json`); every provider, policy sentence and count is invented
- No network access, no credentials, standard library only
- No real institution is named, quoted or characterised
- Results demonstrate a coding calculation; they are not a finding about UK higher education

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/rules.json` |

## Research Connection

This demo distils, in simplified form, the document-availability and AI-rule pilot (ECO-VERITAS P-A) in the author's research programme. The full pilot draws 120 providers from a 466-provider frame and reads archived governance pages; this page uses 20 invented excerpts and two rule-based coders. Nothing here is a publication claim or a venue result.

## Exercise

Add the sentence `The AI system may be inspected by the regulator.` to the fixture. Which coder counts it, and why should the action list decide the answer before the sentence is read?

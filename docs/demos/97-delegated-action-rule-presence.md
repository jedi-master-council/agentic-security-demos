# Demo 97: Delegated Action — What Published Rules Say an AI System May Do

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-097-delegated-action-rule-presence/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Separate what an AI system may do from what students or staff may use
- Code a sentence only when an AI subject, a permission modal and an action verb co-occur
- Report prevalence with a Wilson interval and two-coder agreement with Cohen's kappa
- See how one wording choice moves the count

## Conceptual Explanation

The fixture holds 20 synthetic governance excerpts, one per provider. A provider counts as positive when one sentence contains all three elements:

- **AI subject** — `AI system`, `AI tool`, `AI agent`, `automated agent`, `AI assistant`, `assistant` or (coder 1 only) bare `system`;
- **Permission modal** — `may`, `can`, `shall` or (coder 1 only) `is permitted to`;
- **Action verb** — one of `act`, `decide`, `send`, `mark`, `enrol`, `admit`.

Coder 2 drops bare `system` and `is permitted to`, so it is stricter. Coder 1 finds 8 of 20 providers (0.400, Wilson interval 0.219 to 0.613). Coder 2 finds 6; the pair agrees on 18 of 20 and Cohen's kappa is 0.783. The two disagreements are the bare-`system` sentence and the `is permitted to` sentence: both are wording choices, not coding mistakes.

Target venue (option A): **Higher Education**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every provider, policy sentence and count is invented (`fixtures/excerpts.json`)
- No network access, no credentials, standard library only
- No real institution is named, quoted or characterised
- Results demonstrate a coding calculation; they are not a finding about UK higher education

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=97` |
| Output | `demo-097-delegated-action-rule-presence/results/rules.json` |

## Exercise

Add the sentence `The AI system may be inspected by the regulator.` to the fixture. Which coder counts it, and why should the action list decide the answer before the sentence is read?

## Research Connection

This demo distils, in simplified form, the document-availability and AI-rule pilot (ECO-VERITAS P-A) in the author's research programme. The full pilot draws 120 providers from a 466-provider frame and reads archived governance pages; this page uses 20 invented excerpts and two rule-based coders. Nothing on this page describes a publication, a venue result or a measured effect size.

---

Source: [`demo-097-delegated-action-rule-presence`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-097-delegated-action-rule-presence) in the repository.

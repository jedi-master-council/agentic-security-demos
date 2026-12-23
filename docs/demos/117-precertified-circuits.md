# Demo 117: Precertified Circuits — Error Certificates Before the Run

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-117-precertified-circuits/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Read a pre-run error certificate as a bound, not a promise
- Compare selecting compilations by lowest bound against fixed random picks
- Measure coverage: how often the actual error stays inside the bound
- Separate a tighter bound from a safer outcome

## Conceptual Explanation

Each synthetic candidate compilation carries a certified error bound and a realised error. A selector that always picks the lowest bounds gets tighter certificates, but coverage — the share of picks whose realised error is within bound — is the quantity that tells you whether the certificate meant anything. Optimising the bound can quietly change which failures you are exposed to.

Target venue (option A): **NQCC SparQ**, 31 December 2026. Options B and C are open, sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every candidate, bound and error is invented
- No network access, no credentials, standard library only
- No quantum hardware is contacted; nothing here is a measured result

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=117` |
| Output | `demo-117-precertified-circuits/results/` |

## Research Connection

This demo is the public teaching extract of a quantum-circuit certification study in the author's research programme. The full study fixes its protocol before analysis; this page uses invented candidates and bounds. Nothing here describes a publication, a venue result or a measured effect.

---

Source: [`demo-117-precertified-circuits`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-117-precertified-circuits) in the repository.

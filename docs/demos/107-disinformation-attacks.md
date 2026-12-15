# Demo 107: Disinformation Attacks — Coordination, Reach and Correction

> **▶️ New here? Follow the step-by-step [Execution Instructions](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-107-disinformation-attacks/INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Detect coordination from timing and distinct accounts rather than from content
- Separate same-bucket coordination from the same accounts posting across time
- Estimate reach for coordinated posts and the reach of corrections
- Report a residual shift index that shows what corrections do and do not reduce

## Conceptual Explanation

The fixture holds eighteen synthetic posts across five claims, with an account, a time bucket, a reach figure and a correction flag. A claim is coordinated when at least three distinct accounts post it (not counting corrections) in the same bucket.

- **Bucket grouping** — distinct non-correction accounts are counted per claim and bucket;
- **Coordinated claim** — true when any bucket reaches three accounts;
- **Coordinated reach** — total reach of the non-correction posts in coordinated buckets;
- **Correction reach** — total reach of correction posts for the claim;
- **Shift index** — `(coordinated_reach / 1000) / (1 + correction_reach / 200)`, reported per claim and in total.

Three claims are coordinated: C01 (3 accounts, reach 1200, correction 200), C03 (4 accounts, reach 2000, correction 450) and C05 (3 accounts, reach 1950, no correction). C02 has two accounts in one bucket and C04 has three accounts spread across three buckets, so neither is coordinated. Coordinated reach totals 5150; the shift index falls from 5.150 to 3.165 (reduction 0.385).

Target venue (option A): **Journal of Cybersecurity**. Options B and C are the sequential fallbacks recorded in `venue.yaml`.

## Safety Notice

⚠️ **This is a teaching demonstration using synthetic fixtures only.**
- Every account, claim, bucket and reach figure is invented (`fixtures/posts.json`)
- No network access, no credentials, standard library only
- No social platform is queried; the posts are invented records
- Results demonstrate a detection procedure; they are not findings about any campaign

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| OS | Linux/macOS/Windows |
| Command | `make demo DEMO=107` |
| Output | `demo-107-disinformation-attacks/results/campaign.json` |

## Exercise

Move P14 and P15 into bucket 13. Does C04 become coordinated, and how does the shift index change? Then add a correction post to C05 with reach 950 and compute how much of its shift the correction reduces; is that one correction enough to bring C05 below C01?

## Research Connection

This demo is the public teaching extract of the disinformation attacks study in the author's research programme. The full study includes an adversarial audit fixed before analysis; this page uses eighteen invented posts and a deterministic coordination rule. Nothing on this page describes a publication, a venue result or evidence about any real campaign.

---

Source: [`demo-107-disinformation-attacks`](https://github.com/jedi-master-council/agentic-security-demos/blob/main/demo-107-disinformation-attacks) in the repository.

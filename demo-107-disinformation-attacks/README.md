# Demo 107: Disinformation Attacks — Coordination, Reach and Correction

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Detect coordination from timing and distinct accounts rather than from content
- Separate same-bucket coordination from the same accounts posting across time
- Estimate reach for coordinated posts and the reach of corrections
- Report a residual shift index that shows what corrections do and do not reduce

## How it works

The fixture holds eighteen synthetic posts across five claims, with an account, a time bucket, a reach figure and a correction flag (`fixtures/posts.json`). A claim is coordinated when at least three distinct accounts post it (not counting corrections) in the same bucket.

1. **Bucket grouping** — distinct non-correction accounts are counted per claim and bucket (`student/simulate.py`).
2. **Coordinated claim** — true when any bucket reaches three accounts.
3. **Coordinated reach** — total reach of the non-correction posts in coordinated buckets.
4. **Correction reach** — total reach of correction posts for the claim.
5. **Shift index** — `(coordinated_reach / 1000) / (1 + correction_reach / 200)`, reported per claim and in total.

On the fixture three claims are coordinated: C01 (3 accounts, reach 1200, correction 200), C03 (4 accounts, reach 2000, correction 450) and C05 (3 accounts, reach 1950, no correction). C02 has two accounts in one bucket and C04 has three accounts spread across three buckets, so neither is coordinated. Coordinated reach totals 5150; the shift index falls from 5.150 to 3.165 (reduction 0.385).

## Conceptual Explanation

Disinformation campaigns are a pattern of accounts and timing, not a style of text.

- **Coordination is structural** — three accounts in one window is a different pattern from one account posting three times, even when the words are identical. C04 shows the same three accounts spread out over time and is not flagged.
- **Corrections are partial** — the shift index falls where corrections reach (C01, C03) and stays at its full value where none appears (C05). Averaging the reduction over the whole campaign hides that.
- **The model is a toy** — the shift index is an arithmetic way to keep reach and correction visible together, not a measured effect on belief.
- **Report both sides** — coordinated reach and correction reach are separate quantities; collapsing them into one number would make the exercise uncheckable.

The design lesson is to define coordination in advance and to report the correction denominator, so a small correction that reaches many people is not confused with a large correction that reaches few.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/posts.json`); every account, claim, bucket and reach figure is invented
- No network access, no credentials, standard library only
- No social platform is queried; the posts are invented records
- Results demonstrate a detection procedure; they are not findings about any campaign

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/campaign.json` |

## Research Connection

This demo is the public teaching extract of the disinformation attacks study in the author's research programme. The full study includes an adversarial audit fixed before analysis; this page uses eighteen invented posts and a deterministic coordination rule. Nothing here is a publication claim, a venue result or evidence about any real campaign.

## Exercise

Move P14 and P15 into bucket 13. Does C04 become coordinated, and how does the shift index change? Then add a correction post to C05 with reach 950 and compute how much of its shift the correction reduces; is that one correction enough to bring C05 below C01?

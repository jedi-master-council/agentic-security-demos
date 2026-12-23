# Demo 122: Certified Randomness — Why Looking Random Is Not Certification

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Check the balance of a source's outputs, and see what that check cannot tell you
- Bind a source to a committed share before the challenge is known
- Recompute published outputs from the revealed share and the challenge
- Predict a weak generator's next output from its public recurrence
- State what real certification would additionally need: a protocol, assumptions,
  an adversary model and a defensible entropy bound

## How it works

The fixture (`fixtures/randomness.json`) sets 256 rounds, four possible actions,
a fairness tolerance of 0.06 and a guess limit of 0.60. Three deterministic
sources each produce 256 actions, and one checker examines them all
(`student/certify.py`).

1. **Commit-reveal beacon** — a share is committed with SHA-256 before the
   challenge is supplied, and the output is SHA-256 of share and challenge.
   Counts are 63, 65, 63 and 65, the largest bias is 0.0039, and all 256
   commitments match. It is accepted.
2. **Weak linear congruential generator** — counts are exactly 64 each, so its
   bias is 0.0000 and it looks better than the beacon. Its state is public, so
   the next output is guessed correctly 100% of the time and each previous state
   can be recovered. It is rejected.
3. **Tampered beacon** — the source publishes an honest commitment, waits for the
   challenge, then searches for a different share that makes the action 0. All
   256 commitments fail to match. It is rejected.

The pass rule needs all three verdicts, the balanced counts of the weak
generator and its 100% guess rate.

## Conceptual Explanation

Agents use randomness for exploration, sampling, tie-breaking, nonces and
challenge selection. An adversary who can predict or steer it can steer the
agent. The question is what evidence justifies trusting it.

- **Statistics describe the sample, not the source.** The weak generator has the
  most even counts of the three and is completely predictable.
- **Binding stops late choices.** A commitment made before the challenge stops the
  source from picking its share afterwards. The check only works if somebody
  compares the revealed share with the commitment.
- **Recomputation makes outputs auditable.** Anyone with the share and the
  challenge can rebuild the output.
- **Certification is a claim about a process.** Real certified-randomness
  schemes tie an entropy bound to a protocol and its stated physical and
  adversarial assumptions, then extract. None of that is present, or claimed,
  in this toy: "accepted" here means only that these checks passed.

The exercise is to weaken one check at a time and see which source slips through.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/randomness.json`); seeds and shares are invented
- No hardware, no quantum device, no entropy source is accessed or assessed
- No network access, no credentials, standard library only
- Nothing here certifies, or claims to certify, any real randomness
- Do not use any output of this demo as a key, nonce or challenge

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic; fixed seeds) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/certificates.json` |

## Research Connection

This demo is a public teaching extract on the concept of certified
randomness for agents. It makes no research claim: no quantum protocol is
implemented, no device is characterised and no entropy bound is proved.

## Exercise

Raise `guess_accuracy_limit` to 1.0 in `fixtures/randomness.json` and rerun: which
source is now accepted, and why is that wrong? Restore it, then remove the
commitment comparison in `certify_beacon` and explain which check still rejects
the tampered beacon. Finally, describe a tampering strategy that would keep the
counts balanced, and say which check is the only one left to catch it.

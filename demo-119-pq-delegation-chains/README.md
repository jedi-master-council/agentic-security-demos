# Demo 119: PQ Delegation Chains — Size Overhead, Verification Budget and a Cap the Chain Exceeds

<p align="center">
  <img src="https://img.shields.io/badge/Teaching%20demo-Synthetic%20only-blue?style=flat-square" alt="Teaching demo">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Network-Offline%20only-success?style=flat-square" alt="Offline only">
</p>

> **▶️ New here? Follow the step-by-step [Execution Instructions](INSTRUCTIONS.md)** — every command with expected output.

## Learning Objectives

- Model a multi-hop agent delegation chain as a base payload plus a per-hop cost
- Compute per-hop size overhead for classical, post-quantum and hybrid signatures
- Compare total chain size against a size cap and verification time against a budget
- Identify which constraint binds first, and recognise an honest negative result

## How it works

The fixture defines four signature schemes, a 256-byte base payload, 128 bytes of metadata per hop, a 16384-byte (16 KiB) size cap, a 2.0 ms verification budget and a target chain of 6 hops (`fixtures/chains.json`). Each hop carries its signature, its public key and the metadata.

1. **Per-hop bytes** — signature + public key + metadata (`student/delegation.py`). Classical costs 224 B/hop; the lattice-style post-quantum scheme costs 3860 B/hop (17.2321×, +3636 B/hop); the hash-based scheme 8016 B/hop; the hybrid 3956 B/hop.
2. **Chain size** — `256 + hops × per-hop bytes`, compared with the 16384-byte cap.
3. **Verification time** — `hops × verify_ms_per_hop`, compared with the 2.0 ms budget.
4. **Maximum hops** — separately under the size cap and under the time budget; the smaller limit is the binding constraint.

At 6 hops the classical chain is 1600 bytes and verifies in 0.36 ms, fitting both limits. The lattice-style post-quantum chain is 23416 bytes — 7032 bytes over the cap — yet verifies in only 0.72 ms. It first exceeds the cap at hop 5 (19556 bytes; 4 hops is 15696 bytes and still fits), so its maximum is 4 hops by size against 16 by time: size binds. The hash-based scheme fails both limits at 6 hops (48352 bytes, 5.40 ms; maximum 2 hops either way), and the hybrid also fails on size (23992 bytes, 1.08 ms).

**The deployment verdict is therefore negative**: as modelled, a 6-hop post-quantum delegation chain does not fit the size cap, even though verification is fast enough. The demonstration passes by showing exactly that failure, not by hiding it.

## Conceptual Explanation

Delegation chains multiply whatever each hop carries, and post-quantum signatures are much larger than classical ones.

- **Size, not speed** — the lattice-style scheme verifies comfortably inside budget at every length shown, but each hop adds 3860 bytes. A cap sized for classical tokens is exhausted after 4 hops.
- **Binding constraint** — classical chains here are limited by verification time (33 hops) long before size (72); post-quantum and hybrid chains are limited by size. Migrating signatures moves the bottleneck.
- **Design responses** — cap chain length, raise the cap deliberately, cache or reference public keys instead of carrying them at every hop, aggregate or compress where the scheme allows, or delegate with shorter chains and re-issue. Each trades size against freshness, state or complexity.
- **Teaching parameters** — the signature and key sizes match published standard parameter sets (Ed25519, ML-DSA-44, SLH-DSA-SHA2-128s; the hybrid adds the first two). Verify times, metadata, cap and budget are invented, and nothing here was measured. The value is in the procedure, not the numbers.

The exercise is to cache public keys (set them to 0 bytes per hop) and watch which schemes then fit.

## Safety Notice

⚠️ **Teaching demonstration only.**
- Synthetic fixture (`fixtures/chains.json`); sizes are public parameter sizes, every timing and limit is invented
- No network access, no credentials, standard library only
- No real signature is created or verified; nothing here is cryptographic advice
- Results demonstrate a budgeting procedure; they are not claims about any real scheme

## Reproducibility Metadata

| Field | Value |
|-------|-------|
| Randomness | none (deterministic) |
| Python | 3.10+ (standard library only) |
| Command | `make demo` then `make test` |
| Output | `results/delegation.json` |

## Research Connection

This is a small public teaching demo of one budgeting idea: per-hop signature size compounds across a delegation chain and can breach a size cap before verification time matters. It uses public parameter sizes with invented timings and limits, and makes no publication or venue claim.

## Exercise

Cache public keys instead of carrying them: set every `public_key_bytes` to 0 and rerun. Which schemes now fit at 6 hops, and what is the new binding constraint for each? Then restore the fixture, raise the size cap to 32768 bytes, and explain why the hash-based scheme still fails.

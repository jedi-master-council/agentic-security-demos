# Demo 119: PQ Delegation Chains — Execution Instructions

> **Where to run this.** All commands below run inside `demo-119-pq-delegation-chains/`.
> From the repository root, `cd demo-119-pq-delegation-chains`.
> Check: `pwd` ends with `demo-119-pq-delegation-chains`; `ls` shows `student/`, `tests/` and `fixtures/`.
> If `cd` says `no such file or directory`, you were not in the repository root:
> `cd` to the folder that contains `demo-119-pq-delegation-chains`, then retry.

> **Step-by-step guide for students.** For the concepts see [README.md](README.md).

---

## ⏱️ Overview

| What | Time | Command |
|------|------|---------|
| Environment check | 1 min | `python3 --version` |
| Run tests | 1 min | `python3 -m pytest tests/ -v` |
| Run the demo | 1 min | `python3 student/delegation.py` (or `make demo DEMO=119` from the repository root) |
| Exercise | 10 min | see Step 3 |
| **Total** | **~15 min** | |

**Safety**: 100% offline, standard library only. All fixtures are synthetic.

---

## Step 0 — Environment Check

```bash
cd demo-119-pq-delegation-chains
python3 --version          # 3.10 or newer
```

## Step 1 — Run the Tests

```bash
python3 -m pytest tests/ -v
```

**Expected**: `8 passed`.

## Step 2 — Run the Demonstration

```bash
python3 student/delegation.py
```

**Expected output**:

```text
schemes: 4  target hops: 6  base: 256 B  metadata/hop: 128 B  size cap: 16384 B  verify budget: 2.0 ms
scheme        per-hop   size@6  over cap  verify@6  fits size  fits time  max hops (size/time)
classical         224     1600         0      0.36       True       True  72/33
pq_lattice       3860    23416      7032      0.72      False       True  4/16
pq_hash          8016    48352     31968      5.40      False      False  2/2
hybrid           3956    23992      7608      1.08      False       True  4/11

pq_lattice size by hops: 1=4116, 2=7976, 4=15696, 5=19556, 6=23416
first hop exceeding cap (pq_lattice): 5
per-hop overhead vs classical: pq_lattice 17.2321x (+3636 B/hop), pq_hash 35.7857x (+7792 B/hop), hybrid 17.6607x (+3732 B/hop)
binding constraint: classical=time, pq_lattice=size, pq_hash=both, hybrid=size
deployment verdict at 6 hops: classical fits; pq_lattice FAILS size cap (verify budget met)
pass rule met: True
lesson: post-quantum signatures multiply per-hop size, so a delegation chain can breach a size cap long before verification time becomes the problem. Budget bytes per hop, cap chain length, or cache public keys instead of carrying them at every hop.
```

Note the honest negative: `pass rule met: True` means the demonstration worked — it showed the post-quantum chain failing the size cap. The deployment verdict itself is a failure at 6 hops.

This also writes `results/delegation.json`.

## Step 3 — Break It (Exercise)

Cache public keys instead of carrying them: set every `public_key_bytes` to 0 in `fixtures/chains.json` and rerun. Which schemes now fit at 6 hops, and what is the new binding constraint for each? Then restore the fixture, raise the size cap to 32768 bytes, and explain why the hash-based scheme still fails.

---

## Reproducibility Table

| Field | Your value |
|-------|------------|
| Python version | |
| Tests passed | |
| Output identical to Step 2? | |

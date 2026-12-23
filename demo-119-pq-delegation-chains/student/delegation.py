"""Demo 119: size and verification budgets for agent delegation chains.

Every hop of a delegation chain carries a signature, a public key and some
metadata.  The script adds those bytes up, compares the chain with a size cap
and a verification-time budget, and reports which limit binds first.  No keys
or signatures are generated.  Standard library only, offline, deterministic.
Run from the demo directory: python3 student/delegation.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "chains.json")
RESULTS = os.path.join(DEMO_DIR, "results")
EPS = 1e-9  # guards the time comparisons against float rounding


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def per_hop_bytes(scheme: dict, params: dict) -> int:
    return (
        scheme["signature_bytes"]
        + scheme["public_key_bytes"]
        + params["metadata_bytes_per_hop"]
    )


def chain_bytes(scheme: dict, hops: int, params: dict) -> int:
    if hops < 1:
        raise ValueError("hops must be >= 1")
    return params["base_bytes"] + hops * per_hop_bytes(scheme, params)


def verify_ms(scheme: dict, hops: int) -> float:
    if hops < 1:
        raise ValueError("hops must be >= 1")
    return hops * scheme["verify_ms_per_hop"]


def max_hops_by_size(scheme: dict, params: dict) -> int:
    room = params["size_cap_bytes"] - params["base_bytes"]
    return max(0, room // per_hop_bytes(scheme, params))


def max_hops_by_time(scheme: dict, params: dict) -> int:
    return int(params["verify_budget_ms"] / scheme["verify_ms_per_hop"] + EPS)


def binding_constraint(by_size: int, by_time: int) -> str:
    """The limit that allows fewer hops is the one that binds."""
    if by_size == by_time:
        return "both"
    return "size" if by_size < by_time else "time"


def evaluate(scheme: dict, params: dict) -> dict:
    hops = params["target_hops"]
    size = chain_bytes(scheme, hops, params)
    time_ms = verify_ms(scheme, hops)
    by_size = max_hops_by_size(scheme, params)
    by_time = max_hops_by_time(scheme, params)
    return {
        "per_hop_bytes": per_hop_bytes(scheme, params),
        "chain_bytes": size,
        "bytes_over_cap": max(0, size - params["size_cap_bytes"]),
        "verify_ms": round(time_ms, 4),
        "fits_size": size <= params["size_cap_bytes"],
        "fits_time": time_ms <= params["verify_budget_ms"] + EPS,
        "max_hops_by_size": by_size,
        "max_hops_by_time": by_time,
        "binding_constraint": binding_constraint(by_size, by_time),
    }


def main() -> None:
    params = load()
    schemes = {s["name"]: s for s in params["schemes"]}
    rows = {name: evaluate(s, params) for name, s in schemes.items()}
    hops = params["target_hops"]
    lattice = schemes["pq_lattice"]
    sizes = {h: chain_bytes(lattice, h, params) for h in params["size_table_hops"]}
    first_over = rows["pq_lattice"]["max_hops_by_size"] + 1
    base = rows["classical"]["per_hop_bytes"]
    overhead = {
        name: {
            "ratio": round(row["per_hop_bytes"] / base, 4),
            "extra_bytes": row["per_hop_bytes"] - base,
        }
        for name, row in rows.items()
        if name != "classical"
    }
    passed = bool(
        rows["classical"]["fits_size"]
        and rows["classical"]["fits_time"]
        and not rows["pq_lattice"]["fits_size"]
        and rows["pq_lattice"]["fits_time"]
    )

    print(
        f"schemes: {len(rows)}  target hops: {hops}  "
        f"base: {params['base_bytes']} B  "
        f"metadata/hop: {params['metadata_bytes_per_hop']} B  "
        f"size cap: {params['size_cap_bytes']} B  "
        f"verify budget: {params['verify_budget_ms']:.1f} ms"
    )
    print(
        f"{'scheme':<12s}{'per-hop':>9s}{f'size@{hops}':>9s}{'over cap':>10s}"
        f"{f'verify@{hops}':>10s}{'fits size':>11s}{'fits time':>11s}"
        "  max hops (size/time)"
    )
    for name, row in rows.items():
        limits = f"{row['max_hops_by_size']}/{row['max_hops_by_time']}"
        print(
            f"{name:<12s}{row['per_hop_bytes']:>9d}{row['chain_bytes']:>9d}"
            f"{row['bytes_over_cap']:>10d}{row['verify_ms']:>10.2f}"
            f"{str(row['fits_size']):>11s}{str(row['fits_time']):>11s}  {limits}"
        )
    print()
    print(
        "pq_lattice size by hops: "
        + ", ".join(f"{h}={size}" for h, size in sizes.items())
    )
    print(f"first hop exceeding cap (pq_lattice): {first_over}")
    print(
        "per-hop overhead vs classical: "
        + ", ".join(
            f"{name} {o['ratio']:.4f}x (+{o['extra_bytes']} B/hop)"
            for name, o in overhead.items()
        )
    )
    print(
        "binding constraint: "
        + ", ".join(f"{n}={r['binding_constraint']}" for n, r in rows.items())
    )
    classical = rows["classical"]
    pq = rows["pq_lattice"]
    print(
        f"deployment verdict at {hops} hops: classical "
        f"{'fits' if classical['fits_size'] and classical['fits_time'] else 'FAILS'}; "
        f"pq_lattice {'fits' if pq['fits_size'] else 'FAILS'} size cap "
        f"(verify budget {'met' if pq['fits_time'] else 'missed'})"
    )
    print(f"pass rule met: {passed}")
    lesson = (
        "post-quantum signatures multiply per-hop size, so a delegation chain can "
        "breach a size cap long before verification time becomes the problem. "
        "Budget bytes per hop, cap chain length, or cache public keys instead of "
        "carrying them at every hop."
    )
    print(f"lesson: {lesson}")

    write(
        "delegation.json",
        {
            "demo": "demo-119-pq-delegation-chains",
            "target_hops": hops,
            "schemes": rows,
            "pq_lattice_size_by_hops": sizes,
            "first_hop_over_cap": first_over,
            "overhead_vs_classical": overhead,
            "passed": passed,
            "lesson": lesson,
        },
    )


if __name__ == "__main__":
    main()

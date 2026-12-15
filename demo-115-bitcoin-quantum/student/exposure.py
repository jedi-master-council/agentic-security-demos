"""Demo 115: Bitcoin and quantum risk - UTXO categories and scenarios.

A synthetic UTXO set is split into script categories with a value, an output
count and a script-risk weight. The script reports each category's share of
value and of outputs, the risk ratio between them, and a scenario table that
maps hypothetical qubit/time points to a share of ECDSA keys broken and the
resulting weighted exposure.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/exposure.py
"""
from __future__ import annotations

import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "utxos.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def category_rows(data: dict) -> list[dict]:
    total_utxos = sum(c["utxos"] for c in data["categories"])
    total_btc = sum(c["btc"] for c in data["categories"])
    if total_utxos <= 0 or total_btc <= 0:
        raise ValueError("fixture must have positive UTXO count and value")
    rows = []
    for cat in data["categories"]:
        value_share = cat["btc"] / total_btc
        utxo_share = cat["utxos"] / total_utxos
        ratio = value_share / utxo_share if utxo_share else 0.0
        rows.append(
            {
                "id": cat["id"],
                "utxos": cat["utxos"],
                "btc": cat["btc"],
                "value_share": round(value_share, 4),
                "utxo_share": round(utxo_share, 4),
                "risk_ratio": round(ratio, 4),
                "script_risk": cat["script_risk"],
                "public_key_exposed": cat["public_key_exposed"],
            }
        )
    return rows


def scenario_rows(data: dict, totals: dict) -> list[dict]:
    weighted = sum(c["btc"] * c["script_risk"] for c in data["categories"])
    rows = []
    for scenario in data["scenarios"]:
        if not 0.0 <= scenario["break_share"] <= 1.0:
            raise ValueError("break_share must be between 0 and 1")
        exposed_btc = weighted * scenario["break_share"]
        exposure_share = exposed_btc / totals["total_btc"]
        rows.append(
            {
                "name": scenario["name"],
                "qubits": scenario["qubits"],
                "hours": scenario["hours"],
                "break_share": scenario["break_share"],
                "exposed_btc": round(exposed_btc, 2),
                "exposure_share": round(exposure_share, 4),
                "unexposed_btc": round(totals["total_btc"] - exposed_btc, 2),
            }
        )
    return rows


def main() -> None:
    data = load()
    totals = {
        "total_utxos": sum(c["utxos"] for c in data["categories"]),
        "total_btc": sum(c["btc"] for c in data["categories"]),
    }
    weighted_btc = sum(c["btc"] * c["script_risk"] for c in data["categories"])
    categories = category_rows(data)
    scenarios = scenario_rows(data, totals)
    p2pk = next(row for row in categories if row["id"] == "p2pk")
    shares = [row["exposure_share"] for row in scenarios]
    monotone = all(shares[i] <= shares[i + 1] for i in range(len(shares) - 1))
    passed = (
        p2pk["risk_ratio"] > 5
        and p2pk["value_share"] > 0.25
        and p2pk["public_key_exposed"] is True
        and monotone
        and scenarios[-1]["exposure_share"] == round(weighted_btc / totals["total_btc"], 4)
    )

    print(
        f"categories: {len(categories)}  utxos: {totals['total_utxos']}  "
        f"btc: {totals['total_btc']:.1f}"
    )
    print(
        f"{'id':<9s} {'utxos':>5s} {'btc':>7s} {'value_share':>11s} {'utxo_share':>10s} "
        f"{'risk_ratio':>10s} {'risk':>5s}  pubkey_exposed"
    )
    for row in categories:
        print(
            f"{row['id']:<9s} {row['utxos']:>5d} {row['btc']:>7.1f} {row['value_share']:>11.4f} "
            f"{row['utxo_share']:>10.4f} {row['risk_ratio']:>10.4f} {row['script_risk']:>5.2f}  "
            f"{row['public_key_exposed']}"
        )
    print()
    print(
        f"{'scenario':<12s} {'qubits':>8s} {'hours':>5s} {'break_share':>11s} "
        f"{'exposed_btc':>11s} {'exposure_share':>14s}"
    )
    for row in scenarios:
        print(
            f"{row['name']:<12s} {row['qubits']:>8d} {row['hours']:>5d} {row['break_share']:>11.2f} "
            f"{row['exposed_btc']:>11.2f} {row['exposure_share']:>14.4f}"
        )
    print()
    print(f"weighted btc at full ECDSA break: {weighted_btc:.1f} of {totals['total_btc']:.1f}")
    print(f"p2pk risk ratio (value share / output share): {p2pk['risk_ratio']:.4f}")
    print(f"pass rule met: {passed}")
    print(
        "lesson: exposure is not spread evenly across the UTXO set. p2pk holds a large "
        "share of value in a tiny share of outputs, so its value share is several times "
        "its output share, and the scenario table ties exposure to a hypothetical "
        "qubit/time point rather than to a forecast."
    )

    write(
        "exposure.json",
        {
            "demo": "demo-115-bitcoin-quantum",
            "totals": totals,
            "weighted_btc_full_break": round(weighted_btc, 2),
            "categories": categories,
            "scenarios": scenarios,
            "passed": passed,
            "lesson": "Exposure is concentrated: p2pk holds a large value share in a small "
                      "output share, and scenario exposure depends on hypothetical key-break "
                      "shares rather than a forecast.",
        },
    )


if __name__ == "__main__":
    main()

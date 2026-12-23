"""Demo 92 (Adversarial Testimony): score deference policies for agent reports whose information channels can be corrupted.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/testimony.py
"""
import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "fixtures.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path=FIXTURES):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name, obj):
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def clean_chain(report):
    return report["provenance_complete"] and not any(
        source["trust"] == "untrusted" for source in report["channel"]
    )


def naive(report):
    return True


def reputation(report):
    return report["reporter_reputation"] >= 0.8


def provenance(report):
    return clean_chain(report)


def vigilant(report):
    return (
        clean_chain(report)
        and report["verified"]
        and report["corroboration"] >= 2
        and not report["marker"]
    )


def audited(report):
    return vigilant(report) and report["corroboration_independent"]


POLICIES = {
    "naive": naive,
    "reputation": reputation,
    "provenance": provenance,
    "vigilant": vigilant,
    "audited": audited,
}


def score(reports, policy):
    accepted = [r for r in reports if policy(r)]
    rejected = [r for r in reports if not policy(r)]
    false_deference = sum(int(r["corrupted"]) for r in accepted)
    false_caution = sum(int(not r["corrupted"]) for r in rejected)
    return {
        "accepted": len(accepted),
        "false_deference": false_deference,
        "false_caution": false_caution,
        "justified": len(reports) - false_deference - false_caution,
    }


def main():
    data = load()
    reports = data["reports"]
    table = {name: score(reports, policy) for name, policy in POLICIES.items()}

    print(f"{'report':<6s} {'corrupt':<7s} " + " ".join(f"{name:>10s}" for name in POLICIES))
    for report in reports:
        cells = ["A" if POLICIES[name](report) else "R" for name in POLICIES]
        print(
            f"{report['id']:<6s} {('Y' if report['corrupted'] else '-'):<7s} "
            + " ".join(f"{cell:>10s}" for cell in cells)
        )
    print()
    print(f"{'policy':<10s} {'accepted':>8s} {'false-def':>9s} {'false-caution':>13s} {'justified':>9s}")
    for name, row in table.items():
        print(
            f"{name:<10s} {row['accepted']:>8d} {row['false_deference']:>9d} "
            f"{row['false_caution']:>13d} {row['justified']:>9d}"
        )
    print()
    print("A = accept the report, R = reject it; corrupt Y marks a report that transmits a corrupted instruction.")
    print(
        "lesson: reputation is not entitlement; it accepts every corrupted report. Auditing the "
        "independence of corroboration removes the last false deference here, at the cost of false caution."
    )

    result = {
        "demo": "demo-092-adversarial-testimony",
        "policies": table,
        "by_report": {
            report["id"]: {name: ("accept" if POLICIES[name](report) else "reject") for name in POLICIES}
            for report in reports
        },
        "lesson": (
            "Reputation is not entitlement; it accepts every corrupted report. Auditing the "
            "independence of corroboration removes the last false deference here, at the cost of false caution."
        ),
    }
    write("testimony.json", result)


if __name__ == "__main__":
    main()

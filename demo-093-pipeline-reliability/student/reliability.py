"""Demo 93 (Pipeline Reliability): per-stage hazards, failure modes and design levers from synthetic agent execution traces.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/reliability.py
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


def stage_stats(data):
    tasks, stages = data["tasks"], data["stages"]
    rows = []
    survival = 1.0
    for index, stage in enumerate(stages):
        reached = sum(int(len(task["trace"]) > index) for task in tasks)
        failed = sum(
            int(len(task["trace"]) > index and not task["trace"][index]["ok"])
            for task in tasks
        )
        hazard = failed / reached if reached else 0.0
        survival *= 1.0 - hazard
        rows.append(
            {
                "stage": stage,
                "reached": reached,
                "failed": failed,
                "hazard": round(hazard, 3),
                "survival": round(survival, 3),
            }
        )
    return rows


def success(data):
    tasks, stages = data["tasks"], data["stages"]
    won = sum(
        int(len(task["trace"]) == len(stages) and all(step["ok"] for step in task["trace"]))
        for task in tasks
    )
    return {"successes": won, "tasks": len(tasks), "rate": round(won / len(tasks), 3)}


def failure_modes(data):
    counts = {mode: 0 for mode in data["failure_modes"]}
    for task in data["tasks"]:
        last = task["trace"][-1]
        if not last["ok"]:
            counts[last["mode"]] += 1
    return counts


def lever_success(data, lever, base_rate):
    index = data["stages"].index(lever["stage"])
    hazard = data["stages_stats"][index]["hazard"]
    return round(base_rate * (1.0 - hazard * lever["factor"]) / (1.0 - hazard), 3)


def combined_success(data, levers, base_rate):
    rate = base_rate
    for lever in levers:
        index = data["stages"].index(lever["stage"])
        hazard = data["stages_stats"][index]["hazard"]
        rate *= (1.0 - hazard * lever["factor"]) / (1.0 - hazard)
    return round(rate, 3)


def main():
    data = load()
    stats = stage_stats(data)
    data["stages_stats"] = stats
    base = success(data)
    modes = failure_modes(data)

    print(f"{'stage':<10s} {'reached':>7s} {'failed':>6s} {'hazard':>7s} {'survival':>8s}")
    for row in stats:
        print(
            f"{row['stage']:<10s} {row['reached']:>7d} {row['failed']:>6d} "
            f"{row['hazard']:>7.3f} {row['survival']:>8.3f}"
        )
    print()
    print(f"task success: {base['successes']}/{base['tasks']} = {base['rate']:.3f}")
    print("failure modes: " + ", ".join(f"{mode} {count}" for mode, count in modes.items()))
    print()

    table = {"baseline": {"success": base["rate"], "delta": 0.0}}
    for lever in data["levers"]:
        rate = lever_success(data, lever, base["rate"])
        table[lever["name"]] = {"success": rate, "delta": round(rate - base["rate"], 3)}
    naive = lever_success(
        data,
        {"stage": "retrieve", "factor": data["common_cause"]["naive_factor"]},
        base["rate"],
    )
    table["redundancy (naive)"] = {"success": naive, "delta": round(naive - base["rate"], 3)}
    all_rate = combined_success(data, data["levers"], base["rate"])
    table["all levers"] = {"success": all_rate, "delta": round(all_rate - base["rate"], 3)}

    print(f"{'scenario':<22s} {'success':>7s} {'delta':>7s}")
    for name, row in table.items():
        delta = "-" if name == "baseline" else f"{row['delta']:+.3f}"
        print(f"{name:<22s} {row['success']:>7.3f} {delta:>7s}")
    print()

    singles = {k: v for k, v in table.items() if k not in ("baseline", "all levers", "redundancy (naive)")}
    ranking = sorted(singles, key=lambda k: singles[k]["delta"], reverse=True)
    print("single-lever ranking: " + " > ".join(f"{name} (+{singles[name]['delta']:.3f})" for name in ranking))
    print(
        "lesson: small per-stage hazards compound; retries and verifier gates buy more than "
        "redundancy once a shared environment fault is counted."
    )

    result = {
        "demo": "demo-093-pipeline-reliability",
        "stages": stats,
        "success": base,
        "failure_modes": modes,
        "levers": table,
        "common_cause": data["common_cause"],
        "ranking": ranking,
        "lesson": (
            "Small per-stage hazards compound; retries and verifier gates buy more than "
            "redundancy once a shared environment fault is counted."
        ),
    }
    write("reliability.json", result)


if __name__ == "__main__":
    main()

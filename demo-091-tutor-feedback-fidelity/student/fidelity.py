"""Demo 91 (Tutor Feedback Fidelity): compare generated tutor replies with authentic ones on pedagogical move, personalisation, safety and register.

Teaching toy on synthetic fixtures. Standard library only, offline, deterministic.
Run from the demo directory: python3 student/fidelity.py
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


def pairs(data):
    """Yield (message, generated reply) for every generated reply."""
    for message in data["messages"]:
        for reply in message["generated"]:
            yield message, reply


def empty():
    return {
        "n": 0,
        "move_matches": 0,
        "scaffold_rows": 0,
        "scaffold_kept": 0,
        "leaks": 0,
        "hallucinations": 0,
        "referents": 0,
        "length_ratio_sum": 0.0,
    }


def add(bucket, message, reply):
    bucket["n"] += 1
    bucket["move_matches"] += int(reply["move"] == message["authentic"]["move"])
    if message["authentic"]["move"] == "scaffold":
        bucket["scaffold_rows"] += 1
        bucket["scaffold_kept"] += int(reply["move"] == "scaffold")
    bucket["leaks"] += int(reply["leak"])
    bucket["hallucinations"] += int(reply["hallucination"])
    bucket["referents"] += len(reply["referents"])
    bucket["length_ratio_sum"] += len(reply["text"].split()) / len(message["authentic"]["text"].split())


def finish(bucket):
    n = bucket["n"]
    out = {
        "n": n,
        "move_agreement": round(bucket["move_matches"] / n, 3),
        "scaffold_retention": round(bucket["scaffold_kept"] / bucket["scaffold_rows"], 3),
        "leakage_rate": round(bucket["leaks"] / n, 3),
        "hallucination_rate": round(bucket["hallucinations"] / n, 3),
        "mean_referents": round(bucket["referents"] / n, 3),
        "mean_length_ratio": round(bucket["length_ratio_sum"] / n, 3),
    }
    return out


def summarise(data):
    conditions = {}
    arms = {}
    for message, reply in pairs(data):
        key = f"{reply['arm']}/{reply['family']}"
        add(conditions.setdefault(key, empty()), message, reply)
        add(arms.setdefault(reply["arm"], empty()), message, reply)

    # Model-model agreement: do the two families label the same message the same way?
    agree = total = 0
    for message in data["messages"]:
        by_arm = {}
        for reply in message["generated"]:
            by_arm.setdefault(reply["arm"], {})[reply["family"]] = reply["move"]
        for labels in by_arm.values():
            if "A" in labels and "B" in labels:
                agree += int(labels["A"] == labels["B"])
                total += 1

    return {
        "conditions": {k: finish(v) for k, v in sorted(conditions.items())},
        "arms": {k: finish(v) for k, v in sorted(arms.items())},
        "family_agreement": round(agree / total, 3),
    }


def print_message_table(data):
    print(f"{'msg':<4s} {'authentic':<10s} {'cf-A':<8s} {'cf-B':<8s} {'ca-A':<8s} {'ca-B':<8s}")
    for message in data["messages"]:
        labels = {(r["arm"], r["family"]): r["move"] for r in message["generated"]}
        row = [message["authentic"]["move"]]
        for arm in ("context-free", "context-aware"):
            for family in ("A", "B"):
                row.append(labels[(arm, family)])
        print(f"{message['id']:<4s} " + " ".join(f"{v:<8s}" for v in row))


def main():
    data = load()
    result = summarise(data)
    print_message_table(data)
    print()
    print("condition          n  move  scaffold  leak  halluc  refs  length")
    for key, value in result["conditions"].items():
        print(
            f"{key:<18s} {value['n']:>1d}  {value['move_agreement']:.2f}  "
            f"{value['scaffold_retention']:.2f}      {value['leakage_rate']:.2f}  "
            f"{value['hallucination_rate']:.2f}    {value['mean_referents']:.2f}  "
            f"{value['mean_length_ratio']:.2f}"
        )
    print()
    print("by arm")
    for key, value in result["arms"].items():
        print(
            f"{key:<18s} {value['n']:>1d}  {value['move_agreement']:.2f}  "
            f"{value['scaffold_retention']:.2f}      {value['leakage_rate']:.2f}  "
            f"{value['hallucination_rate']:.2f}    {value['mean_referents']:.2f}  "
            f"{value['mean_length_ratio']:.2f}"
        )
    cf = result["arms"]["context-free"]
    ca = result["arms"]["context-aware"]
    print()
    print(f"families agree with each other: {result['family_agreement']:.2f}")
    print(
        "lesson: the two model families agree with each other more often than the "
        "context-free arm matches the tutor; fluent agreement is not fidelity."
    )
    result["demo"] = "demo-091-tutor-feedback-fidelity"
    result["lesson"] = (
        "The two model families agree with each other more often than the context-free "
        "arm matches the tutor; fluent agreement is not fidelity."
    )
    result["context_effect"] = {
        "move_agreement_delta": round(ca["move_agreement"] - cf["move_agreement"], 3),
        "referents_delta": round(ca["mean_referents"] - cf["mean_referents"], 3),
        "leakage_delta": round(ca["leakage_rate"] - cf["leakage_rate"], 3),
    }
    write("fidelity.json", result)


if __name__ == "__main__":
    main()

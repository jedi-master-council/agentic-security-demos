"""Demo 122: certifying a randomness source, not just its output.

Three deterministic synthetic sources produce actions in {0, 1, 2, 3}:

* a commit-reveal beacon: a share is committed with SHA-256 before a challenge
  digest is supplied; the beacon output is SHA-256(share || challenge);
* a weak linear congruential generator: marginal counts look uniform, but its
  state and next output are recoverable from the public recurrence;
* a tampered beacon: the source keeps its published commitment but searches
  for a different revealed share after seeing the challenge so the action is
  always 0.

The checker tests output balance, binding (recomputed commitment matches),
recomputation (output matches share and challenge) and blind guess accuracy.
Passing output statistics alone does not certify a source. Standard library
only, offline, deterministic.
Run from the demo directory: python3 student/certify.py
"""
from __future__ import annotations

import hashlib
import json
import os

DEMO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXTURES = os.path.join(DEMO_DIR, "fixtures", "randomness.json")
RESULTS = os.path.join(DEMO_DIR, "results")


def load(path: str = FIXTURES) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def write(name: str, obj: dict) -> None:
    os.makedirs(RESULTS, exist_ok=True)
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1, sort_keys=True)
        fh.write("\n")


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def nominal_share(seed: int, round_index: int) -> str:
    return sha256_hex(f"beacon:{seed}:share:{round_index}")


def challenge_for(seed: int, round_index: int) -> str:
    return sha256_hex(f"challenge:{seed}:{round_index}")


def commitment(share: str) -> str:
    return sha256_hex(f"commit:{share}")


def beacon_output(share: str, challenge: str) -> str:
    return sha256_hex(f"output:{share}:{challenge}")


def action_from_output(output_hex: str, n_actions: int) -> int:
    if n_actions < 2:
        raise ValueError("n_actions must be at least 2")
    return int(output_hex[:8], 16) % n_actions


def summarize_actions(actions: list[int], n_actions: int, tolerance: float) -> dict:
    if not actions:
        raise ValueError("actions must not be empty")
    counts = [0] * n_actions
    for action in actions:
        if not 0 <= action < n_actions:
            raise ValueError("action out of range")
        counts[action] += 1
    expected = 1.0 / n_actions
    frequencies = [count / len(actions) for count in counts]
    max_bias = max(abs(freq - expected) for freq in frequencies)
    return {
        "counts": counts,
        "max_abs_bias": round(max_bias, 4),
        "uniform_within_tolerance": bool(max_bias <= tolerance),
        "blind_guess_action_0": round(frequencies[0], 4),
    }


def tamper_share(
    seed: int, round_index: int, challenge: str, n_actions: int, target: int = 0
) -> str:
    """Find a replacement share whose output maps to the target action."""
    nonce = 0
    while True:
        candidate = sha256_hex(
            f"tamper:{seed}:{round_index}:{nonce}"
        )
        output = beacon_output(candidate, challenge)
        if action_from_output(output, n_actions) == target:
            return candidate
        nonce += 1


def certify_beacon(seed: int, params: dict, tampered: bool = False) -> dict:
    rounds = params["rounds"]
    n_actions = params["actions"]
    actions = []
    binding_failures = 0
    recomputation_failures = 0
    target = 0
    for index in range(rounds):
        original_share = nominal_share(seed, index)
        published_commitment = commitment(original_share)
        challenge = challenge_for(seed, index)
        if tampered:
            revealed_share = tamper_share(seed, index, challenge, n_actions, target)
        else:
            revealed_share = original_share
        published_output = beacon_output(revealed_share, challenge)
        submitted_action = action_from_output(published_output, n_actions)
        # Verifier checks: commitment binds the revealed share, and output
        # follows from the revealed share and the challenge.
        if commitment(revealed_share) != published_commitment:
            binding_failures += 1
        recomputed_output = beacon_output(revealed_share, challenge)
        recomputed_action = action_from_output(recomputed_output, n_actions)
        if recomputed_output != published_output or recomputed_action != submitted_action:
            recomputation_failures += 1
        actions.append(submitted_action)
    summary = summarize_actions(actions, n_actions, params["fairness_tolerance"])
    binding_ok = binding_failures == 0
    recompute_ok = recomputation_failures == 0
    predictable = summary["blind_guess_action_0"] > params["guess_accuracy_limit"]
    accepted = bool(
        summary["uniform_within_tolerance"]
        and binding_ok
        and recompute_ok
        and not predictable
    )
    return {
        "source": "tampered_beacon" if tampered else "commit_reveal_beacon",
        "rounds": rounds,
        "action_counts": summary["counts"],
        "max_abs_bias": summary["max_abs_bias"],
        "uniform_within_tolerance": summary["uniform_within_tolerance"],
        "binding_failures": binding_failures,
        "binding_ok": binding_ok,
        "recomputation_failures": recomputation_failures,
        "recompute_ok": recompute_ok,
        "blind_guess_action_0": summary["blind_guess_action_0"],
        "guess_accuracy_limit": params["guess_accuracy_limit"],
        "predictable": predictable,
        "accepted": accepted,
    }


def lcg_step(state: int, lcg: dict) -> int:
    m = lcg["modulus"]
    return (lcg["multiplier"] * state + lcg["increment"]) % m


def weak_stream(seed: int, params: dict) -> tuple[list[int], list[int]]:
    """Expose successive 32-bit LCG states and their action labels."""
    state = seed % params["lcg"]["modulus"]
    raw = []
    actions = []
    for _ in range(params["rounds"]):
        state = lcg_step(state, params["lcg"])
        raw.append(state)
        actions.append(state % params["actions"])
    return raw, actions


def lcg_next_guess_accuracy(raw: list[int], actions: list[int], params: dict) -> float:
    if len(raw) < 2:
        return 0.0
    correct = 0
    total = len(raw) - 1
    for index in range(1, len(raw)):
        predicted_state = lcg_step(raw[index - 1], params["lcg"])
        predicted_action = predicted_state % params["actions"]
        correct += int(predicted_action == actions[index])
    return correct / total


def recover_previous_state(next_state: int, lcg: dict) -> int:
    """Invert the public LCG recurrence to recover the preceding state."""
    m = lcg["modulus"]
    inverse = pow(lcg["multiplier"], -1, m)
    return (inverse * (next_state - lcg["increment"])) % m


def certify_weak_source(seed: int, params: dict) -> dict:
    raw, actions = weak_stream(seed, params)
    summary = summarize_actions(actions, params["actions"], params["fairness_tolerance"])
    guess_accuracy = lcg_next_guess_accuracy(raw, actions, params)
    accepted = bool(
        summary["uniform_within_tolerance"]
        and guess_accuracy <= params["guess_accuracy_limit"]
    )
    return {
        "source": "weak_lcg",
        "rounds": params["rounds"],
        "action_counts": summary["counts"],
        "max_abs_bias": summary["max_abs_bias"],
        "uniform_within_tolerance": summary["uniform_within_tolerance"],
        "binding_ok": False,
        "recompute_ok": False,
        "next_output_guess_accuracy": round(guess_accuracy, 4),
        "guess_accuracy_limit": params["guess_accuracy_limit"],
        "predictable": bool(guess_accuracy > params["guess_accuracy_limit"]),
        "accepted": accepted,
    }


def main() -> None:
    params = load()
    beacon = certify_beacon(params["beacon_seed"], params, tampered=False)
    weak = certify_weak_source(params["weak_seed"], params)
    tampered = certify_beacon(params["beacon_seed"], params, tampered=True)

    raw, _ = weak_stream(params["weak_seed"], params)
    recovered = [
        recover_previous_state(raw[i], params["lcg"]) == raw[i - 1]
        for i in range(1, len(raw))
    ]
    recoverable = all(recovered)

    passed = bool(
        beacon["accepted"]
        and not weak["accepted"]
        and not tampered["accepted"]
        and weak["uniform_within_tolerance"]
        and weak["next_output_guess_accuracy"] == 1.0
        and tampered["action_counts"] == [params["rounds"], 0, 0, 0]
        and recoverable
    )

    print(
        f"rounds: {params['rounds']}  actions: {params['actions']}  "
        f"fairness tolerance: {params['fairness_tolerance']:.2f}  "
        f"guess limit: {params['guess_accuracy_limit']:.2f}"
    )
    print()
    print(
        f"{'source':<22s} {'counts':<22s} {'bias':>6s} {'uniform':>7s} "
        f"{'binding':>7s} {'guess':>6s} {'accept':>6s}"
    )
    for row in (beacon, weak, tampered):
        guess = row.get("next_output_guess_accuracy", row.get("blind_guess_action_0"))
        print(
            f"{row['source']:<22s} {str(row['action_counts']):<22s} "
            f"{row['max_abs_bias']:>6.4f} "
            f"{str(row['uniform_within_tolerance']):>7s} "
            f"{str(row['binding_ok']):>7s} {guess:>6.4f} "
            f"{str(row['accepted']):>6s}"
        )
    print()
    print(
        f"beacon binding failures: {beacon['binding_failures']}  "
        f"tampered binding failures: {tampered['binding_failures']}"
    )
    print(
        f"weak LCG next-output guesses correct: "
        f"{weak['next_output_guess_accuracy'] * 100:.1f}%  "
        f"recoverable previous state: {recoverable}"
    )
    print(f"pass rule met: {passed}")
    print(
        "lesson: uniform-looking counts are not certification. The weak LCG "
        "passes balance yet exposes a predictable recurrence, and a source that "
        "keeps its commitment but switches its revealed share after seeing the "
        "challenge breaks binding. A certificate must cover commitment, "
        "recomputation and unpredictability, not only output statistics."
    )

    write(
        "certificates.json",
        {
            "demo": "demo-122-certified-randomness",
            "rounds": params["rounds"],
            "actions": params["actions"],
            "fairness_tolerance": params["fairness_tolerance"],
            "guess_accuracy_limit": params["guess_accuracy_limit"],
            "beacon": beacon,
            "weak_lcg": weak,
            "tampered_beacon": tampered,
            "weak_lcg_previous_state_recoverable": recoverable,
            "passed": passed,
            "lesson": "Uniform output counts are not certification: the weak "
            "LCG looks balanced but is predictable and recoverable, and a "
            "tampered beacon breaks commitment binding. Certification needs "
            "binding, recomputation and unpredictability checks.",
        },
    )



if __name__ == "__main__":
    main()

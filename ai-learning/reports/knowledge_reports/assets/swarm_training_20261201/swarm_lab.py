"""Executable teaching examples; no model calls, training or GPU benchmark."""

import argparse
import json
import math
from pathlib import Path


def reward(correct, tokens):
    return int(correct) * (1 - 0.25 * min(1, tokens / 36864))


def wilson(successes, n, z=1.959963984540054):
    p = successes / n
    denominator = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denominator
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denominator
    return [center - half, center + half]


def calculate():
    owners = {"a": 5, "b": 26, "c": 5, "d": 78}
    messages = [("a", 5), ("b", 26), ("c", 5), ("d", 78), ("a", 5)]
    owned = dict(messages)
    target = sorted(owners.values())
    correct = sorted(owned.values())
    incorrect = sorted(set(v for _, v in messages))
    assert correct == target and incorrect != target
    individual = [True, False, False, False]
    return {
        "aggregation": {
            "target": target,
            "owner_keyed_result": correct,
            "value_deduplicated_result": incorrect,
            "message_events": len(messages),
            "owners": len(owned),
        },
        "team_success": any(individual),
        "correct_agent_fraction": sum(individual) / 4,
        "reward_half_budget": reward(True, 18432),
        "reward_failed_short": reward(False, 1),
        "reward_full_budget": reward(True, 36864),
        "heldout_wilson_26_of_32": wilson(26, 32),
        "training_token_reduction": 1 - 8026.0 / 12826.9,
        "best_of_8_independent_homogeneous_p0656": 1 - (1 - 0.0656) ** 8,
        "best_of_8_heterogeneous_same_mean_p0_or01312": 0.5 * (1 - (1 - 0.1312) ** 8),
        "retry_token_ratio": 12826.9 * 8 / 8026.0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("results.json"),
        help="Result JSON; defaults to results.json beside this script.",
    )
    args = parser.parse_args()
    encoded = json.dumps(calculate(), indent=2) + "\n"
    args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()

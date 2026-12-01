"""Teaching arithmetic for verification budgets; not a vLLM or GPU benchmark."""

import argparse
import json
from pathlib import Path


def expected_tokens(k, acceptance):
    # A chain stops at its first rejection; one target token remains.
    return 1 + sum(acceptance**i for i in range(1, k + 1))


def score(k, acceptance, marginal_cost):
    cost = 1 + 0.08 + marginal_cost * k
    return {
        "k": k,
        "expected_tokens": round(expected_tokens(k, acceptance), 4),
        "normalized_cost": round(cost, 4),
        "normalized_goodput": round(expected_tokens(k, acceptance) / cost, 4),
    }


def calculate():
    ring = 1048576 * 4
    index = 2 * (1048576 // 4) * 8 * 8
    return {
        "assumptions": {
            "acceptance": 0.8,
            "draft_fixed_cost": 0.08,
            "target_base_cost": 1,
            "independent_equal_acceptance": True,
        },
        "low_verification_cost": [score(k, 0.8, 0.05) for k in [1, 2, 4, 8]],
        "high_verification_cost": [score(k, 0.8, 0.45) for k in [1, 2, 4, 8]],
        "memory_bytes": {
            "ring": ring,
            "index": index,
            "corpus_and_index": ring + index,
            "request_history_256x32k": 256 * 32768 * 4,
        },
        "blog_ratio_checks": {
            "7b_c64_default_over_old_arctic": 390.8 / 719.4,
            "7b_c64_adaptive_over_old_arctic": 806.8 / 719.4,
            "1p5b_c256_adaptive_over_listed_no_spec": 5104 / 4181,
        },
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

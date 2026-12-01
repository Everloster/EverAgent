"""Illustrative state verifier and paired counts, not NVIDIA's implementation."""
import argparse
import json
from pathlib import Path


def verify(records, expected):
    return len(records) == 1 and all(records[0].get(k) == v for k, v in expected.items())


def run():
    expected = {"customer_id": "example-1", "contact": "contact@example.test", "issue": "access", "priority": "Urgent", "subject": "Follow-up"}
    wrong = dict(expected, priority="Normal")
    assert not verify([wrong], expected)
    assert verify([expected], expected)
    assert not verify([expected, expected], expected)
    # Counts reconstruct the published paired summary; no rollouts are reproduced.
    both, improved, regressed, neither = 10, 7, 0, 3
    n = both + improved + regressed + neither
    model_width, browser_width, model_x = 800, 1600, 200
    return {
        "synthetic_verifier": {"wrong_priority": verify([wrong], expected), "exact_record": verify([expected], expected), "duplicate_write": verify([expected, expected], expected)},
        "published_counts_reconstruction": {"n": n, "both_success": both, "improved": improved, "regressed": regressed, "both_failed": neither, "baseline": (both + regressed) / n, "tuned": (both + improved) / n, "percentage_point_gain": 100 * (improved - regressed) / n},
        "coordinate_example": {"model_view_width": model_width, "browser_width": browser_width, "model_x": model_x, "mapped_browser_x": model_x * browser_width / model_width},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("browser-reward-lab-results.json"))
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))

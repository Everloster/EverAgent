"""Synthetic detector metrics; no AutoFA installation or model calls."""
import argparse
import json
from pathlib import Path


def ppv(recall, fpr, prevalence):
    return recall * prevalence / (recall * prevalence + fpr * (1 - prevalence))


def run():
    # Only 4 of 20 fully reviewed matches confirm the claim and failure contribution.
    a, b, c, d = 18, 2, 12, 68
    recall, fpr = a / (a + c), b / (b + d)
    detector_a, detector_b = [1, 2, 3], [3, 4]
    result = {
        "synthetic_contingency": {"flagged_failed": a, "flagged_passed": b, "unflagged_failed": c, "unflagged_passed": d},
        "raw_precision": a / (a + b),
        "coverage": recall,
        "normalized_precision_at_0_3": ppv(recall, fpr, 0.3),
        "adherence_if_all_20_reviewed": 4 / 20,
        "same_detector_different_failure_prevalence": {str(p): ppv(recall, fpr, p) for p in (0.1, 0.3, 0.8)},
        "overlap": {"detector_a_failed_ids": detector_a, "detector_b_failed_ids": detector_b, "sum_matches": len(detector_a) + len(detector_b), "unique_failed_matches": len(set(detector_a) | set(detector_b))},
    }
    assert result["raw_precision"] == 0.9
    assert result["coverage"] == 0.6
    assert abs(result["normalized_precision_at_0_3"] - 0.9) < 1e-12
    assert result["overlap"]["unique_failed_matches"] < result["overlap"]["sum_matches"]
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("autofa-lab-results.json"))
    args = parser.parse_args()
    result = run()
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result))

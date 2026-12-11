#!/usr/bin/env python3
"""Recompute the report's illustrative examples with Python's standard library.

Run from any directory: python3 /path/to/metric_examples.py
All examples use natural logarithms. They are mathematical demonstrations,
not measurements of OpenAI models or estimates of their capabilities or risk.
The adjacent JSON contains a subset of the public article's chart fields.
"""

import json
import math
from pathlib import Path


def examples():
    conversions = [
        {
            "log_loss_nats": loss,
            "perplexity": math.exp(loss),
            "geometric_mean_observed_token_probability": math.exp(-loss),
            "ideal_bits_per_token": loss / math.log(2),
        }
        for loss in (0.99, 0.91, 0.80, 0.76, 0.70, 0.68)
    ]
    sequence_probability = 0.25
    tokenizations = [
        {
            "token_count": count,
            "sequence_probability": sequence_probability,
            "mean_loss_nats": -math.log(sequence_probability) / count,
            "perplexity": sequence_probability ** (-1 / count),
            "ideal_sequence_bits": -math.log2(sequence_probability),
        }
        for count in (1, 2)
    ]
    mixture = [
        {
            "model": name,
            "common_loss": common,
            "critical_loss": critical,
            "common_weight": 0.99,
            "critical_weight": 0.01,
            "mean_loss": 0.99 * common + 0.01 * critical,
        }
        for name, common, critical in (
            ("A", 0.50, 1.50),
            ("B", 0.45, 2.00),
            ("C", 0.49, 1.49),
            ("D", 0.50, 0.50),
        )
    ]
    exact_match = [
        {
            "per_step_success": probability,
            "all_20_steps_correct": probability**20,
            "all_100_steps_correct": probability**100,
        }
        for probability in (0.90, 0.95, 0.97, 0.99)
    ]
    entropy_floors = [
        {
            "hypothetical_entropy_nats": floor,
            "old_loss": 0.76,
            "new_loss": 0.69,
            "old_excess_loss": 0.76 - floor,
            "new_excess_loss": 0.69 - floor,
            "relative_excess_loss_reduction": (0.76 - 0.69) / (0.76 - floor),
        }
        for floor in (0.60, 0.68)
    ]
    argmax = [
        {
            "correct_option_probability": probability,
            "wrong_option_probability": 1 - probability,
            "loss_nats": -math.log(probability),
            "argmax_score": int(probability > 0.5),
        }
        for probability in (0.49, 0.51)
    ]
    chart = json.loads(Path(__file__).with_name("official_chart_points.json").read_text())
    return {
        "scope": "Illustrative mathematics; no model inference or safety evaluation",
        "loss_conversions_assuming_natural_log": conversions,
        "same_sequence_probability_different_token_counts": tokenizations,
        "token_weighted_domain_mixtures": mixture,
        "independent_step_exact_match": exact_match,
        "hypothetical_entropy_floors": entropy_floors,
        "two_option_argmax_discontinuity": argmax,
        "public_chart": chart,
    }


if __name__ == "__main__":
    print(json.dumps(examples(), ensure_ascii=False, indent=2, allow_nan=False))

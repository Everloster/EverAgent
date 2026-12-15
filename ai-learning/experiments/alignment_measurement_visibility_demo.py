"""独立 Bernoulli 采样的教学计算；不代表任何真实模型或监测系统。"""

import math


def probability_of_no_observation(samples: int, event_rate: float) -> float:
    return math.exp(samples * math.log1p(-event_rate))


def zero_event_upper_bound(samples: int, confidence: float = 0.95) -> float:
    return -math.expm1(math.log1p(-confidence) / samples)


if __name__ == "__main__":
    for samples in (1_000, 100_000, 1_000_000):
        print(
            f"n={samples}, p=0.00001: "
            f"P(no event)={probability_of_no_observation(samples, 0.00001):.8f}, "
            f"95% zero-event upper bound={zero_event_upper_bound(samples):.8f}"
        )

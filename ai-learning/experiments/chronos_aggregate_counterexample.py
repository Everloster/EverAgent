"""教学反例与公布成本复算；不调用 Chronos 或任何预测 API。"""

from fractions import Fraction
import json


def discrete_quantile(values, q):
    ordered = sorted(values)
    for index, value in enumerate(ordered, 1):
        if Fraction(index, len(ordered)) >= q:
            return value
    return ordered[-1]


# 一周恰售一件；出售日均匀落在七天中的一天，列举全部等概率轨迹。
paths = [[int(day == sale_day) for day in range(7)] for sale_day in range(7)]
daily_medians = [discrete_quantile([p[d] for p in paths], Fraction(1, 2)) for d in range(7)]
weekly_median = discrete_quantile([sum(p) for p in paths], Fraction(1, 2))
expected_weekly = sum(Fraction(sum(p), len(paths)) for p in paths)
assert sum(daily_medians) == 0 and weekly_median == 1 and expected_weekly == 1
cost_reduction = 1 - Fraction(27, 1120)
print(json.dumps({
    "scenario": "synthetic equiprobable one-sale-per-week paths",
    "sum_daily_medians": sum(daily_medians),
    "median_weekly_total": weekly_median,
    "expected_weekly_total": float(expected_weekly),
    "published_cost_reduction_percent": round(float(cost_reduction * 100), 4),
    "published_cost_ratio": round(float(Fraction(1120, 27)), 4),
}, ensure_ascii=False, indent=2))

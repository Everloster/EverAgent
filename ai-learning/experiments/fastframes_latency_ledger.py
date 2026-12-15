"""复算论文公布的组件耗时；不是 GPU 实测或 FastFrames 复现。"""

import json

baseline = {"denoising": 2 * 41.6, "kv_update": 41.6, "pixel_decoder": 147.0}
optimized = {"denoising": 2 * 16.4, "kv_update": 2.0, "pixel_decoder": 1.0}
old, new = sum(baseline.values()), sum(optimized.values())
assert abs(old - 271.8) < 1e-8 and abs(new - 35.8) < 1e-8
print(json.dumps({
    "scope": "published rounded component arithmetic, not GPU measurement",
    "baseline_ms": old,
    "optimized_ms": new,
    "combined_speedup": round(old / new, 4),
    "denoising_share_percent": round(100 * baseline["denoising"] / old, 4),
    "upper_bound_if_denoising_free": round(old / (old - baseline["denoising"]), 4),
    "responses_per_second_at_36ms": round(1000 / 36, 4),
    "responses_per_second_at_45ms": round(1000 / 45, 4),
}, indent=2))

"""公布 KV 搬运与 A/B 数字的算术；不运行 ATOMesh 或 GPU 模型。"""

import json
from math import ceil

rows = 8192 * 20
payload_bytes = rows * 576
large_writes = ceil(payload_bytes / (8 * 1024 * 1024))
assert rows == 163840 and payload_bytes == 90 * 1024 * 1024 and large_writes == 12
print(json.dumps({
    "scope": "published-value arithmetic; contiguous packing is a teaching model",
    "per_token_layer_writes": rows,
    "packed_payload_MiB": payload_bytes / 1024**2,
    "writes_at_8MiB": large_writes,
    "c32_TTFT_reduction_percent": round((1 - 1055.77 / 1201.39) * 100, 4),
    "c48_TTFT_reduction_percent": round((1 - 1516.16 / 2270.60) * 100, 4),
    "c64_failure_percent": round(44 / (7422 + 44) * 100, 4),
    "c96_to_c112_throughput_reduction_percent": round((1 - 39.1 / 42.1) * 100, 4),
}, indent=2))

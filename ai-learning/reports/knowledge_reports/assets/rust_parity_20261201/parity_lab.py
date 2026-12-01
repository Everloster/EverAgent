"""Synthetic parity examples; no requests, models or production data are used."""
import argparse
import json
from pathlib import Path


def fingerprint(old, new):
    old, new = old.encode(), new.encode()
    if old == new:
        return None
    first = next((i for i, (a, b) in enumerate(zip(old, new)) if a != b), min(len(old), len(new)))
    return {"first_diff_byte": first, "old_bytes": len(old), "new_bytes": len(new)}


def run():
    obj = {"text": "🙂"}
    old = json.dumps(obj, ensure_ascii=True)
    new = json.dumps(obj, ensure_ascii=False)
    assert json.loads(old) == json.loads(new)
    old_prompt = "ABCD"
    two_bugs = "XBYD"
    after_first_fix = "ABYD"
    old_reply, new_reply = "answer-a", "answer-b"
    chunks = ["answer", "-a"]
    old_stream = ""
    for chunk in chunks:
        old_stream += chunk
    new_stream = "".join(chunks)
    before = {"affected_feature_requests": 100, "diffs": 10, "all_requests": 1000}
    after = {"affected_feature_requests": 10, "diffs": 1, "all_requests": 1000}
    for traffic in (before, after):
        traffic["feature_rate"] = traffic["diffs"] / traffic["affected_feature_requests"]
        traffic["overall_rate"] = traffic["diffs"] / traffic["all_requests"]
    results = {
        "json": {"same_parsed_object": json.loads(old) == json.loads(new), "same_prompt_bytes": old.encode() == new.encode(), "fingerprint": fingerprint(old, new)},
        "independent_model_samples": {"old_reply": old_reply, "new_reply": new_reply, "match": old_reply == new_reply},
        "same_model_reply_replayed": {"old_stream": old_stream, "new_stream": new_stream, "match": old_stream == new_stream},
        "masked_diff": {"before": fingerprint(old_prompt, two_bugs), "after_fixing_first": fingerprint(old_prompt, after_first_fix)},
        "traffic_mix": {
            "before": before,
            "after": after,
        },
    }
    assert results["masked_diff"]["before"]["first_diff_byte"] == 0
    assert results["masked_diff"]["after_fixing_first"]["first_diff_byte"] == 2
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("parity-lab-results.json"))
    args = parser.parse_args()
    results = run()
    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(results, ensure_ascii=False))

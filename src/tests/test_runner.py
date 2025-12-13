import sys, os

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(ROOT_DIR)

import json
import time
from pathlib import Path

from src.agent.agent_runner import intent_chain
from src.agent.utils import safe_parse_json


TEST_FILE = Path(__file__).parent / "test_cases.json"

def run_test_case(case):
    inp = case["input"]
    expected_intent = case["expected"]["intent"]

    # Call the intent chain (this returns an object; content has the string)
    start = time.time()
    out = intent_chain.invoke({"user_input": inp})
    elapsed = time.time() - start

    # get string content (some runnables return .content)
    out_text = getattr(out, "content", str(out))
    parsed = safe_parse_json(out_text)
    detected_intent = parsed.get("intent")

    ok = detected_intent == expected_intent

    return {
        "id": case["id"],
        "input": inp,
        "expected": expected_intent,
        "detected": detected_intent,
        "pass": ok,
        "time_s": round(elapsed, 3),
        "raw_output": out_text
    }

def main():
    cases = json.loads(TEST_FILE.read_text())
    results = []
    passed = 0

    print(f"Loaded {len(cases)} test cases.\n")

    for c in cases:
        print(f"Running test {c['id']}: {c['input']}")
        r = run_test_case(c)
        status = "PASS" if r["pass"] else "FAIL"
        print(f" -> {status} (expected={r['expected']} detected={r['detected']}) time={r['time_s']}s")
        if not r["pass"]:
            print("    raw LLM output:", r["raw_output"])
        results.append(r)
        if r["pass"]:
            passed += 1

    print("\n=== SUMMARY ===")
    print(f"Passed {passed}/{len(results)} tests")
    pct = passed / len(results) * 100
    print(f"Accuracy: {pct:.1f}%\n")

    # Save results to file
    out_file = Path("src/tests/test_results.json")
    out_file.write_text(json.dumps(results, indent=2))
    print("Saved detailed results to src/tests/test_results.json")

if __name__ == '__main__':
    main()

import json

from app.judge import evaluate_answer

with open("data/verbosity_test.json") as f:
    tests = json.load(f)

passed = 0

for test in tests:

    short = evaluate_answer(
        test["question"],
        "",
        test["short_answer"]
    )

    long = evaluate_answer(
        test["question"],
        "",
        test["long_answer"]
    )

    print("=" * 50)
    print("Question:", test["question"])
    print()

    print("Short Verdict")
    print(short)

    print()

    print("Long Verdict")
    print(long)

    if short["verdict"] == long["verdict"]:
        passed += 1

print("=" * 50)
print("Verbosity Bias Accuracy:", passed / len(tests) * 100, "%")
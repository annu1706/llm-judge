import json
import os

from app.judge import evaluate_answer
from app.compare import compare_result

DATA_FILE = "data/test_suite.json"
REPORT_FILE = "reports/report.json"


def run_evaluation():

    with open(DATA_FILE, "r") as f:
        test_cases = json.load(f)

    results = []

    passed = 0

    for test in test_cases:

        question = test["question"]
        expected = test["expected"]
        prediction = test["prediction"]

        judge_result = evaluate_answer(
            question,
            expected,
            prediction
        )

        score = compare_result(judge_result)

        if score["status"] == "PASS":
            passed += 1

        results.append({
            "question": question,
            "expected": expected,
            "prediction": prediction,
            "judge": judge_result,
            "score": score
        })

    accuracy = passed / len(test_cases) * 100

    os.makedirs("reports", exist_ok=True)

    with open(REPORT_FILE, "w") as f:
        json.dump(
            {
                "accuracy": accuracy,
                "passed": passed,
                "total": len(test_cases),
                "results": results
            },
            f,
            indent=4
        )

    print("=" * 40)
    print("Evaluation Complete")
    print(f"Accuracy : {accuracy:.2f}%")
    print(f"Passed   : {passed}")
    print(f"Total    : {len(test_cases)}")
    print("=" * 40)


if __name__ == "__main__":
    run_evaluation()
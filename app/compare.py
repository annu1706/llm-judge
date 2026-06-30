def compare_result(result):
    verdict = result.get("verdict", "").upper()

    if verdict == "PASS":
        return {
            "score": 1,
            "status": "PASS"
        }

    return {
        "score": 0,
        "status": "FAIL"
    }


if __name__ == "__main__":
    sample = {
        "verdict": "PASS",
        "reason": "Correct answer"
    }

    print(compare_result(sample))
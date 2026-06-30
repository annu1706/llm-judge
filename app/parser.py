import json


def parse_response(response):
    """
    Parse LLM response into a Python dictionary.
    """

    if isinstance(response, dict):
        return response

    if response is None:
        return {
            "verdict": "FAIL",
            "reason": "Empty response"
        }

    try:
        return json.loads(response)
    except Exception:
        return {
            "verdict": "FAIL",
            "reason": str(response)
        }


if __name__ == "__main__":
    sample = '{"verdict":"PASS","reason":"Correct"}'

    print(parse_response(sample))
import json

from langchain_groq import ChatGroq

from app.config import (
    GROQ_API_KEY,
    GROQ_MODEL,
    TEMPERATURE,
    MAX_TOKENS,
)

from app.prompts import JUDGE_PROMPT


llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model=GROQ_MODEL,
    temperature=TEMPERATURE,
    max_tokens=MAX_TOKENS,
)


def evaluate_answer(question, expected, prediction):
    prompt = JUDGE_PROMPT.format_messages(
        question=question,
        expected=expected,
        prediction=prediction,
    )

    response = llm.invoke(prompt)

    content = response.content

    if isinstance(content, list):
        content = "".join(
            block.get("text", "")
            if isinstance(block, dict)
            else str(block)
            for block in content
        )

    try:
        return json.loads(content)
    except Exception:
        return {
            "verdict": "FAIL",
            "reason": content
        }


if __name__ == "__main__":
    result = evaluate_answer(
        question="What is AI?",
        expected="Artificial Intelligence",
        prediction="Artificial Intelligence is the simulation of human intelligence."
    )

    print(result)
from langchain_core.prompts import ChatPromptTemplate

JUDGE_PROMPT = ChatPromptTemplate.from_template("""
You are an expert LLM evaluator.

Compare the Expected Answer and the Model Answer.

Evaluation Rules:
1. If both answers mean the same thing, return PASS.
2. If the meaning is different or incomplete, return FAIL.
3. Ignore grammar and wording differences.
4. Give a short reason.

Question:
{question}

Expected Answer:
{expected}

Model Answer:
{prediction}

Return ONLY valid JSON in this format:

{{
    "verdict": "PASS",
    "reason": "Short explanation"
}}
""")
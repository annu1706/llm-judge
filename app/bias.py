from app.judge import evaluate_answer

def check_position_bias(question, answer_a, answer_b):
    first = evaluate_answer(question, answer_a, answer_b)
    second = evaluate_answer(question, answer_b, answer_a)

    flip = first["verdict"] != second["verdict"]

    return {
        "A_first": first,
        "B_first": second,
        "flip": flip
    }